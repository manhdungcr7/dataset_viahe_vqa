# -*- coding: utf-8 -*-
"""Sidewalk VQA — Demo CHAY LOCAL tren may ca nhan (CPU, khong can GPU/internet).

Dung mo hinh nhanh 1: PhoBERT + CLIP ViT-L/14 (fine-tune 2 block cuoi + Focal) --
cau hinh cho ket qua tot nhat trong nhanh phan loai (EM=0,853 tren tap test).

Vi sao chay duoc local:
- Encoder anh (ViT-L/14) va MLP head da luu san trong modelC.pt (~1,2GB) -> khong
  can tai pretrained.
- Cau hoi la 10 cau CO DINH -> vector PhoBERT da precompute san (phobert_q.npy) ->
  khong can chay/tai PhoBERT luc demo.
- Chi can torch (CPU), timm, torchvision, pandas, fastapi.

Chay:  python app_local.py   -> mo http://localhost:8000
"""
import os, re, io, glob, sys
# Console Windows mac dinh cp1252 -> ep UTF-8 de in tieng Viet khong crash
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass
import numpy as np
import torch
import torch.nn as nn
import pandas as pd
import timm
from torchvision import transforms
from PIL import Image
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

HERE = os.path.dirname(os.path.abspath(__file__))


def find_first(cands, what):
    for c in cands:
        c = os.path.join(HERE, c) if not os.path.isabs(c) else c
        if os.path.exists(c):
            return c
    raise FileNotFoundError(f"Khong tim thay {what}. Da thu:\n  " + "\n  ".join(cands))


# ── Tim cac file can thiet (uu tien trong thu muc demo, roi fallback ra du an) ──
TRAIN_CSV = find_first([
    "data/train.csv", "../../../qa/train.csv", "F:/VQA/qa/train.csv",
], "train.csv")
QA_DIR = os.path.dirname(TRAIN_CSV)

MODEL_PATH = find_first([
    "models/vit_finetune_focal_modelC.pt",
    "../../MODEL/baseline_classifier/vit_finetune_focal_modelC.pt",
    "F:/VQA/SUBMIT/MODEL/baseline_classifier/vit_finetune_focal_modelC.pt",
    "F:/VQA/result_v2/finetune_ket_qua/vit_finetune_focal_modelC.pt",
], "vit_finetune_focal_modelC.pt (model da huan luyen, ~1,2GB)")

PHOBERT_NPY = find_first([
    "data/phobert_q.npy", "models/phobert_q.npy",
    "F:/VQA/experiments/cache/phobert_q.npy",
], "phobert_q.npy (vector cau hoi da precompute)")

print("TRAIN_CSV :", TRAIN_CSV)
print("MODEL_PATH:", MODEL_PATH)
print("PHOBERT   :", PHOBERT_NPY)

VIT_NAME = "vit_large_patch14_clip_224.openai"
TEXT_DIM, IMG_DIM = 768, 1024
CLIP_MEAN = (0.48145466, 0.4578275, 0.40821073)
CLIP_STD = (0.26862954, 0.26130258, 0.27577711)

QID_ORDER = ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10"]
WHAT_QIDS = {"Q2", "Q5", "Q8"}
DERIVED_BIN = {"Q4"}

LEGAL_NOTE = {
    "Q1": "Điều 12 NĐ 168/2024/NĐ-CP — quy định chung về sử dụng hè phố.",
    "Q2": "Điều 12 khoản 7 NĐ 168/2024 — dùng vỉa hè kinh doanh trái phép: phạt 2–3 triệu đồng.",
    "Q3": "Điều 12 khoản 7 NĐ 168/2024 — biển hiệu/quảng cáo lấn chiếm vỉa hè: phạt 2–3 triệu đồng.",
    "Q4": "Điều 12 khoản 9 NĐ 168/2024 — tập kết vật liệu/thiết bị thi công trái phép: phạt 3–5 triệu đồng.",
    "Q5": "Điều 6/Điều 7 NĐ 168/2024 — đỗ xe trái phép trên vỉa hè.",
    "Q6": "Căn cứ tính mức phạt theo số phương tiện vi phạm ghi nhận.",
    "Q7": "Điều 7 khoản 7 NĐ 168/2024 — xe máy đi trên vỉa hè: phạt 4–6 triệu đồng.",
    "Q8": "Điều 12 khoản 7 NĐ 168/2024 — vật cản/cấu trúc tự dựng lấn chiếm vỉa hè.",
    "Q9": "Hư hỏng hạ tầng gây nguy hiểm — thuộc trách nhiệm duy tu, không phải hành vi xử phạt cá nhân.",
    "Q10": "Luật Trật tự ATGT đường bộ 36/2024/QH15, Điều 77 — nguyên tắc ưu tiên người đi bộ.",
}


def normalize(s):
    s = str(s).strip().lower()
    s = re.sub(r"\s*/\s*", "/", s)
    return re.sub(r"\s+", " ", s)


def atomic_set(s):
    return set(t.strip() for t in normalize(s).split(" và ") if t.strip())


def to_binary(a):
    return "không" if normalize(a) in {"không", "không có"} else "có"


def answer_atoms(qid, ans):
    return {to_binary(ans)} if qid in DERIVED_BIN else atomic_set(ans)


def build_vocab(df):
    vocab = set(); cand = {q: set() for q in QID_ORDER}
    for _, r in df.iterrows():
        q = str(r["qid"]); ats = answer_atoms(q, r["answer"])
        vocab |= ats; cand[q] |= ats
    vocab = sorted(vocab); idx = {a: i for i, a in enumerate(vocab)}
    return vocab, idx, {q: sorted(idx[a] for a in cand[q]) for q in QID_ORDER if cand[q]}


# ── Nap du lieu + vocab + cau hoi ──
train_df = pd.read_csv(os.path.join(QA_DIR, "train.csv")); train_df["qid"] = train_df["qid"].astype(str)
val_df = pd.read_csv(os.path.join(QA_DIR, "val.csv")); val_df["qid"] = val_df["qid"].astype(str)
test_df = pd.read_csv(os.path.join(QA_DIR, "test.csv")); test_df["qid"] = test_df["qid"].astype(str)
alld = pd.concat([train_df, val_df, test_df], ignore_index=True)
vocab, idx, cand = build_vocab(alld)
A = len(vocab)
q_text = {q: alld[alld["qid"] == q]["question"].mode().iloc[0] for q in QID_ORDER}
print(f"Vocab: {A} nhãn | 10 câu hỏi")

# ── QVEC: vector PhoBERT cho 10 cau hoi (da precompute, dung qid order Q1..Q10) ──
_phobert = np.load(PHOBERT_NPY).astype("float32")   # (10, 768)
QVEC = {q: _phobert[i] for i, q in enumerate(QID_ORDER)}
assert _phobert.shape == (10, TEXT_DIM), f"phobert_q.npy shape sai: {_phobert.shape}"


# ── Model: VQAModel (giong build_finetune.py), nap trong so modelC ──
class VQAModel(nn.Module):
    def __init__(self, n_classes, hidden=512, p=0.3):
        super().__init__()
        self.vit = timm.create_model(VIT_NAME, pretrained=False, num_classes=0)
        self.head = nn.Sequential(nn.Linear(TEXT_DIM + IMG_DIM, hidden), nn.ReLU(),
                                  nn.Dropout(p), nn.Linear(hidden, n_classes))

    def forward(self, pixel, qvec):
        img = self.vit(pixel)
        return self.head(torch.cat([qvec, img], 1))


print("Nạp mô hình ViT-L/14 + head (modelC)... (~10-30s trên CPU)")
torch.set_num_threads(os.cpu_count() or 4)
model = VQAModel(n_classes=A)
_sd = torch.load(MODEL_PATH, map_location="cpu")
missing, unexpected = model.load_state_dict(_sd, strict=False)
if missing or unexpected:
    print(f"  [chú ý] missing={len(missing)} unexpected={len(unexpected)} key (thường vô hại)")
model.eval()
print("Đã nạp xong mô hình. Sẵn sàng phục vụ.")

tf_eval = transforms.Compose([
    transforms.Resize(224), transforms.CenterCrop(224),
    transforms.ToTensor(), transforms.Normalize(CLIP_MEAN, CLIP_STD),
])


@torch.no_grad()
def answer_one(pil_image, qid):
    pixel = tf_eval(pil_image.convert("RGB")).unsqueeze(0)          # (1,3,224,224)
    qv = torch.from_numpy(QVEC[qid]).unsqueeze(0)                    # (1,768)
    logit = model(pixel, qv)
    P = torch.sigmoid(logit)[0].numpy()                             # (A,)
    cd = cand[qid]
    sc = P[cd]
    if qid in WHAT_QIDS:
        take = [c for c, s in zip(cd, sc) if s >= 0.5]
        if not take:
            take = [cd[int(np.argmax(sc))]]
        labels = [vocab[c] for c in take]
        # "không có" mau thuan voi cac nhan that -> neu co ca hai, bo "không có"
        if len(labels) > 1 and "không có" in labels:
            labels = [l for l in labels if l != "không có"]
        answer = " và ".join(labels)
        is_violation = not any(l == "không có" for l in labels)
    else:
        c = cd[int(np.argmax(sc))]
        answer = vocab[c]
        if qid == "Q10":
            is_violation = to_binary(answer) == "không"     # mất lối đi = vi phạm
        elif qid == "Q6":
            is_violation = answer not in ("0",)             # có xe đỗ = vi phạm
        else:
            is_violation = to_binary(answer) == "có"
    return {
        "qid": qid, "question": q_text[qid],
        "type": "what" if qid in WHAT_QIDS else ("how_many" if qid == "Q6" else ("spatial" if qid == "Q10" else "yes_no")),
        "answer": answer, "is_violation": bool(is_violation),
        "legal_note": LEGAL_NOTE.get(qid, ""),
    }


# ── FastAPI ──
app = FastAPI(title="Sidewalk VQA — Local Demo (PhoBERT+ViT-L)")


@app.middleware("http")
async def no_cache(request, call_next):
    # Khong cho trinh duyet cache file tinh (tranh hien nham giao dien cu)
    resp = await call_next(request)
    resp.headers["Cache-Control"] = "no-store, max-age=0"
    return resp


@app.get("/")
def index():
    return FileResponse(os.path.join(HERE, "static", "index.html"))


@app.get("/api/health")
def health():
    return {"status": "ok", "model": "PhoBERT + ViT-L/14 (fine-tune+Focal)", "device": "cpu"}


@app.get("/api/questions")
def list_questions():
    return {"questions": [{"qid": q, "text": q_text[q]} for q in QID_ORDER]}


@app.post("/api/ask")
async def ask(file: UploadFile = File(...), qid: str = Form(...)):
    if qid not in QID_ORDER:
        return JSONResponse(status_code=400, content={"error": f"qid không hợp lệ: {qid}"})
    raw = await file.read()
    try:
        image = Image.open(io.BytesIO(raw))
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": f"Không đọc được ảnh: {e}"})
    return answer_one(image, qid)


@app.post("/api/analyze")
async def analyze(file: UploadFile = File(...)):
    raw = await file.read()
    try:
        image = Image.open(io.BytesIO(raw))
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": f"Không đọc được ảnh: {e}"})
    results = [answer_one(image, q) for q in QID_ORDER]
    n_violations = sum(1 for r in results if r["is_violation"])
    return {"results": results, "n_violations": n_violations, "n_questions": len(results)}


app.mount("/static", StaticFiles(directory=os.path.join(HERE, "static")), name="static")

if __name__ == "__main__":
    import uvicorn
    print("\n>>> Mở trình duyệt tại http://localhost:8000 <<<\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
