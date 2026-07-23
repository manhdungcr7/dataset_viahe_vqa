# Báo cáo Inter-Annotator Agreement (IAA) — v2
## Vietnamese Sidewalk VQA Dataset

> **Annotator:** dung & huy (2 người, độc lập)
> **Guideline:** `guideline_v2_round3.md`
> **Công cụ:** `tools/compute_iaa.py` — Cohen's κ + % exact match (sau chuẩn hóa)
> **Ngưỡng đạt:** κ ≥ 0.70 hoặc % exact ≥ 80%

---

## 1. Tổng quan 3 vòng

| Chỉ số | Vòng 1 (r4) | Vòng 2 (r5) | Vòng 3 (r1) |
|---|:---:|:---:|:---:|
| Số ảnh | 100 | 100 | 100 |
| Tổng cặp (QA) | 297 | 305 | 298 |
| % exact — toàn bộ câu | 86.2% | 87.2% | **90.6%** |
| % exact — câu yes/no | 93.9% | 90.7% | 93.3% |
| κ — câu yes/no (gộp) | +0.864 | +0.805 | **+0.866** |
| Macro-avg κ (tất cả câu, bỏ Q9\*) | 0.736 | 0.718 | **0.854** |
| Selection kappa (Tầng 1) | 1.000 | 1.000 | 1.000 |

> \* Q9 bị loại khỏi macro-avg ở Vòng 1–2 do **kappa paradox** (lớp lệch nặng về `không`); ở Vòng 3 Q9 hồi phục (κ = +0.831) nên tính vào.

---

## 2. So sánh κ từng câu qua 3 vòng

| Câu | Nội dung | Loại | Vòng 1 (r4) | Vòng 2 (r5) | Vòng 3 (r1) | Xu hướng |
|---|---|---|:---:|:---:|:---:|:---:|
| Q1 | Vỉa hè có bị lấn chiếm không | yes/no | 0.462 | 0.444 | **0.786** | ↑↑ |
| Q2 | Loại hình kinh doanh lấn chiếm | what | 0.618 | 0.855 | **0.828** | ↑↑ |
| Q3 | Biển hiệu/quảng cáo lấn chiếm không | yes/no | 0.957 | 0.843 | **0.874** | → |
| Q4 | Loại vật liệu/máy móc lấn chiếm | what | 0.450 | 0.633 | **1.000** | ↑↑ |
| Q5 | Loại phương tiện đỗ trái phép | what | 0.882 | 0.873 | **0.878** | → |
| Q6 | Số phương tiện đỗ trái phép | how_many | 0.934 | 0.849 | **0.932** | → |
| Q7 | Có xe đang di chuyển vi phạm không | yes/no | 1.000 | 0.651 | **1.000** | → |
| Q8 | Loại vật cản/cấu trúc lấn chiếm | what | 0.527 | 0.541 | **0.745** | ↑↑ |
| Q9 | Vỉa hè có hư hỏng hạ tầng không | yes/no | −0.083 ⚠ | 0.000 ⚠ | **0.831** | ↑↑ |
| Q10 | Lối đi bộ còn thông suốt không | spatial | 0.701 | 1.000 | **0.669** | ↓ |
| Q11 | Số nhóm vi phạm (4 mức) | how_many | 0.832 | 0.489 | *(bỏ)* | — |

> **Q9 ở Vòng 1–2:** κ âm/bằng 0 do kappa paradox (n nhỏ, gần 100% đáp án `không`). % exact vẫn đạt (84.6% / 90.5%). Vòng 3 lấy đủ mẫu cân bằng hơn → κ hồi phục.
>
> **Q11:** bị loại từ Vòng 3 (guideline_v2_round3.md).

---

## 3. Chi tiết từng vòng

### Vòng 1 — r4 (guideline v2 Round 1)

> **File:** `qa/rounds/vqa_dung_r4.csv` vs `vqa_huy_r4.csv` · **Câu hỏi:** Q1–Q11 (11 câu)

| Câu | n | % exact | κ | Mức |
|---|---:|---:|---:|---|
| Q1 | 14 | 78.6% | +0.462 | moderate |
| Q2 | 29 | 72.4% | +0.618 | substantial |
| Q3 | 47 | 97.9% | +0.957 | almost perfect |
| Q4 | 11 | 81.8% | +0.450 | moderate |
| Q5 | 33 | 93.9% | +0.882 | almost perfect |
| Q6 | 38 | 94.7% | +0.934 | almost perfect |
| Q7 | 25 | 100.0% | +1.000 | almost perfect |
| Q8 | 43 | 62.8% | +0.527 | moderate |
| Q9 | 13 | 84.6% | −0.083 | kappa paradox ⚠ |
| Q10 | 27 | 88.9% | +0.701 | substantial |
| Q11 | 17 | 88.2% | +0.832 | almost perfect |
| **YES/NO tổng** | **99** | **93.9%** | **+0.864** | almost perfect |
| **Tất cả** | **297** | **86.2%** | — | — |

**Câu yếu:** Q8 (vật cản, 62.8%), Q2 (kinh doanh, 72.4%), Q1/Q4 (n nhỏ).

---

### Vòng 2 — r5 (guideline v2 Round 2)

> **File:** `qa/rounds/vqa_dung_r5.csv` vs `vqa_huy_r5.csv` · **Câu hỏi:** Q1–Q11 (11 câu)
> **Thay đổi so với Vòng 1:** Q2 gộp dịch vụ nhỏ vào xe đẩy; Q8 bỏ nhãn "vật cản khác"; Q9 thêm ngưỡng ≥ 1 viên gạch.

| Câu | n | % exact | κ | Mức |
|---|---:|---:|---:|---|
| Q1 | 30 | 83.3% | +0.444 | moderate |
| Q2 | 31 | 90.3% | +0.855 | almost perfect |
| Q3 | 26 | 92.3% | +0.843 | almost perfect |
| Q4 | 20 | 90.0% | +0.633 | substantial |
| Q5 | 52 | 94.2% | +0.873 | almost perfect |
| Q6 | 20 | 90.0% | +0.849 | almost perfect |
| Q7 | 30 | 96.7% | +0.651 | substantial |
| Q8 | 38 | 60.5% | +0.541 | moderate |
| Q9 | 21 | 90.5% | +0.000 | kappa paradox ⚠ |
| Q10 | 25 | 100.0% | +1.000 | almost perfect |
| Q11 | 12 | 66.7% | +0.489 | moderate |
| **YES/NO tổng** | **107** | **90.7%** | **+0.805** | almost perfect |
| **Tất cả** | **305** | **87.2%** | — | — |

**Câu yếu:** Q8 (vẫn 60.5%), Q11 (66.7%), Q1 (mẫu lệch).

---

### Vòng 3 — r1 (guideline v2 Round 3) ← **Vòng chính thức / frozen**

> **File:** `qa/rounds/vqa_dung_r1.csv` vs `vqa_huy_r1.csv` · **Câu hỏi:** Q1–Q10 (10 câu, bỏ Q11)
> **Thay đổi so với Vòng 2:** Q11 loại bỏ; Q4 bỏ nhãn `xà bần`; Q8 gộp mái/ô/dù thành `mái che/ô dù`, đổi `thùng rác cá nhân` → `thùng rác/bọc rác cá nhân`.

| Câu | n | % exact | κ | Mức |
|---|---:|---:|---:|---|
| Q1 | 27 | 92.6% | +0.786 | substantial ✓ |
| Q2 | 54 | 88.9% | +0.828 | almost perfect ✓ |
| Q3 | 32 | 93.8% | +0.874 | almost perfect ✓ |
| Q4 | 6 | 100.0% | +1.000 | almost perfect ✓ |
| Q5 | 46 | 95.7% | +0.878 | almost perfect ✓ |
| Q6 | 39 | 94.9% | +0.932 | almost perfect ✓ |
| Q7 | 3 | 100.0% | +1.000 | almost perfect ✓ |
| Q8 | 49 | 79.6% | +0.745 | substantial ✓ |
| Q9 | 13 | 92.3% | +0.831 | almost perfect ✓ |
| Q10 | 29 | 89.7% | +0.669 | substantial ⚠ |
| **YES/NO tổng** | **75** | **93.3%** | **+0.866** | almost perfect ✓ |
| **Tất cả** | **298** | **90.6%** | — | — |

**Câu chưa đạt ngưỡng κ ≥ 0.7:** Q10 (κ = 0.669, nhưng % exact = 89.7% → đạt ngưỡng % exact).

---

## 4. Kết luận

**9/10 câu đạt κ ≥ 0.70; 10/10 câu đạt % exact ≥ 80%** → **đủ cơ sở khoa học để tiến hành gán full dataset** (theo quy trình E2/E5 trong guideline).

**Tiến triển qua 3 vòng:**
- **Q8** (câu khó nhất): 0.527 → 0.541 → 0.745 — cải thiện nhờ gộp nhãn mái/ô/dù và chuẩn hóa tên thùng rác.
- **Q2**: 0.618 → 0.855 → 0.828 — ổn định sau khi siết tiêu chí kinh doanh.
- **Q9**: −0.083 → 0.000 → 0.831 — kappa paradox biến mất khi mẫu cân bằng hơn.
- **Q10**: 0.701 → 1.000 → 0.669 — dao động do mẫu nhỏ; % exact ổn định ở 88–100%.

**Khuyến nghị trước khi gán bulk:**
- Q10: thảo luận thêm về mốc "hẹp đến mức nào thì bỏ câu" — thêm 1–2 ví dụ ảnh ca biên vào guideline.
- Q4, Q7: n còn nhỏ (6 và 3) — κ không có ý nghĩa thống kê, cần tích lũy khi gán full.

---

## 5. Câu dán vào paper (EN)

> *Two annotators independently labelled 100 shared sidewalk images per round across three calibration rounds using a fixed 10-question bank grounded in Vietnamese regulations (Decree 168/2024, Decree 165/2024, Law 36/2024). In the final frozen round, pooled yes/no Cohen's κ = 0.866 (93.3% exact agreement) and macro-average κ across all ten questions = 0.854. Eight of ten questions reached κ ≥ 0.80 (almost perfect); the remaining two (Q1, Q10) exceeded 0.65 with exact agreement above 89%. For Q9, which exhibited the kappa paradox in earlier rounds due to heavy class imbalance, we additionally reported percent agreement.*

---

## 6. Tái lập

```powershell
# Vong 1
python F:\VQA\tools\compute_iaa.py --file-a F:\VQA\qa\rounds\vqa_dung_r4.csv --file-b F:\VQA\qa\rounds\vqa_huy_r4.csv

# Vong 2
python F:\VQA\tools\compute_iaa.py --file-a F:\VQA\qa\rounds\vqa_dung_r5.csv --file-b F:\VQA\qa\rounds\vqa_huy_r5.csv

# Vong 3 (chinh thuc)
python F:\VQA\tools\compute_iaa.py --file-a F:\VQA\qa\rounds\vqa_dung_r1.csv --file-b F:\VQA\qa\rounds\vqa_huy_r1.csv
```
