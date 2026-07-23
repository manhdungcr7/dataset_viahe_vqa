# IAA Report — Full Annotation Phase
**Dataset:** Vietnamese Sidewalk VQA  
**Annotators:** huy (nửa đầu, 2528 ảnh) · dung (nửa cuối, 2527 ảnh)  
**Guideline:** v2 Round 3 (frozen)  
**Cross-check:** 5% ngẫu nhiên mỗi batch (seed=42), từ batch 2 trở đi

---

## Batch 2

**Ngày:** 2026-06-26  
**Phạm vi:** huy batch 2 (500 ảnh) · dung batch 2 (499–500 ảnh)  
**Cross-check:** 25 ảnh (huy→dung) · 24 ảnh (dung→huy)

### Chiều A: HUY gốc ↔ DUNG cross-check (25 ảnh, 73 cặp)

| QID | type | n | %exact | kappa | Mức |
|-----|------|---|--------|-------|-----|
| Q1 | yes_no | 9 | 88.9% | +0.609 | substantial |
| Q2 | what | 10 | 80.0% | +0.737 | substantial |
| Q3 | yes_no | 15 | 80.0% | +0.602 | substantial |
| Q4 | what | 4 | 75.0% | +0.000 | poor ⚠️ |
| Q5 | what | 4 | 100.0% | +1.000 | almost perfect |
| Q6 | how_many | 11 | 90.9% | +0.874 | almost perfect |
| Q7 | yes_no | 2 | 100.0% | +1.000 | almost perfect |
| Q8 | what | 9 | 88.9% | +0.864 | almost perfect |
| Q9 | yes_no | 2 | 100.0% | +1.000 | almost perfect |
| Q10 | spatial | 7 | 100.0% | +1.000 | almost perfect |
| **Tổng YES/NO** | | 28 | **85.7%** | +0.714 | substantial |
| **Tổng tất cả** | | 73 | **87.7%** | — | |

### Chiều B: DUNG gốc ↔ HUY cross-check (24 ảnh, 72 cặp)

| QID | type | n | %exact | kappa | Mức |
|-----|------|---|--------|-------|-----|
| Q1 | yes_no | 3 | 100.0% | +1.000 | almost perfect |
| Q2 | what | 14 | 100.0% | +1.000 | almost perfect |
| Q3 | yes_no | 10 | 100.0% | +1.000 | almost perfect |
| Q4 | what | 4 | 75.0% | +0.636 | substantial |
| Q5 | what | 11 | 100.0% | +1.000 | almost perfect |
| Q6 | how_many | 8 | 100.0% | +1.000 | almost perfect |
| Q8 | what | 10 | 90.0% | +0.867 | almost perfect |
| Q9 | yes_no | 6 | 100.0% | +1.000 | almost perfect |
| Q10 | spatial | 6 | 83.3% | +0.667 | substantial |
| **Tổng YES/NO** | | 19 | **100.0%** | +1.000 | almost perfect |
| **Tổng tất cả** | | 72 | **95.8%** | — | |

### Tang 1 — Đồng thuận chọn câu
Cả 2 chiều: kappa = **+1.000** toàn bộ QID → 2 người hoàn toàn đồng thuận về việc hỏi câu nào cho từng ảnh.

### Nhận xét batch 2
- **Đạt ngưỡng** (kappa ≥ 0.7 / %exact ≥ 80%) cho hầu hết câu cả 2 chiều.
- **Q4 ⚠️** cần xem lại: kappa +0.000 (chiều A, n=4) và +0.636 (chiều B) — cả 2 chiều đều 75%. Nên đối chiếu các ảnh bất đồng để thống nhất ranh giới nhãn.
- **Q3 chiều A** (+0.602) và **Q10 chiều B** (+0.667) vừa dưới ngưỡng 0.7 — theo dõi tiếp ở batch 3.

---

*Ngưỡng tham khảo: kappa ≥ 0.7 / agreement ≥ 80% = đạt.*

---

## Batch 3

**Ngày:** 2026-06-26
**Phạm vi:** huy batch 3 (500 ảnh)
**Cross-check:** 25 ảnh (huy→dung) · chiều ngược chưa có

### Chiều A: HUY gốc ↔ DUNG cross-check (25 ảnh, 76 cặp)

| QID | type | n | %exact | kappa | Mức |
|-----|------|---|--------|-------|-----|
| Q1 | yes_no | 13 | 92.3% | +0.806 | almost perfect |
| Q2 | what | 10 | 90.0% | +0.863 | almost perfect |
| Q3 | yes_no | 5 | 80.0% | +0.000 | poor ⚠️ |
| Q4 | what | 7 | 100.0% | +1.000 | almost perfect |
| Q5 | what | 15 | 100.0% | +1.000 | almost perfect |
| Q6 | how_many | 12 | 91.7% | +0.879 | almost perfect |
| Q7 | yes_no | 2 | 100.0% | +1.000 | almost perfect |
| Q8 | what | 5 | 100.0% | +1.000 | almost perfect |
| Q9 | yes_no | 3 | 100.0% | +1.000 | almost perfect |
| Q10 | spatial | 4 | 100.0% | +1.000 | almost perfect |
| **Tổng YES/NO** | | 23 | **91.3%** | +0.824 | almost perfect |
| **Tổng tất cả** | | 76 | **94.7%** | — | |

### Tang 1 — Đồng thuận chọn câu
Kappa = **+1.000** toàn bộ QID.

### Chiều B: DUNG gốc ↔ HUY cross-check (25 ảnh, 74 cặp)

| QID | type | n | %exact | kappa | Mức |
|-----|------|---|--------|-------|-----|
| Q1 | yes_no | 3 | 100.0% | +1.000 | almost perfect |
| Q2 | what | 15 | 100.0% | +1.000 | almost perfect |
| Q3 | yes_no | 8 | 100.0% | +1.000 | almost perfect |
| Q5 | what | 21 | 100.0% | +1.000 | almost perfect |
| Q6 | how_many | 7 | 100.0% | +1.000 | almost perfect |
| Q8 | what | 12 | 100.0% | +1.000 | almost perfect |
| Q9 | yes_no | 5 | 100.0% | +1.000 | almost perfect |
| Q10 | spatial | 3 | 100.0% | +1.000 | almost perfect |
| **Tổng YES/NO** | | 16 | **100.0%** | +1.000 | almost perfect |
| **Tổng tất cả** | | 74 | **100.0%** | — | |

### Tổng hợp batch 3

| Chiều | n cặp | %exact | YES/NO kappa |
|-------|--------|--------|-------------|
| HUY gốc → DUNG check | 76 | 94.7% | +0.824 |
| DUNG gốc → HUY check | 74 | 100.0% | +1.000 |

### Nhận xét batch 3
- Cải thiện so với batch 2: tổng %exact 87.7% → **94.7%** (chiều A), **100%** (chiều B).
- **Q4 đã giải quyết:** từ poor/+0.636 (batch 2) → +1.000 (batch 3).
- **Q3 chiều A +0.000 nhưng chiều B +1.000:** bất đồng Q3 chủ yếu đến từ cách huy gán nhãn, không phải dung — huy cần xem lại định nghĩa biển hiệu lấn chiếm.

---

## Batch 4

**Ngày:** 2026-06-27
**Phạm vi:** huy batch 4 (500 ảnh)
**Cross-check:** 25 ảnh (huy→dung) · chiều ngược chưa có

### Chiều A: HUY gốc ↔ DUNG cross-check (25 ảnh, 75 cặp)

| QID | type | n | %exact | kappa | Mức |
|-----|------|---|--------|-------|-----|
| Q1 | yes_no | 12 | 91.7% | +0.800 | substantial |
| Q2 | what | 11 | 100.0% | +1.000 | almost perfect |
| Q3 | yes_no | 7 | 85.7% | +0.696 | substantial ⚠️ |
| Q4 | what | 1 | 100.0% | +1.000 | almost perfect |
| Q5 | what | 14 | 100.0% | +1.000 | almost perfect |
| Q6 | how_many | 17 | 100.0% | +1.000 | almost perfect |
| Q7 | yes_no | 1 | 100.0% | +1.000 | almost perfect |
| Q8 | what | 8 | 87.5% | +0.837 | almost perfect |
| Q10 | spatial | 4 | 50.0% | +0.000 | poor ⚠️ |
| **Tổng YES/NO** | | 20 | **90.0%** | +0.798 | substantial |
| **Tổng tất cả** | | 75 | **93.3%** | — | |

### Tang 1 — Đồng thuận chọn câu
Kappa = **+1.000** toàn bộ QID.

### Chiều B: DUNG gốc ↔ HUY cross-check (25 ảnh, 75 cặp)

| QID | type | n | %exact | kappa | Mức |
|-----|------|---|--------|-------|-----|
| Q1 | yes_no | 2 | 100.0% | +1.000 | almost perfect |
| Q2 | what | 15 | 93.3% | +0.875 | almost perfect |
| Q3 | yes_no | 8 | 75.0% | +0.500 | moderate ⚠️ |
| Q4 | what | 1 | 100.0% | +1.000 | almost perfect |
| Q5 | what | 15 | 100.0% | +1.000 | almost perfect |
| Q6 | how_many | 8 | 100.0% | +1.000 | almost perfect |
| Q7 | yes_no | 3 | 100.0% | +1.000 | almost perfect |
| Q8 | what | 13 | 69.2% | +0.656 | substantial ⚠️ |
| Q9 | yes_no | 3 | 100.0% | +1.000 | almost perfect |
| Q10 | spatial | 7 | 100.0% | +1.000 | almost perfect |
| **Tổng YES/NO** | | 16 | **87.5%** | +0.750 | substantial |
| **Tổng tất cả** | | 75 | **90.7%** | — | |

### Tổng hợp batch 4

| Chiều | n cặp | %exact | YES/NO kappa |
|-------|--------|--------|-------------|
| HUY gốc → DUNG check | 75 | 93.3% | +0.798 |
| DUNG gốc → HUY check | 75 | 90.7% | +0.750 |

### Nhận xét batch 4
- Tổng thể ổn định (90–93% cả 2 chiều).
- **Q3 bất đồng cả 2 chiều** (chiều A: +0.696, chiều B: +0.500) — không còn lệch về một phía, cần thống nhất lại guideline Q3 trước batch 5.
- **Q8 ⚠️ lần đầu dưới ngưỡng** ở chiều B (69.2%, kappa +0.656) — xem lại các ảnh bất đồng Q8.
- **Q10 phục hồi** ở chiều B (+1.000, n=7) — chiều A thấp do mẫu quá nhỏ (n=4).

---

## Batch 5

**Ngày:** 2026-06-27  
**Phạm vi:** huy batch 5 (500 ảnh)  
**Cross-check:** 25 ảnh (huy→dung)

### Chiều A: HUY gốc ↔ DUNG cross-check (25 ảnh, 76 cặp)

| QID | type | n | %exact | kappa | Mức |
|-----|------|---|--------|-------|-----|
| Q1 | yes_no | 13 | 100.0% | +1.000 | almost perfect |
| Q2 | what | 11 | 81.8% | +0.725 | substantial |
| Q3 | yes_no | 10 | 100.0% | +1.000 | almost perfect |
| Q4 | what | 1 | 100.0% | +1.000 | almost perfect |
| Q5 | what | 14 | 100.0% | +1.000 | almost perfect |
| Q6 | how_many | 9 | 100.0% | +1.000 | almost perfect |
| Q8 | what | 9 | 88.9% | +0.852 | almost perfect |
| Q9 | yes_no | 2 | 100.0% | +1.000 | almost perfect |
| Q10 | spatial | 7 | 100.0% | +1.000 | almost perfect |
| **Tổng YES/NO** | | 32 | **100.0%** | +1.000 | almost perfect |
| **Tổng tất cả** | | 76 | **96.1%** | — | |

### Tang 1 — Đồng thuận chọn câu
Kappa = **+1.000** toàn bộ QID.

### Nhận xét batch 5
- Cải thiện rõ rệt so với batch 4: YES/NO kappa +0.798 → **+1.000**, tổng exact 93.3% → **96.1%**.
- **Q3 đã giải quyết hoàn toàn** (+1.000, n=10): huy đã hiệu chỉnh cách gán nhãn sau batch 4.
- **Q2 ⚠️** +0.725 (n=11, 81.8%) — 2 cặp bất đồng; vẫn trên ngưỡng acceptable.
- Không còn QID nào dưới kappa 0.7.

---

*Ngưỡng tham khảo: kappa ≥ 0.7 / agreement ≥ 80% = đạt.*
