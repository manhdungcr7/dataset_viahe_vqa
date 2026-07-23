# Demo chạy LOCAL trên máy cá nhân (không cần GPU / internet)

Bản demo này dùng mô hình **nhánh 1: PhoBERT + CLIP ViT-L/14 (fine-tune 2 block cuối
+ Focal)** — cấu hình cho kết quả tốt nhất trong nhánh phân loại (**EM = 0,853** trên
tập test). Chạy hoàn toàn trên **CPU**, không cần GPU, không cần internet.

Giao diện: tải 1 ảnh → chọn 1 câu hỏi → nhận 1 câu trả lời; hỏi liên tiếp nhiều câu
trên cùng 1 ảnh (lịch sử Hỏi & Đáp), hoặc bấm "Trả lời tất cả 10 câu".

> Vì sao chạy được local dù ViT-L/14 khá lớn: (1) toàn bộ trọng số ViT + head đã lưu
> trong `modelC.pt` nên không cần tải pretrained; (2) 10 câu hỏi là CỐ ĐỊNH nên vector
> PhoBERT đã được **precompute sẵn** (`data/phobert_q.npy`) — không cần chạy PhoBERT
> lúc demo. Nhờ vậy chỉ cần `torch` (CPU) + `timm`.

---

## Cách chạy (Windows)

**Cách 1 — một cú double-click:**
- Chạy file **`run.bat`** (nó tự cài thư viện lần đầu rồi khởi động server).

**Cách 2 — thủ công:**
```bat
python -m pip install -r requirements.txt
python app_local.py
```

Khi thấy dòng `Uvicorn running on http://0.0.0.0:8000`, mở trình duyệt tại:
**http://localhost:8000**

> Lần khởi động: nạp mô hình mất ~10–30 giây trên CPU. Mỗi lần bấm "Trả lời" mất
> ~2–5 giây (ViT-L/14 chạy CPU). Đây là tốc độ bình thường, không phải lỗi.

---

## Yêu cầu file

Demo tự tìm 3 thứ (đã kèm sẵn hoặc dò theo đường dẫn tương đối):

| Cần | Đã kèm trong demo? | Nếu thiếu |
|---|---|---|
| `data/train.csv, val.csv, test.csv` | ✅ có sẵn trong `data/` | — |
| `data/phobert_q.npy` (vector câu hỏi) | ✅ có sẵn trong `data/` | — |
| `vit_finetune_focal_modelC.pt` (~1,2GB) | ❌ **không kèm trong repo** (quá lớn cho Git) | Tái tạo bằng `../02_baseline_classifier/build_finetune.py` (cấu hình C), hoặc liên hệ tác giả |

→ Sau khi có file `vit_finetune_focal_modelC.pt`, copy vào thư mục `05_demo_app_local/models/`
(tạo thư mục nếu chưa có) — demo sẽ tự tìm thấy.

---

## Cấu trúc

```
05_demo_app_local/
├── app_local.py     Backend FastAPI: nạp ViT-L/14 + head + QVEC precompute, suy luận CPU
├── run.bat          Script chạy nhanh (Windows)
├── requirements.txt Thư viện cần cài
├── data/            train/val/test.csv + phobert_q.npy (vector 10 câu hỏi)
└── static/          Giao diện web (index.html, style.css, script.js)
```

## Ghi chú kỹ thuật (cho báo cáo/thuyết trình)

- Ảnh được resize 224×224, chuẩn hóa theo CLIP; đưa qua ViT-L/14 → vector ảnh 1024-d.
- Ghép với vector câu hỏi PhoBERT 768-d → MLP head → sigmoid → chọn nhãn theo không
  gian đáp án hợp lệ của từng câu (đa nhãn cho câu "what", argmax cho câu đơn/đếm).
- Badge "Vi phạm/Đạt" và ghi chú pháp lý chỉ để minh họa hướng ứng dụng; mô hình chỉ
  dự đoán nhãn, không tự suy luận điều khoản.
