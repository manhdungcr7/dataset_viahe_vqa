# -*- coding: utf-8 -*-
"""Sinh cac bang [BANG] trong baocao.txt thanh file .xlsx that (co dinh dang),
de dan thang vao docs thay vi phai tu ke lai bang Excel."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "baocao_bang")
os.makedirs(OUT_DIR, exist_ok=True)

HEADER_FILL = PatternFill("solid", fgColor="2F5496")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
BODY_FONT = Font(size=11)
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)


def write_table(filename, title, headers, rows, col_widths=None, note=None):
    wb = Workbook()
    ws = wb.active
    ws.title = "Bang"

    r = 1
    if title:
        ws.cell(row=r, column=1, value=title)
        ws.cell(row=r, column=1).font = Font(bold=True, size=13)
        r += 2

    header_row = r
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=header_row, column=c, value=h)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = CENTER
        cell.border = BORDER
    r += 1

    for row in rows:
        for c, val in enumerate(row, start=1):
            cell = ws.cell(row=r, column=c, value=val)
            cell.font = BODY_FONT
            cell.border = BORDER
            cell.alignment = LEFT if c == 1 else CENTER
        r += 1

    if note:
        r += 1
        cell = ws.cell(row=r, column=1, value=note)
        cell.font = Font(italic=True, size=10, color="595959")
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=len(headers))

    widths = col_widths or [18] * len(headers)
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w

    ws.freeze_panes = ws.cell(row=header_row + 1, column=1)
    path = os.path.join(OUT_DIR, filename)
    try:
        wb.save(path)
        print("wrote", path)
    except PermissionError:
        print(f"!! BO QUA (dang mo trong Excel, hay dong lai roi chay lai): {filename}")


# ============================================================
# 1. Tom tat tien do
# ============================================================
write_table(
    "01_tom_tat_tien_do.xlsx",
    "Tóm tắt tiến độ",
    ["Khía cạnh", "Đã hoàn thành", "Đang làm / Tiếp theo"],
    [
        ["Bộ dữ liệu",
         "6.349 ảnh, 19.474 cặp QA, 10 câu hỏi (4 kiểu), gắn NĐ 168/2024. Gán nhãn thủ công 2 người theo quy trình 2 giai đoạn: 3 vòng hiệu chỉnh guideline + gán toàn bộ có kiểm chéo 5%/batch. IAA: macro-κ 0,736→0,854 qua 3 vòng.",
         "Bổ sung ảnh 3 lớp hiếm nhất; đa dạng nguồn ảnh (đêm/CCTV/miền khác)."],
        ["Thực nghiệm",
         "2 nhánh mô hình, ĐO TRÊN TOÀN BỘ test (3.891 mẫu): (1) PhoBERT+ViT-L đa nhiệm (CV 5-fold, AUC/PR, nhiều ablation) + ViT-L/14 fine-tune GPU (3 cấu hình). (2) Qwen2.5-VL-3B (zero-shot→QLoRA→Two-stage cRT + ablation + seq-bias).",
         "So sánh chéo trên dataset tiếng Việt trước (adapt); tích hợp cân bằng vào mô hình mạnh hơn."],
        ["Báo cáo",
         "Hoàn thành nội dung chương 1–7 + phần Hiện trạng.",
         "Chèn hình/bảng vào docs; vẽ sơ đồ draw.io; xuất PDF."],
    ],
    col_widths=[16, 72, 42],
)

# ============================================================
# 2. Bang 2.4 - So sanh bo du lieu VQA tieng Viet truoc do
# ============================================================
write_table(
    "02_so_sanh_dataset.xlsx",
    "Bảng 2.4 — So sánh với các bộ VQA tiếng Việt trước đó",
    ["Bộ dữ liệu", "Miền", "Ngôn ngữ", "Quy mô", "Gắn quy định pháp lý"],
    [
        ["ViVQA (Tran 2021) [1]", "Ảnh đời thường", "Việt", "~10K ảnh", "Không"],
        ["OpenViVQA (Nguyen 2023) [2]", "Ảnh sinh hoạt VN", "Việt", "~11K ảnh", "Không"],
        ["EVJVQA (Nguyen 2023) [3]", "Ảnh cảnh đời thường", "Anh-Việt-Nhật", "~5K ảnh", "Không"],
        ["RoadSceneVQA (2026) [15]", "Camera ven đường", "Anh", "34.736 QA", "Có (compliance)"],
        ["BỘ DỮ LIỆU ĐỀ XUẤT", "Vỉa hè (lấn chiếm)", "Việt", "6.349 ảnh / 19.474 QA", "Có (NĐ 168/2024)"],
    ],
    col_widths=[26, 22, 14, 22, 20],
    note="Ghi chú: quy mô ViVQA/OpenViVQA/EVJVQA là ước lượng — đối chiếu nguồn gốc trước khi nộp.",
)

# ============================================================
# 3. Bang 3.5 - Schema 10 cau hoi
# ============================================================
write_table(
    "03_schema_10_cau_hoi.xlsx",
    "Bảng 3.5 — 10 câu hỏi và kiểu",
    ["qid", "Kiểu", "Nội dung (rút gọn)", "Tập nhãn"],
    [
        ["Q1", "yes_no", "Vỉa hè có bị lấn chiếm/hư hỏng/vi phạm không?", "có / không"],
        ["Q2", "what (đa nhãn)", "Loại hình kinh doanh nào lấn chiếm?", "4 loại + \"không có\""],
        ["Q3", "yes_no", "Có biển hiệu/quảng cáo lấn chiếm không?", "có / không"],
        ["Q4", "yes_no", "Có vật liệu/máy móc xây dựng lấn chiếm không?", "có / không"],
        ["Q5", "what (đa nhãn)", "Phương tiện nào đỗ trái phép trên vỉa hè?", "xe máy/ô tô/xe đạp + \"không có\""],
        ["Q6", "how_many", "Có bao nhiêu xe máy đỗ trái phép?", "0/1/2/3/4/5+"],
        ["Q7", "yes_no", "Có xe đang di chuyển trên vỉa hè không?", "có / không"],
        ["Q8", "what (đa nhãn)", "Loại vật cản/cấu trúc nào lấn chiếm?", "4 loại + \"không có\""],
        ["Q9", "yes_no", "Bề mặt vỉa hè có hư hỏng nguy hiểm không?", "có / không"],
        ["Q10", "spatial", "Người đi bộ còn lối đi thông suốt không?", "có / không"],
    ],
    col_widths=[8, 16, 48, 32],
)

# ============================================================
# 4. Bang 5.3 - Chi tiet hien thuc
# ============================================================
write_table(
    "04_chi_tiet_hien_thuc.xlsx",
    "Bảng 5.3 — Chi tiết hiện thực (hyperparameters, phần cứng, framework)",
    ["Hạng mục", "Nhánh 1 (PhoBERT+ViT-L)", "Nhánh 2 (Qwen2.5-VL-3B QLoRA)"],
    [
        ["Backbone", "CLIP ViT-L/14 + PhoBERT-base (đóng băng)", "Qwen2.5-VL-3B-Instruct"],
        ["Tinh chỉnh", "Chỉ đầu MLP", "QLoRA 4-bit NF4, LoRA r=16/α=32/dropout=0,05; target: q,k,v,o,gate,up,down (0,98% tham số)"],
        ["Learning rate", "(đầu MLP)", "2×10⁻⁴ (baseline) / 3×10⁻⁵ (Two-stage GĐ2)"],
        ["Batch / precision", "—", "batch 4, fp16 mixed-precision"],
        ["Phần cứng", "CPU (đặc trưng đã cache)", "2 × GPU T4 (Kaggle)"],
        ["Framework", "scikit-learn / PyTorch", "transformers ≥ 4.49, bitsandbytes ≥ 0.46.1, peft"],
        ["Đánh giá", "CV 5-fold trên toàn bộ dữ liệu", "Hold-out test set 3.891 mẫu (CV bất khả thi về chi phí)"],
    ],
    col_widths=[18, 38, 48],
)

# ============================================================
# 5. Bang 6.2 - Ket qua chinh
# ============================================================
write_table(
    "05_ket_qua_chinh.xlsx",
    "Bảng 6.2 — Kết quả chính (đo trên tập test)",
    ["Mô hình", "what F1-macro", "single F1-macro", "single EM"],
    [
        ["Prior (majority) — sàn dưới", 0.1475, 0.3844, None],
        ["ViT-B/32 + MLP", 0.6645, 0.7025, None],
        ["ViT-L/14 + MLP", 0.6952, 0.7369, None],
        ["PhoBERT+ViT-L đa nhiệm (nhánh 1 chính)", 0.6760, 0.7172, 0.8317],
        ["ViT-L/14 fine-tune 2 block cuối (Kaggle)", 0.7465, 0.7308, 0.8465],
        ["ViT-L/14 fine-tune + Focal (Kaggle)", 0.7230, 0.7378, 0.8525],
        ["Qwen2.5-VL-3B zero-shot (toàn bộ test)", 0.3497, 0.4584, 0.5958],
        ["Qwen2.5-VL-3B QLoRA fine-tune (baseline)", 0.8307, 0.8668, 0.9326],
        ["Qwen2.5-VL + Two-stage cRT (r3_ep2, TỐT NHẤT)", 0.8809, 0.8931, 0.9342],
    ],
    col_widths=[42, 15, 16, 12],
)

# ============================================================
# 6. Bang 6.3a - CV 5-fold
# ============================================================
write_table(
    "06_cv_5fold.xlsx",
    "Bảng 6.3 (a) — Kiểm định chéo 5-fold trên toàn bộ dữ liệu (PhoBERT+ViT-L)",
    ["qid", "Kiểu", "n", "EM (mean±std)", "F1-macro (mean±std)"],
    [
        ["Q1", "single", 4484, "0,871 ± 0,008", "0,835 ± 0,011"],
        ["Q2", "multi", 2901, "0,787 ± 0,018", "0,721 ± 0,042"],
        ["Q3", "single", 2183, "0,806 ± 0,011", "0,799 ± 0,010"],
        ["Q4", "single", 314, "0,870 ± 0,023", "0,775 ± 0,032"],
        ["Q5", "multi", 2652, "0,839 ± 0,017", "0,734 ± 0,036"],
        ["Q6", "single", 2081, "0,643 ± 0,015", "0,494 ± 0,028"],
        ["Q7", "single", 1092, "0,938 ± 0,015", "0,830 ± 0,048"],
        ["Q8", "multi", 1566, "0,555 ± 0,012", "0,637 ± 0,011"],
        ["Q9", "single", 819, "0,852 ± 0,011", "0,756 ± 0,018"],
        ["Q10", "single", 1382, "0,902 ± 0,017", "0,809 ± 0,034"],
    ],
    col_widths=[8, 10, 10, 20, 20],
)

# ============================================================
# 7. Bang 6.3b - AUC-ROC / PR-AUC
# ============================================================
write_table(
    "07_auc_pr.xlsx",
    "Bảng 6.3 (b) — Độ đo mở rộng nhánh 1 (AUC-ROC, PR-AUC) — trung bình",
    ["Nhóm câu", "EM", "F1-macro", "R-macro", "AUC-ROC", "PR-AUC"],
    [
        ["what (Q2, Q5, Q8)", 0.7117, 0.6708, 0.6481, 0.9094, 0.7567],
        ["single (7 câu còn lại)", 0.8336, 0.7050, 0.7104, 0.8905, 0.7971],
    ],
    col_widths=[24, 10, 10, 10, 10, 10],
)

# ============================================================
# 8. Bang 6.4a - Ablation dau vao
# ============================================================
write_table(
    "08_ablation_dau_vao.xlsx",
    "Bảng 6.4 (a) — Ablation đầu vào (nhánh 1) — bỏ nhánh văn bản PhoBERT",
    ["Đầu vào", "what F1-macro", "single F1-macro", "single EM"],
    [
        ["Q+I (PhoBERT + ViT, đầy đủ)", 0.6682, 0.7089, 0.830],
        ["I-only (bỏ PhoBERT)", 0.5513, 0.5264, 0.591],
    ],
    col_widths=[30, 15, 16, 12],
)

# ============================================================
# 9. Bang 6.4c - Ablation ky thuat can bang (phan loai)
# ============================================================
write_table(
    "09_ablation_can_bang_phan_loai.xlsx",
    "Bảng 6.4 (c) — Ablation kỹ thuật cân bằng trên mô hình phân loại (nhánh 1)",
    ["Phương pháp", "what F1-macro", "single F1-macro", "single EM"],
    [
        ["Baseline", 0.6760, 0.7172, 0.8317],
        ["+ Weighted-BCE", 0.6780, 0.7057, 0.8297],
        ["+ Focal [10]", 0.6757, 0.7301, 0.8411],
        ["+ ASL [11]", 0.6608, 0.6866, 0.8222],
        ["+ Logit-Adjust [12]", 0.5452, 0.7144, 0.8167],
        ["+ Threshold-moving", 0.6759, 0.7353, 0.8372],
    ],
    col_widths=[24, 15, 16, 12],
)

# ============================================================
# 10. Bang 6.4d - Ablation Two-stage cRT
# ============================================================
write_table(
    "10_ablation_twostage.xlsx",
    "Bảng 6.4 (d) — Ablation Two-stage cRT trên mô hình sinh (nhánh 2) — quét RATIO_CAP & epoch",
    ["Cấu hình", "what F1", "single F1", "single EM"],
    [
        ["Baseline (Qwen FT)", 0.8310, 0.8670, 0.9330],
        ["r2 (hệ số=2,0)", 0.8722, 0.8921, 0.9325],
        ["r3 (hệ số=3,0)", 0.8680, 0.8920, 0.9350],
        ["r3_ep2 (hệ số=3,0; 2 epoch) — TỐT NHẤT (what)", 0.8809, 0.8931, 0.9342],
        ["r4 (hệ số=4,0) — tốt nhất câu đơn/EM", 0.8670, 0.9014, 0.9409],
    ],
    col_widths=[38, 12, 12, 12],
)

# ============================================================
# 11. IAA 3 vong hieu chinh guideline (Muc 3.5)
# ============================================================
write_table(
    "11_iaa_3vong.xlsx",
    "Bảng 3.5a — IAA qua 3 vòng hiệu chỉnh guideline (Giai đoạn 1)",
    ["Chỉ số", "Vòng 1", "Vòng 2", "Vòng 3 (chốt)"],
    [
        ["Số ảnh / số cặp QA", "100 / 297", "100 / 305", "100 / 298"],
        ["% đồng thuận — toàn bộ câu", "86,2%", "87,2%", "90,6%"],
        ["Cohen's κ — câu yes/no (gộp)", 0.864, 0.805, 0.866],
        ["Macro-avg κ (10 câu)", 0.736, 0.718, 0.854],
        ["Selection κ (đồng thuận chọn câu)", 1.000, 1.000, 1.000],
    ],
    col_widths=[34, 14, 14, 16],
)

# ============================================================
# 12. IAA kiem cheo 5%/batch (Muc 3.5)
# ============================================================
write_table(
    "12_iaa_batch.xlsx",
    "Bảng 3.5b — IAA kiểm chéo 5%/batch ở Giai đoạn 2 (% đồng thuận tuyệt đối)",
    ["Batch", "Chiều A (huy→dung)", "Chiều B (dung→huy)"],
    [
        ["Batch 2", "87,7%", "95,8%"],
        ["Batch 3", "94,7%", "100,0%"],
        ["Batch 4", "93,3%", "90,7%"],
        ["Batch 5", "96,1%", "—"],
    ],
    col_widths=[14, 22, 22],
)

# ============================================================
# 13. Thong ke quy mo va phan chia du lieu (Muc 3.6)
# ============================================================
write_table(
    "13_thong_ke_chia_tap.xlsx",
    "Bảng 3.6a — Thống kê quy mô và phân chia dữ liệu (chia theo ảnh)",
    ["Tập", "Số ảnh", "Cặp QA", "yes_no", "what", "how_many", "spatial"],
    [
        ["Train", 4443, 13672, 6244, 4972, 1487, 969],
        ["Validation", 635, 1911, 884, 687, 195, 145],
        ["Test", 1271, 3891, 1764, 1460, 399, 268],
        ["TỔNG", 6349, 19474, 8892, 7119, 2081, 1382],
    ],
    col_widths=[14, 10, 10, 10, 10, 12, 10],
)

# ============================================================
# 14. Phan bo nhan nguyen tu theo tung cau (Muc 3.6)
# ============================================================
write_table(
    "14_phan_bo_nhan.xlsx",
    "Bảng 3.6b — Phân bố nhãn nguyên tử theo từng câu (toàn bộ 19.474 cặp)",
    ["Câu", "Nhãn đa số (tỷ lệ)", "Nhãn thiểu số đáng chú ý (tỷ lệ)"],
    [
        ["Q1", "có (72,8%)", "không (27,2%)"],
        ["Q2", "không có (57,3%)", "sửa xe/rửa xe (4,3%); hàng rong/sạp bán (8,0%)"],
        ["Q3", "không (59,0%)", "có (41,0%)"],
        ["Q4", "không (81,2%)", "có (18,8%)"],
        ["Q5", "xe máy (50,9%)", "xe đạp (3,5%); ô tô (4,6%)"],
        ["Q6", "0 (35,1%), 1 (26,4%)", "4 (5,0%); 5+ (9,8%)"],
        ["Q7", "không (88,6%)", "có (11,4%)"],
        ["Q8", "không có (34,2%)", "mái che/ô dù (13,7%); chậu cây (16,0%)"],
        ["Q9", "không (78,9%)", "có (21,1%)"],
        ["Q10", "có (84,1%)", "không (15,9%)"],
    ],
    col_widths=[8, 24, 46],
)

print("\nDA TAO XONG 14 file .xlsx trong", OUT_DIR)
