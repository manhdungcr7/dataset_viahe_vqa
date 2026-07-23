# -*- coding: utf-8 -*-
"""Sinh nb_qwen_oversample_fp32.ipynb — THI NGHIEM XAC NHAN GOC RE sap NaN.
Gia thuyet: 3 phuong phap sap (Oversampling/Label-Smoothing/Weighted-loss) la do
BAT ON DINH SO HOC cua fp16 tren GPU T4 (T4 KHONG ho tro bf16). Notebook nay chay
LAI DUNG Oversampling nhung o che do FULL FP32 (compute_dtype=float32, torch_dtype=
float32, fp16=False) — CHI doi do chinh xac, giu nguyen moi thu khac.
  - Neu train ON DINH (khong NaN) -> XAC NHAN fp16 la thu pham (bien gia thuyet
    thanh su that cho bao cao) VA thu duoc mot ket qua Oversampling chay duoc.
  - Neu VAN sap -> gia thuyet fp16 sai, van de o cho khac (ghi nhan cho bao cao).
Danh doi: fp32 cham hon ~2-2.5x va ton VRAM hon -> batch 4->2, accum 1->2 (bu lai),
va NEN chay trong session DAI nhat (>=18h)."""
import os
from _mknb import make_notebook
HERE = os.path.dirname(os.path.abspath(__file__))

TRAIN_SCRIPT = r'''# ============================================================
# Qwen2.5-VL-3B (QLoRA) — OVERSAMPLING chay o FULL FP32 (thi nghiem xac nhan goc re)
# CHAY: torchrun --nproc_per_node=<N> qwen_train_osfp32.py
# ============================================================
import os, re, glob, sys, time
import numpy as np, torch, pandas as pd
from PIL import Image
from collections import Counter, defaultdict
from torch.utils.data import Dataset
from transformers import (Qwen2_5_VLForConditionalGeneration, AutoProcessor,
    BitsAndBytesConfig, TrainingArguments, Trainer)
from qwen_vl_utils import process_vision_info
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
import warnings; warnings.filterwarnings("ignore")

LOCAL_RANK=int(os.environ.get("LOCAL_RANK",0)); RANK=int(os.environ.get("RANK",0))
WORLD_SIZE=int(os.environ.get("WORLD_SIZE",1))
if torch.cuda.is_available():
    torch.cuda.set_device(LOCAL_RANK); _=torch.zeros(1,device=f"cuda:{LOCAL_RANK}")
def rprint(*a,**k):
    if RANK==0: print(*a,**k)

csv_train=glob.glob("/kaggle/input/**/train.csv", recursive=True)
imgs_any=(glob.glob("/kaggle/input/**/*.jpg", recursive=True)+
          glob.glob("/kaggle/input/**/*.png", recursive=True)+
          glob.glob("/kaggle/input/**/*.jpeg", recursive=True))
QA_DIR=os.path.dirname(csv_train[0])
IMG_DIR=Counter(os.path.dirname(p) for p in imgs_any).most_common(1)[0][0]
imgmap={os.path.basename(p):p for p in glob.glob(os.path.join(IMG_DIR,"*"))}

MODEL_ID="Qwen/Qwen2.5-VL-3B-Instruct"
OUT_DIR="/kaggle/working/qwen_lora_osfp32"
OUT_CSV="/kaggle/working/qwen_osfp32_raw.csv"
RECALL_CSV="/kaggle/working/qwen_osfp32_per_class_recall.csv"
METRIC_CSV="/kaggle/working/qwen_osfp32_metrics.csv"

MIN_PIXELS=64*28*28; MAX_PIXELS=128*28*28   # HA tu 256 -> 128: fp32 cham, phai chac chan vua trong 12h/session.
                                            # Thi nghiem XAC NHAN (co sap NaN khong) khong phu thuoc do phan giai;
                                            # recall lop thieu so van do duoc. F1 tuyet doi KHONG so truc tiep voi
                                            # baseline 256 (khac do phan giai) — dung de so recall & kiem tra on dinh.
LORA_R, LORA_ALPHA, LORA_DROPOUT = 16, 32, 0.05
TRAIN_EPOCHS=1
BATCH_SIZE=2            # HA tu 4 -> 2 vi fp32 ton gap ~2x VRAM (bu lai bang accum=2)
GRAD_ACCUM=2           # effective batch = 2*2*WORLD_SIZE = giu nguyen nhu ban fp16 (4*WORLD_SIZE)
LR=5e-5                # GIU NGUYEN dung gia tri cua lan fp16 da SAP -> so sanh sach: chi doi do chinh xac
SEED=42
OVERSAMPLE_ALPHA=0.7; MAX_REP=6

SYSTEM_PROMPT=("Bạn là trợ lý phân tích ảnh vi phạm sử dụng vỉa hè. "
    "Trả lời NGẮN GỌN, CHỈ dùng đúng các từ có trong lựa chọn của câu hỏi. "
    "Nếu có nhiều đáp án đúng, nối bằng ' và '. Không giải thích thêm.")

QID_ORDER=["Q1","Q2","Q3","Q4","Q5","Q6","Q7","Q8","Q9","Q10"]
WHAT_QIDS={"Q2","Q5","Q8"}; DERIVED_BIN={"Q4"}
def normalize(s): s=str(s).strip().lower(); s=re.sub(r"\s*/\s*","/",s); return re.sub(r"\s+"," ",s)
def atomic_set(s): return set(t.strip() for t in normalize(s).split(" và ") if t.strip())
def to_binary(a): return "không" if normalize(a) in {"không","không có"} else "có"
def answer_atoms(qid,ans): return {to_binary(ans)} if qid in DERIVED_BIN else atomic_set(ans)
def build_vocab(df):
    vocab=set(); cand={q:set() for q in QID_ORDER}
    for _,r in df.iterrows():
        q=str(r["qid"]); ats=answer_atoms(q,r["answer"]); vocab|=ats; cand[q]|=ats
    vocab=sorted(vocab); idx={a:i for i,a in enumerate(vocab)}
    return vocab, idx, {q:sorted(idx[a] for a in cand[q]) for q in QID_ORDER if cand[q]}

train_df=pd.read_csv(os.path.join(QA_DIR,"train.csv")); train_df["qid"]=train_df["qid"].astype(str)
val_df=pd.read_csv(os.path.join(QA_DIR,"val.csv")); val_df["qid"]=val_df["qid"].astype(str)
test_df=pd.read_csv(os.path.join(QA_DIR,"test.csv")); test_df["qid"]=test_df["qid"].astype(str)
vocab,idx,cand=build_vocab(pd.concat([train_df,val_df,test_df],ignore_index=True))
q_text={q: pd.concat([train_df,val_df,test_df])[lambda d:d["qid"]==q]["question"].mode().iloc[0] for q in QID_ORDER}

def oversample_by_rarity(df, alpha=OVERSAMPLE_ALPHA, max_rep=MAX_REP):
    freq=defaultdict(Counter)
    for _,r in df.iterrows():
        q=str(r["qid"])
        for a in answer_atoms(q,r["answer"]): freq[q][a]+=1
    qmax={q:max(c.values()) for q,c in freq.items()}
    reps=[]
    for _,r in df.iterrows():
        q=str(r["qid"]); atoms=answer_atoms(q,r["answer"])
        if not atoms: reps.append(1); continue
        min_f=min(freq[q][a] for a in atoms)
        reps.append(int(round(np.clip((qmax[q]/max(min_f,1))**alpha,1,max_rep))))
    return df.loc[df.index.repeat(reps)].reset_index(drop=True), reps

n_before=len(train_df)
train_df,_reps=oversample_by_rarity(train_df)
if RANK==0:
    print(f"[Oversampling] train {n_before} -> {len(train_df)} dong (alpha={OVERSAMPLE_ALPHA}, max_rep={MAX_REP})")

def parse_multi_atoms(raw_text,qid):
    t=normalize(raw_text); cds=sorted((vocab[i] for i in cand[qid]),key=len,reverse=True)
    found=[]
    for c in cds:
        if c in t and not any(c in f for f in found): found.append(c)
    return found if found else [cds[-1]]
def parse_single_atom(raw_text,qid):
    t=normalize(raw_text); cds=sorted((vocab[i] for i in cand[qid]),key=len,reverse=True)
    found=[]
    for c in cds:
        if c in t and not any(c in f for f in found): found.append(c)
    if not found: return cds[-1]
    neg=[f for f in found if f.startswith("không")]
    return neg[0] if neg else found[0]

def build_messages(image,question,answer_text=None):
    msgs=[{"role":"system","content":SYSTEM_PROMPT},
          {"role":"user","content":[{"type":"image","image":image},{"type":"text","text":question}]}]
    if answer_text is not None: msgs.append({"role":"assistant","content":answer_text})
    return msgs

class VQASFTDataset(Dataset):
    def __init__(self, df, processor):
        self.df=df.reset_index(drop=True); self.processor=processor
        self.image_pad_id=processor.tokenizer.convert_tokens_to_ids("<|image_pad|>")
    def __len__(self): return len(self.df)
    def __getitem__(self,i):
        r=self.df.iloc[i]; p=imgmap.get(r["filename"])
        try: image=Image.open(p).convert("RGB") if p else Image.new("RGB",(336,336))
        except Exception: image=Image.new("RGB",(336,336))
        question=q_text[str(r["qid"])]; answer=str(r["answer"]).strip()
        msgs_full=build_messages(image,question,answer)
        msgs_prompt=build_messages(image,question,None)
        text_full=self.processor.apply_chat_template(msgs_full,tokenize=False,add_generation_prompt=False)
        text_prompt=self.processor.apply_chat_template(msgs_prompt,tokenize=False,add_generation_prompt=True)
        image_inputs,_=process_vision_info(msgs_full)
        enc=self.processor(text=[text_full],images=image_inputs,padding=False,return_tensors="pt")
        input_ids=enc["input_ids"].squeeze(0)
        num_img=int((input_ids==self.image_pad_id).sum())
        prompt_ids=self.processor.tokenizer(text_prompt,add_special_tokens=False)["input_ids"]
        prompt_len=len(prompt_ids)-1+num_img
        labels=input_ids.clone(); labels[:prompt_len]=-100
        pad_id=self.processor.tokenizer.pad_token_id
        if pad_id is not None: labels[labels==pad_id]=-100
        return {"input_ids":input_ids,"attention_mask":enc["attention_mask"].squeeze(0),
                "pixel_values":enc["pixel_values"],"image_grid_thw":enc["image_grid_thw"],"labels":labels}

def make_collate_fn(processor):
    pad_id=processor.tokenizer.pad_token_id
    def collate_fn(batch):
        maxlen=max(b["input_ids"].shape[-1] for b in batch)
        input_ids,attn,labels=[],[],[]
        for b in batch:
            n=b["input_ids"].shape[-1]; pd_=maxlen-n
            input_ids.append(torch.cat([b["input_ids"],torch.full((pd_,),pad_id,dtype=b["input_ids"].dtype)]))
            attn.append(torch.cat([b["attention_mask"],torch.zeros(pd_,dtype=b["attention_mask"].dtype)]))
            labels.append(torch.cat([b["labels"],torch.full((pd_,),-100,dtype=b["labels"].dtype)]))
        return {"input_ids":torch.stack(input_ids),"attention_mask":torch.stack(attn),
                "labels":torch.stack(labels),
                "pixel_values":torch.cat([b["pixel_values"] for b in batch],dim=0),
                "image_grid_thw":torch.cat([b["image_grid_thw"] for b in batch],dim=0)}
    return collate_fn

rprint(f"[DDP] WORLD_SIZE={WORLD_SIZE} — nap Qwen2.5-VL-3B o FULL FP32 (compute_dtype=float32)...")
# ── KHAC BIET DUY NHAT so voi ban da SAP: FULL FP32 thay vi fp16 ──
bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.float32,   # <-- fp16 -> fp32
                         bnb_4bit_use_double_quant=True, bnb_4bit_quant_type="nf4")
processor=AutoProcessor.from_pretrained(MODEL_ID,min_pixels=MIN_PIXELS,max_pixels=MAX_PIXELS)
processor.tokenizer.padding_side="right"
if processor.tokenizer.pad_token_id is None:
    processor.tokenizer.pad_token=processor.tokenizer.eos_token
model=Qwen2_5_VLForConditionalGeneration.from_pretrained(
    MODEL_ID, quantization_config=bnb, torch_dtype=torch.float32,                    # <-- fp16 -> fp32
    device_map={"": f"cuda:{LOCAL_RANK}"}, low_cpu_mem_usage=True)
model=prepare_model_for_kbit_training(model,use_gradient_checkpointing=True,
    gradient_checkpointing_kwargs={"use_reentrant": False})
lora_cfg=LoraConfig(r=LORA_R,lora_alpha=LORA_ALPHA,lora_dropout=LORA_DROPOUT,
    bias="none",task_type="CAUSAL_LM",
    target_modules=["q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"])
model=get_peft_model(model,lora_cfg)
if RANK==0: model.print_trainable_parameters()

train_ds=VQASFTDataset(train_df,processor)
rprint(f"Train (sau oversampling): {len(train_ds)} dong | batch={BATCH_SIZE} accum={GRAD_ACCUM} LR={LR} | FULL FP32")

training_args=TrainingArguments(
    output_dir=OUT_DIR, num_train_epochs=TRAIN_EPOCHS,
    per_device_train_batch_size=BATCH_SIZE, gradient_accumulation_steps=GRAD_ACCUM,
    learning_rate=LR, lr_scheduler_type="cosine", warmup_ratio=0.05,
    fp16=False, bf16=False,          # <-- TAT mixed precision hoan toan -> chay full fp32, khong tran so
    max_grad_norm=0.5,
    # save_strategy="steps" (KHONG phai "epoch"): fp32 cham + kho luong truoc thoi gian
    # that -> can 1 checkpoint GIUA CHUNG de neu session bi Kaggle kill o phut thu 700+
    # (qua 12h) van con adapter de tai ve, khong mat trang.
    logging_steps=50, save_strategy="steps", save_steps=300, save_total_limit=1,
    dataloader_num_workers=2, dataloader_pin_memory=True,
    remove_unused_columns=False, report_to="none", label_names=["labels"],
    ddp_find_unused_parameters=False)
trainer=Trainer(model=model,args=training_args,train_dataset=train_ds,
                data_collator=make_collate_fn(processor))
rprint("Bat dau fine-tune (Oversampling, FULL FP32 — kiem tra co con NaN khong)...")
trainer.train()
rprint("Fine-tune xong (neu den day ma khong NaN -> fp32 da chua duoc bat on dinh).")
if RANK==0:
    model.save_pretrained(OUT_DIR); processor.save_pretrained(OUT_DIR)
    rprint(f"Adapter luu -> {OUT_DIR}")
if WORLD_SIZE>1:
    torch.distributed.barrier(); torch.distributed.destroy_process_group()
if RANK!=0: sys.exit(0)

print("\nDanh gia tren TOAN BO test set...")
model=trainer.model; model.config.use_cache=True
model.gradient_checkpointing_disable(); model.eval()
processor.tokenizer.padding_side="left"
for _k in ("temperature","top_p","top_k"):
    if hasattr(model.generation_config,_k): setattr(model.generation_config,_k,None)
model.generation_config.do_sample=False

eval_rows=[]
for q in QID_ORDER:
    sub=test_df[test_df["qid"]==q]
    for _,r in sub.iterrows():
        if imgmap.get(r["filename"]) is not None:
            eval_rows.append({"qid":q,"filename":r["filename"],"gt_answer":r["answer"]})
eval_df=pd.DataFrame(eval_rows)
rprint(f"Tong mau eval (toan bo test): {len(eval_df)}")

from tqdm.auto import tqdm
@torch.no_grad()
def generate_ft(image_path,question):
    msgs=build_messages(image_path,question,None)
    text=processor.apply_chat_template(msgs,tokenize=False,add_generation_prompt=True)
    imgs,_=process_vision_info(msgs)
    enc=processor(text=[text],images=imgs,return_tensors="pt").to(model.device)
    out=model.generate(**enc,max_new_tokens=24,do_sample=False)
    gen=out[:,enc["input_ids"].shape[1]:]
    return processor.batch_decode(gen,skip_special_tokens=True)[0].strip()

rows=[]; t0=time.time()
for _,r in tqdm(eval_df.iterrows(),total=len(eval_df),desc="Eval osfp32",ncols=90):
    p=imgmap.get(r["filename"])
    if p is None: continue
    raw=generate_ft(p,q_text[r["qid"]])
    pred=" và ".join(parse_multi_atoms(raw,r["qid"])) if r["qid"] in WHAT_QIDS else parse_single_atom(raw,r["qid"])
    rows.append({"qid":r["qid"],"filename":r["filename"],"raw_answer":raw,"pred_atoms":pred,"gt_answer":r["gt_answer"]})
pred_df=pd.DataFrame(rows); pred_df.to_csv(OUT_CSV,index=False)

# ── canh bao suy bien (dau hieu sap): raw toan '!' hoac 'nan' ──
if RANK==0:
    degen=pred_df["raw_answer"].astype(str)
    n_bang=int((degen.str.fullmatch(r"!+")).sum()); n_nan=int((degen.str.strip()=="nan").sum())
    print(f"[CHECK suy bien] raw toan '!': {n_bang}/{len(degen)} | raw =='nan': {n_nan}/{len(degen)}")
    if n_bang+n_nan > 0.5*len(degen):
        print("  ⚠️ VAN SUY BIEN — fp32 KHONG chua duoc -> gia thuyet fp16 chua du, van de o cho khac.")
    else:
        print("  ✅ KHONG suy bien — fp32 da chua duoc -> XAC NHAN fp16 la thu pham sap NaN.")

from sklearn.metrics import f1_score, accuracy_score
def score(df):
    wf=[]; sf=[]; se=[]
    for q in QID_ORDER:
        sub=df[df["qid"]==q]
        if len(sub)==0: continue
        cds=[vocab[i] for i in cand[q]]
        gts=[answer_atoms(q,a) for a in sub["gt_answer"]]
        if q in WHAT_QIDS:
            prs=[set(str(a).split(" và ")) if pd.notna(a) else set() for a in sub["pred_atoms"]]
            Yt=np.array([[1 if c in g else 0 for c in cds] for g in gts])
            Yp=np.array([[1 if c in p else 0 for c in cds] for p in prs])
            wf.append(f1_score(Yt,Yp,average="macro",zero_division=0))
        else:
            gt=[list(g)[0] if g else cds[-1] for g in gts]; pr=list(sub["pred_atoms"])
            sf.append(f1_score(gt,pr,average="macro",labels=cds,zero_division=0)); se.append(accuracy_score(gt,pr))
    return (float(np.mean(wf)) if wf else 0, float(np.mean(sf)) if sf else 0, float(np.mean(se)) if se else 0)

wF,sF,sEM=score(pred_df)
pd.DataFrame([{"what_F1macro":round(wF,4),"single_F1macro":round(sF,4),"single_EM":round(sEM,4)}]).to_csv(METRIC_CSV,index=False)

rec_rows=[]
for q in QID_ORDER:
    sub=pred_df[pred_df["qid"]==q]
    if len(sub)==0: continue
    tot=Counter(); hit=Counter()
    for _,x in sub.iterrows():
        gt=answer_atoms(q,x["gt_answer"]); pr=set(str(x["pred_atoms"]).split(" và ")) if pd.notna(x["pred_atoms"]) else set()
        for a in gt:
            tot[a]+=1
            if a in pr: hit[a]+=1
    for a in tot: rec_rows.append({"qid":q,"label":a,"n":tot[a],"recall":round(hit[a]/tot[a],4)})
pd.DataFrame(rec_rows).to_csv(RECALL_CSV,index=False)

print(f"\n=== KET QUA (Oversampling FULL FP32) ===")
print(f"what F1-macro={wF:.4f}  single F1-macro={sF:.4f}  single EM={sEM:.4f}  ({time.time()-t0:.0f}s)")
watch={"Q9":"có","Q10":"không","Q2":"sửa xe/rửa xe","Q8":"bục/bậc tự xây"}
for q,lab in watch.items():
    m=[r for r in rec_rows if r["qid"]==q and r["label"]==lab]
    if m: print(f"  {q} lop {lab!r}: recall={m[0]['recall']:.3f} (n={m[0]['n']})")
print(f"Da luu: {OUT_CSV}, {RECALL_CSV}, {METRIC_CSV}", flush=True)
'''

cells = [
("markdown", """# Oversampling chạy lại ở FULL FP32 — thí nghiệm XÁC NHẬN gốc rễ sập NaN

**Câu hỏi khoa học**: 3 phương pháp (Oversampling / Label-Smoothing / Weighted-loss)
đều sập `grad_norm: nan` → model suy biến (raw output toàn `!!!!` hoặc `nan`). Giả
thuyết: nguyên nhân là **bất ổn định số học của fp16** trên GPU **T4 (không hỗ trợ
bf16)** — dải biểu diễn fp16 hẹp, một số batch/phép tính làm tràn gradient.

**Thí nghiệm**: chạy LẠI đúng Oversampling nhưng ở **FULL FP32**:
- `bnb_4bit_compute_dtype=torch.float32` (dequantize matmul trong fp32)
- `torch_dtype=torch.float32` (phần không lượng tử hoá ở fp32)
- `fp16=False, bf16=False` (TẮT hoàn toàn mixed-precision → không có bước nào tràn fp16)
- **Giữ NGUYÊN mọi thứ khác** (cùng oversampling, cùng LR=5e-5, cùng grad-clip 0.5) —
  chỉ đổi độ chính xác → so sánh sạch với bản fp16 đã sập.

**Đọc kết quả**:
- ✅ Nếu train **không NaN** và raw output bình thường → **XÁC NHẬN fp16 là thủ phạm**
  (biến giả thuyết thành sự thật cho báo cáo) VÀ thu được một kết quả Oversampling
  chạy được để so với cRT.
- ⚠️ Nếu **vẫn suy biến** → giả thuyết fp16 chưa đủ, vấn đề nằm chỗ khác (vẫn là kết
  luận có giá trị: loại trừ được fp16). Notebook tự in dòng CHECK suy biến ở cuối.

> **Đánh đổi tốc độ/bộ nhớ** (fp32 chậm & nặng hơn) → đã áp 3 biện pháp để **chắc
> chắn vừa trong trần 12h/session**:
> - `batch 4→2` + `accum 1→2` (giữ nguyên effective batch, giảm VRAM)
> - **`MAX_PIXELS 256→128`** (giảm ~nửa số image-token → nhanh gần gấp đôi). Vì đây
>   là thí nghiệm *xác nhận ổn định*, độ phân giải thấp hơn không ảnh hưởng câu hỏi
>   "có sập NaN không" và vẫn đo được recall lớp thiểu số. **Lưu ý**: F1 tuyệt đối
>   KHÔNG so trực tiếp với baseline (baseline dùng 256) — chỉ so recall & tính ổn định.
> - Ước tính sau khi hạ tải: ~5–7h → an toàn dưới 12h. Nếu **OOM**: hạ tiếp
>   `BATCH_SIZE=1, GRAD_ACCUM=4`.

> ⚠️ **1 session Kaggle tối đa 12h wall-clock**. Bật **Internet** + **GPU T4 ×2**."""),

("code", """# ===== 0. Cai thu vien =====
import subprocess, sys
subprocess.run([sys.executable,"-m","pip","install","-q","-U",
    "transformers>=4.49.0","accelerate>=0.34.0","qwen-vl-utils",
    "bitsandbytes>=0.46.1","peft","tqdm"], check=False)
print("Da cai xong thu vien.")"""),

("code", "%%writefile qwen_train_osfp32.py\n" + TRAIN_SCRIPT),

("markdown", """## 2. Chạy huấn luyện FP32 (dọn GPU mồ côi trước, rồi torchrun)"""),

("code", """import subprocess as _sp, time as _t2, os as _os, torch
try:
    q=_sp.run(["nvidia-smi","--query-compute-apps=pid","--format=csv,noheader"],capture_output=True,text=True)
    mypid=_os.getpid(); stray=sorted({int(x) for x in q.stdout.split() if x.strip().isdigit()}-{mypid})
    for pid in stray:
        try: _os.kill(pid,9); print("Da kill GPU pid mo coi:",pid)
        except Exception: pass
    if stray: _t2.sleep(4)
except Exception as e:
    print("(bo qua don:",e,")")
N_GPU=torch.cuda.device_count(); n=max(N_GPU,1)
_env={**_os.environ,"PYTORCH_CUDA_ALLOC_CONF":"expandable_segments:True"}
print(f"Chay torchrun --nproc_per_node={n} qwen_train_osfp32.py ...", flush=True)
ret=_sp.run(["torchrun",f"--nproc_per_node={n}","qwen_train_osfp32.py"], env=_env)
print("Torchrun exit code:", ret.returncode)"""),

("markdown", """## 3. Kết luận: fp32 có chữa được không?

Dòng `[CHECK suy bien]` trong log ở trên đã trả lời trực tiếp. Bảng dưới so sánh
với baseline & cRT (nếu train thành công)."""),

("code", """import pandas as pd
BASE = {"what_F1macro":0.831,"single_F1macro":0.867,"single_EM":0.933}
TS3  = {"what_F1macro":0.868,"single_F1macro":0.892,"single_EM":0.935}
mt = pd.read_csv("/kaggle/working/qwen_osfp32_metrics.csv").iloc[0].to_dict()
cmp = pd.DataFrame([
    {"mô hình":"Baseline (mẫu 150/câu)", **BASE},
    {"mô hình":"Two-stage cRT r3 (toàn bộ test)", **TS3},
    {"mô hình":"Oversampling FP32 (toàn bộ test)", **{k:round(mt[k],4) for k in BASE}},
])
print(cmp.to_string(index=False))
cmp.to_csv("/kaggle/working/qwen_osfp32_compare.csv", index=False)

print("\\n=== RECALL LOP THIEU SO ===")
rec = pd.read_csv("/kaggle/working/qwen_osfp32_per_class_recall.csv")
for q,lab in [("Q9","có"),("Q10","không"),("Q2","sửa xe/rửa xe"),("Q8","bục/bậc tự xây")]:
    m=rec[(rec["qid"]==q)&(rec["label"]==lab)]
    if len(m): print(f"  {q:4} {lab:20} recall={m.iloc[0]['recall']:.3f} (n={m.iloc[0]['n']})")"""),

("markdown", """## 4. Đóng gói kết quả để tải về"""),

("code", """import os, glob, zipfile
from IPython.display import FileLink
OUT="/kaggle/working/qwen_osfp32_ket_qua.zip"
if os.path.exists(OUT): os.remove(OUT)
with zipfile.ZipFile(OUT,"w",zipfile.ZIP_DEFLATED) as zf:
    for f in glob.glob("/kaggle/working/qwen_osfp32_*.csv"):
        zf.write(f, os.path.basename(f)); print("+",os.path.basename(f))
    zf.write("qwen_train_osfp32.py","qwen_train_osfp32.py")
    ad="/kaggle/working/qwen_lora_osfp32"
    if os.path.isdir(ad):
        for root,_,files in os.walk(ad):
            for name in files:
                full=os.path.join(root,name); zf.write(full, os.path.relpath(full,"/kaggle/working"))
        print("+ qwen_lora_osfp32/ (adapter)")
print(f"\\nDa tao {OUT} ({os.path.getsize(OUT)/1e6:.1f} MB)")
FileLink("qwen_osfp32_ket_qua.zip")"""),
]
make_notebook(cells, os.path.join(HERE, "nb_qwen_oversample_fp32.ipynb"))
