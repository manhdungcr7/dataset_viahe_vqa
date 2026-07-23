# Vietnamese Sidewalk Violation VQA

**Đề tài:** Xây dựng bộ dữ liệu Hỏi–Đáp trên ảnh (VQA) tiếng Việt về hành vi lấn
chiếm/vi phạm sử dụng vỉa hè, gắn căn cứ pháp lý Nghị định 168/2024/NĐ-CP.
Đồ án môn học SE365 — Trường ĐH Công nghệ Thông tin, ĐHQG-HCM.

- 📦 **Bộ dữ liệu** (6.349 ảnh, 19.474 cặp QA): [huggingface.co/datasets/manhdungcr7/dataset_viahe_vqa](https://huggingface.co/datasets/manhdungcr7/dataset_viahe_vqa)
- 💻 **Mã nguồn** (repo này): toàn bộ pipeline xây dựng dữ liệu → huấn luyện → đánh
  giá → sinh bảng/hình báo cáo → demo.

> Model checkpoint đã huấn luyện (adapter Qwen LoRA, model ViT-L/14 fine-tune) **không
> kèm trong repo này** (dung lượng lớn, không phù hợp lưu trên Git). Toàn bộ notebook/
> script để tái huấn luyện lại từ đầu đã có đủ bên dưới.

## Kết quả nổi bật

So sánh trên toàn bộ tập test (3.891 mẫu), chuẩn chấm điểm per-question atomic:

| Mô hình | what F1-macro | single F1-macro | single EM |
|---|---|---|---|
| Prior (majority) — sàn dưới | 0,148 | 0,384 | — |
| PhoBERT + ViT-L đa nhiệm (nhánh 1) | 0,676 | 0,717 | 0,832 |
| Qwen2.5-VL-3B zero-shot | 0,350 | 0,458 | 0,596 |
| Qwen2.5-VL-3B + QLoRA fine-tune | 0,831 | 0,867 | 0,933 |
| **Qwen2.5-VL-3B + Two-stage cRT (đề xuất)** | **0,881** | **0,893** | **0,934** |

**Đóng góp chính:**
- Bộ dữ liệu VQA tiếng Việt đầu tiên về vi phạm vỉa hè: IAA (2 người gán nhãn độc
  lập) đạt macro-κ **0,854** sau 3 vòng hiệu chỉnh guideline.
- So sánh có hệ thống 2 họ mô hình (phân loại nhẹ vs. sinh) trên cùng một bộ dữ liệu
  và cùng chuẩn chấm điểm.
- Đề xuất **Two-stage cRT** (chuyển thể decoupling của Kang et al. 2020 sang mô hình
  sinh) — nâng recall lớp thiểu số **+13,1 điểm %** mà hầu như không đánh đổi lớp đa số
  (+1,8 điểm %), điều lý thuyết tái lấy mẫu cổ điển thường không đạt được.

## Cấu trúc

```
├── 01_data_annotation/         Công cụ gán nhãn + đo độ đồng thuận (IAA)
├── 02_baseline_classifier/     Nhánh 1: PhoBERT + ViT-L đa nhiệm (mô hình phân loại nhẹ)
├── 03_qwen_vlm/                Nhánh 2: Qwen2.5-VL-3B QLoRA (mô hình sinh) + Two-stage cRT
├── 04_report_generation/       Script sinh bảng Excel + hình PNG dùng trong báo cáo
├── 05_demo_app_local/          Demo web chạy LOCAL trên máy cá nhân (CPU, PhoBERT+ViT-L/14)
└── 06_phu_luc_thi_nghiem_khac/ Thí nghiệm KHÔNG đưa vào báo cáo chính (xem ghi chú bên dưới)
```

---

## 01_data_annotation/ — Xây dựng & kiểm định bộ dữ liệu

| File | Vai trò |
|---|---|
| `vqa_annotate.py` | Công cụ GUI (tkinter) để gán nhãn thủ công — ngân hàng câu hỏi cố định, chọn câu + trả lời bằng nút bấm. Có 3 chế độ: `free` (gán số lượng lớn), `select` (2 người chọn câu chung), `answer` (trả lời độc lập trên câu đã chọn — dùng để đo IAA). |
| `compute_iaa.py` | Tính độ đồng thuận giữa 2 người gán nhãn: % đồng thuận tuyệt đối + Cohen's kappa theo từng câu hỏi và gộp. |
| `guideline_final.md` | Tài liệu hướng dẫn gán nhãn phiên bản CHỐT (sau 3 vòng hiệu chỉnh) — định nghĩa từng nhãn, ranh giới quyết định, căn cứ pháp lý NĐ 168/2024. |
| `iaa_report.md` | Báo cáo IAA 3 vòng hiệu chỉnh guideline (Giai đoạn 1). |
| `report_iaa_full_dataset.md` | Báo cáo IAA kiểm chéo 5%/batch trong lúc gán toàn bộ (Giai đoạn 2). |

**Cách chạy lại:**
```bash
python vqa_annotate.py --annotator <ten> --mode free
python compute_iaa.py --file-a vqa_dung.csv --file-b vqa_huy.csv
```

---

## 02_baseline_classifier/ — Nhánh 1: PhoBERT + ViT-L đa nhiệm

Mô hình phân loại nhẹ: encoder ảnh (CLIP ViT-L/14) + encoder câu hỏi (PhoBERT) đều
**đóng băng**, chỉ huấn luyện đầu phân loại. Dùng làm bàn thử cho nghiên cứu mất cân
bằng vì rẻ, nhanh, chạy được kiểm định chéo 5-fold.

| File | Sinh ra | Nội dung |
|---|---|---|
| `unified.py`, `cache_phobert.py` | — | Thư viện dùng chung: mô hình PhoBERT+ViT, cache đặc trưng câu hỏi |
| `build_nb0.py` | `nb0_prior.ipynb` | Baseline Prior (majority-class) |
| `build_nb1.py` | `nb1_vit_mlp.ipynb` | ViT+MLP (linear-probe) + **khảo sát 5 kỹ thuật cân bằng** (Weighted-BCE, Focal, ASL, Logit-Adjust, Threshold-moving) + CV 5-fold |
| `build_nb2.py` | `nb2_phobert_vit_shared.ipynb` | Mô hình dùng-chung PhoBERT+ViT (1 model/10 câu) — mô hình chính nhánh 1 |
| `build_nb3.py` | `nb3_extra_experiments.ipynb` | Bổ sung AUC-ROC/PR-AUC, F1-weighted, ablation kiến trúc, ablation đầu vào |
| `build_summary.py` | `nb_summary.ipynb` | Gộp tất cả model nhánh 1 vào một bảng so sánh |
| `build_finetune.py` | `nb_finetune_kaggle.ipynb` | Fine-tune ViT-L/14 trên GPU Kaggle — 3 cấu hình (A) linear-probe, (B) fine-tune 2 block cuối, (C) +Focal. Xuất dự đoán từng mẫu + recall theo lớp + model. |

**Cách chạy lại:** mỗi `build_*.py` sinh ra 1 file `.ipynb` tương ứng (đã có sẵn, không
cần chạy lại builder trừ khi muốn sửa). Notebook `nb0-nb3, nb_summary` chạy được trên
CPU (đặc trưng đã cache). `nb_finetune_kaggle.ipynb` cần GPU (Kaggle T4).
```bash
python build_nb1.py    # sinh lại nb1_vit_mlp.ipynb nếu chỉnh sửa build script
```

**Model đã huấn luyện** (ViT-L/14 fine-tune+Focal, cấu hình C, ~1,2GB) không kèm trong
repo này — chạy lại `build_finetune.py` → `nb_finetune_kaggle.ipynb` (cấu hình C) để
tái tạo, hoặc liên hệ tác giả.

---

## 03_qwen_vlm/ — Nhánh 2: Qwen2.5-VL-3B (QLoRA) — mô hình chính

| File | Sinh ra | Nội dung |
|---|---|---|
| `build_qwen_zeroshot_fulltest.py` | `nb_qwen_zeroshot_fulltest.ipynb` | Đánh giá zero-shot trên TOÀN BỘ 3.891 mẫu test |
| `nb_qwen_finetune.ipynb` | — (không có builder, viết trực tiếp) | Fine-tune QLoRA baseline (DDP 2×T4) — mô hình fine-tune chính |
| `build_qwen_ft_twostage.py` | `nb_qwen_ft_twostage.ipynb` | **Two-stage cRT** — phương pháp xử lý mất cân bằng hiệu quả nhất (xem báo cáo Mục 4.4, 6.4d) |
| `build_qwen_twostage_ablation_a.py` | `nb_qwen_twostage_ablation_a.ipynb` | Ablation Two-stage: quét RATIO_CAP (2.0, 4.0) |
| `build_qwen_twostage_ablation_b.py` | `nb_qwen_twostage_ablation_b.ipynb` | Ablation Two-stage: RATIO_CAP=3.0 với 2 epoch (cấu hình TỐT NHẤT) |
| `build_qwen_seqbias_posthoc.py` | `nb_qwen_seqbias_posthoc.ipynb` | Sequence-bias hậu xử lý trên adapter baseline |
| `build_qwen_twostage_seqbias.py` | `nb_qwen_twostage_seqbias.ipynb` | Sequence-bias phủ lên adapter Two-stage (kết hợp 2 phương pháp) |

**Thứ tự chạy lại (trên Kaggle, 2× GPU T4, bật Internet):**
1. `nb_qwen_finetune.ipynb` → tạo adapter baseline (`qwen_lora`)
2. `nb_qwen_ft_twostage.ipynb` (cần upload adapter baseline làm input) → adapter Two-stage
3. `nb_qwen_twostage_ablation_a.ipynb` + `_b.ipynb` → quét tham số, tìm cấu hình tốt nhất
4. `nb_qwen_seqbias_posthoc.ipynb`, `nb_qwen_twostage_seqbias.ipynb` → bổ trợ (không train lại)
5. `nb_qwen_zeroshot_fulltest.ipynb` → mốc so sánh zero-shot (độc lập, chạy bất kỳ lúc nào)

> ⚠️ Mỗi notebook có ghi chú thời gian ước tính trong markdown đầu notebook — 1 session
> Kaggle giới hạn 12h wall-clock.

**4 adapter Qwen đã huấn luyện sẵn** (Two-stage cRT `r3_ep2` — **TỐT NHẤT** trong nhánh
2, adapter baseline, và 2 adapter ablation `r2_ep1`/`r4_ep1`) không kèm trong repo này —
chạy lại theo thứ tự notebook bên trên để tái tạo, hoặc liên hệ tác giả.

---

## 04_report_generation/ — Sinh bảng & hình cho báo cáo

| File | Sinh ra |
|---|---|
| `make_report_tables.py` | 14 file `.xlsx` đã kẻ sẵn (định dạng, header bôi màu) cho các bảng trong báo cáo |
| `make_report_figures.py` | 5 file `.png` (phân bố mất cân bằng, kết quả chính, loss curve, ablation, per-class recall) |

**Cách chạy:** đặt 2 script này ở thư mục gốc dự án (cùng cấp `qa/`, `result_v2/`,
`result_imbalanced/`) rồi chạy:
```bash
python make_report_tables.py    # -> baocao_bang/*.xlsx
python make_report_figures.py   # -> baocao_figures/*.png
```

---

## 05_demo_app_local/ — Demo chạy trên máy cá nhân

Xem `05_demo_app_local/README.md`. Demo web (FastAPI + HTML/CSS/JS thuần) dùng mô hình
**nhánh 1: PhoBERT + CLIP ViT-L/14 (fine-tune + Focal)** — cấu hình tốt nhất trong nhánh
phân loại (EM = 0,853). Chạy hoàn toàn trên **CPU**, không cần GPU/internet lúc suy luận
(ViT + head đã lưu sẵn trong checkpoint, 10 câu hỏi cố định nên vector PhoBERT đã
precompute sẵn). Giao diện: tải ảnh → chọn 1 trong 10 câu hỏi → nhận câu trả lời, có
thể hỏi liên tiếp nhiều câu trên cùng ảnh (lịch sử Hỏi & Đáp) hoặc bấm "Trả lời tất cả
10 câu".

---

## 06_phu_luc_thi_nghiem_khac/ — Thí nghiệm KHÔNG đưa vào báo cáo chính

3 phương pháp xử lý mất cân bằng (Oversampling, Label Smoothing, Weighted Loss) và
1 thí nghiệm xác nhận nguyên nhân (chạy Oversampling ở FULL FP32) — **đều đã thử trên
mô hình Qwen2.5-VL-3B nhưng không được trình bày trong báo cáo chính** vì:
- 3 phương pháp đầu bị sập huấn luyện (gradient NaN) một cách ngẫu nhiên do bất ổn
  định số học của fp16 trên GPU T4 (T4 không hỗ trợ bf16).
- Thí nghiệm fp32 xác nhận đúng giả thuyết trên (không còn sập) nhưng kết quả cuối
  vẫn thấp hơn Two-stage cRT, nên nhóm không chọn hướng này làm phương pháp chính.

Giữ lại các file này để minh chứng quá trình thử nghiệm đầy đủ, có thể đối chiếu nếu
cần, nhưng KHÔNG cần chạy lại để tái lập báo cáo chính.

---

## Yêu cầu môi trường

```bash
Python 3.10+
pip install transformers>=4.49 accelerate qwen-vl-utils bitsandbytes>=0.46.1 peft
pip install torch torchvision timm scikit-learn pandas numpy matplotlib openpyxl tqdm pillow
```

GPU cần thiết:
- Nhánh 1 (PhoBERT+ViT-L): CPU đủ (đặc trưng đã cache); fine-tune GPU cần ≥8GB VRAM.
- Nhánh 2 (Qwen2.5-VL-3B QLoRA): 2× GPU T4 (Kaggle, miễn phí) hoặc GPU ≥16GB VRAM.
