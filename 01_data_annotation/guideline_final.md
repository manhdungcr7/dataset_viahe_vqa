# Guideline — v2 Vòng 3 (Round 3)
## Vietnamese Sidewalk VQA — Hướng dẫn gán nhãn & trả lời câu hỏi

> **Phiên bản:** v2 Round 3 — 2026-06-25
> **Người dùng:** 2 annotator, đọc và thống nhất TRƯỚC khi gán.
> **Mục tiêu:** mỗi câu hỏi, với BẤT KỲ ảnh nào, chỉ có **DUY NHẤT một đáp án đúng** theo guideline này.
>
> **Thay đổi so với Round 2 (v2):**
> 1. **Q11 bị bỏ** — câu đếm nhóm vi phạm loại khỏi bộ câu hỏi.
> 2. **Q4** bỏ nhãn `xà bần` — vật liệu không cụ thể → dùng `thiết bị/vật liệu`.
> 3. **Q8** gộp `mái tôn-mái che cố định` và `ô-dù di động` thành một nhãn `mái che/ô dù`; đổi `thùng rác cá nhân` thành `thùng rác/bọc rác cá nhân` — còn **5 nhãn** cụ thể + `không có`.

---

## BẢNG CÂU HỎI (v2 Round 1)

| Câu | Dạng | Nội dung | So với v1 |
|---|---|---|---|
| **Q1** | yes/no | Tổng — có vi phạm không | không đổi |
| **Q2** | phân loại | Loại kinh doanh lấn chiếm | không đổi |
| **Q3** | yes/no | Biển hiệu/quảng cáo lấn chiếm | không đổi |
| **Q4** | phân loại | Loại vật liệu/máy móc lấn chiếm | không đổi |
| **Q5** | phân loại (multi) | Loại phương tiện đỗ trái phép | không đổi |
| **Q6** | đếm | Số phương tiện đỗ trái phép | không đổi |
| **Q7** | yes/no | Có xe đang di chuyển vi phạm không | **đổi: 3 nhãn → yes/no** |
| **Q8** | phân loại (multi) | Loại vật cản/cấu trúc lấn chiếm | **đổi: bỏ "vật cản khác", còn 6 nhãn cụ thể** |
| **Q9** | yes/no | Hư hỏng hạ tầng nguy hiểm | không đổi |
| **Q10** | yes/no (spatial) | Lối đi bộ còn thông suốt không | không đổi |
**Tổng: 10 câu** — 5 yes/no (Q1, Q3, Q7, Q9, Q10) · 2 phân loại đơn (Q2, Q4) · 2 phân loại multi (Q5, Q8) · 1 đếm (Q6).

---

# PHẦN A — ĐỊNH NGHĨA

## A1. Vỉa hè (hè phố) là gì

**Vỉa hè (hè phố)** là phần đường đô thị nằm **giữa mép đường xe chạy (bó vỉa/lề) và ranh giới đất tư** (tường nhà, hàng rào, mặt tiền cửa hàng). Chức năng chính: **dành cho người đi bộ** và bố trí hạ tầng đô thị (cây xanh, cột điện, biển báo, hố ga).

**Dấu hiệu nhận biết trong ảnh:** dải lát gạch/bê tông chạy dọc, tiếp giáp mép đường xe chạy (thường có bó vỉa/gờ phân cách), phía trong là mặt tiền nhà/cửa hàng; thường có cột điện, cây đô thị, hố ga dọc theo.

**Người đi bộ** — theo Luật TTATGT đường bộ 2024 — **bao gồm cả người khuyết tật dùng xe lăn**.

## A2. "Lấn chiếm / sử dụng vỉa hè không đúng quy định" là gì

Là **mọi hành vi chiếm dụng bề mặt (hoặc không gian) vỉa hè ngoài mục đích đi bộ, mà không có giấy phép**. Bộ câu hỏi bao gồm 6 nhóm vi phạm:

| Nhóm | Hành vi | Câu hỏi | Căn cứ |
|---|---|---|---|
| **1. Kinh doanh / biển hiệu** | bán hàng, dịch vụ, bày hàng, biển hiệu trên hè | Q2, Q3 | NĐ 168/2024 Điều 12 kh.7 |
| **2. Vật liệu / máy móc** | tập kết vật liệu xây dựng, máy móc, vật tư | Q4 | NĐ 168/2024 Điều 12 kh.9 |
| **3. Đỗ xe trái phép** | đỗ xe máy / ô tô / xe đạp trên vỉa hè | Q5, Q6 | NĐ 168/2024 Điều 7 kh.2đ |
| **4. Xe đi trên vỉa hè** | điều khiển xe chạy dọc trên vỉa hè | Q7 | NĐ 168/2024 Điều 7 kh.7a |
| **5. Vật cản / cấu trúc** | đặt vật cản, tự xây bục/bậc/mái tôn nhô ra | Q8 | NĐ 168/2024 Điều 12 kh.11a |
| **6. Hư hỏng hạ tầng** | mặt hè vỡ/lún, nắp cống mất → nguy hiểm | Q9 | Luật 36/2024 Điều 77 |

**Nguyên tắc cốt lõi:** chỉ cần **"đặt, để trái phép"** là vi phạm — **không cần điều kiện "gây cản trở"**. Vỉa hè còn rộng vẫn vi phạm nếu đặt vật không phép. (Quy tắc chừa 1,5m của NĐ 165/2024 là điều kiện để **cấp phép** sử dụng tạm, không phải ngưỡng miễn trách nhiệm.)

## A3. KHÔNG phải vi phạm (hạ tầng hợp pháp)

Các thứ sau **KHÔNG gán vi phạm**, mọi câu liên quan trả lời `không` hoặc `không có`:

- **Cây xanh đô thị** do nhà nước trồng: cây lớn, thẳng hàng dọc phố, trong bồn/ô cây xây sẵn cố định (TCVN 9257:2012).
- **Cột điện, trụ đèn, tủ điện, biển báo giao thông, đèn tín hiệu, nắp hố ga còn nguyên vẹn.**
- **Thùng rác / ghế đá công cộng** do đô thị đặt (đồng bộ, có màu/logo thành phố, cố định).
- **Quốc kỳ** treo từ tường/ban công vươn ra phía vỉa hè.
- **Xe lăn người khuyết tật** di chuyển trên vỉa hè.
- **Xe cắt ngang vuông góc qua vỉa hè để vào cổng/nhà/cơ quan** (thấy rõ cổng/cửa) — ngoại lệ tại Điều 7 kh.7a.

## A4. Nguyên tắc phân loại — mỗi vật/hành vi chỉ thuộc MỘT lớp

**4 nguyên tắc gốc:**
- **(P1) Lớp chuyên biệt trước, "còn lại" sau:** ưu tiên lớp chuyên biệt (kinh doanh / vật liệu / đỗ xe / xe chạy / hư hỏng). **Vật cản Q8 là lớp CÒN LẠI**, chỉ dùng khi vật không thuộc lớp nào khác.
- **(P2) Chức năng quyết định, không theo hình dáng:** xe đang sửa tại tiệm = dịch vụ kinh doanh, không phải "xe đỗ"; ghế phục vụ khách quán = kinh doanh, không phải vật cản.
- **(P3) Một vật chỉ tính MỘT lần:** đã gán lớp nào thì không gán lại lớp khác cho vật đó.
- **(P4) Theo điều khoản luật:** mỗi lớp = một khoản riêng của NĐ 168/2024.

**Cây quyết định** (xét MỖI thứ chiếm dụng vỉa hè, dừng ở nhánh ĐÚNG đầu tiên):

1. Là **HƯ HỎNG MẶT HÈ** (gạch vỡ / hố / ổ gà / nắp cống mất) gây nguy hiểm? → **Q9**
2. Là **PHƯƠNG TIỆN giao thông**?
   - đang **di chuyển dọc** hè → **Q7 = `có`**
   - **cắt ngang** vào cổng/nhà → hợp lệ, **Q7 = `không`**
   - **đứng yên** → **Q5/Q6**
   - *Ngoại lệ:* xe đang **sửa** tại tiệm / xe **trưng bày** bán → sang nhánh 3
3. Là **hoạt động / vật phục vụ KINH DOANH** (bán hàng, ăn uống, sửa/rửa xe, bày hàng, biển hiệu dựng hè, bàn ghế phục vụ khách, ô/dù che phục vụ kinh doanh)? → **Q2 / Q3**
4. Là **VẬT LIỆU XÂY DỰNG / MÁY MÓC / THIẾT BỊ / VẬT TƯ**? → **Q4**
5. **CÒN LẠI** — không thuộc nhánh 1–4 → **Q8**

> **Q1** = `có` nếu BẤT KỲ nhánh nào cho ra vi phạm; `không` nếu hè trống hoặc chỉ có hạ tầng hợp pháp (A3).

---

# PHẦN B — NGUYÊN TẮC TRẢ LỜI CHUNG

1. **Cần ẢNH:** chỉ trả lời dựa trên thứ **nhìn rõ** trong ảnh. Không suy đoán, không bịa.
2. **Một đáp án xác định:** đọc guideline này, hai người nhìn cùng ảnh phải cho **cùng một đáp án**.
3. **Mơ hồ thì BỎ CÂU:** ảnh mờ/khuất/không phân biệt được → không đưa câu đó vào dataset. Thà ít câu chắc hơn đoán mò.
4. **Ngưỡng "đáng kể":** rác vụn lẻ tẻ (1 vỏ chai, 1 túi nilon nhỏ) → bỏ qua, không tính vi phạm.
5. **Format đáp án:**
   - Yes/no: `có` / `không` (viết thường, không dấu chấm).
   - Phân loại đơn: chọn **nhãn chuẩn** trong danh mục; không có → `không có`.
   - Phân loại multi (Q5, Q8): chọn **tất cả** nhãn thấy rõ, nối bằng ` và ` **theo đúng thứ tự danh sách**.
   - Đếm (Q6): một **chữ số nguyên**; không có → `0`.

---

# PHẦN C — HƯỚNG DẪN TỪNG CÂU

## Q1. "Vỉa hè trong ảnh có coi là bị lấn chiếm hoặc vi phạm quy định sử dụng không?"
**Dạng:** yes/no — `có` / `không`

- `có` nếu xuất hiện ít nhất một trong 6 nhóm vi phạm (A2).
- `không` nếu hè trống hoặc chỉ có hạ tầng hợp pháp (A3).
- **Ca biên:** chỉ rác vụn lẻ tẻ → `không`. Chỉ cây đô thị / cột điện / thùng rác công cộng → `không`.
- *Câu tổng: bất kỳ Q2–Q9 nào có vi phạm → Q1 = `có`.*

---

## Q2. "Loại hình kinh doanh nào sau đây đang lấn chiếm vỉa hè trong ảnh?"
**Dạng:** phân loại (nhiều → nối ` và ` theo thứ tự bảng) — **Căn cứ:** NĐ 168/2024 Điều 12 kh.7

**Đáp án:** `quán ăn / quán nước` · `hàng rong / sạp bán` · `xe đẩy bán hàng` · `sửa xe / rửa xe` · `cắt tóc / làm đẹp` · `cửa hàng bày hàng ra hè` · `trưng bày xe để bán` · `xổ số` · `không có`

| Nhãn chuẩn | Bao gồm |
|---|---|
| `quán ăn / quán nước` | bàn ghế ăn uống, cà phê, trà đá... bày trên hè (kể cả ô/dù đi kèm phục vụ quán) |
| `hàng rong / sạp bán` | sạp rau củ, trái cây, hoa, đồ ăn, thịt cá bày bán |
| `xe đẩy bán hàng` | xe đẩy có bánh hoặc **thiết bị/quầy bán hàng cố định không có bánh xe** (máy xay nước mía, tủ kem, bếp lò nhỏ, quầy tủ kính...) đặt trực tiếp trên hè để bán; **kể cả dịch vụ nhỏ dùng bàn/tủ nhỏ** (sửa đồng hồ, đánh chìa khóa, sửa/đánh giày...); kể cả ô/dù đi kèm |
| `sửa xe / rửa xe` | tiệm sửa/rửa xe đang hoạt động (xe chờ sửa, đồ nghề) |
| `cắt tóc / làm đẹp` | cắt tóc, gội đầu, làm móng trên hè |
| `cửa hàng bày hàng ra hè` | tạp hóa, quần áo, giày dép, đồ gia dụng, phụ tùng... bày tràn ra hè |
| `trưng bày xe để bán` | showroom bày xe máy/ô tô ra hè |
| `xổ số` | người bán vé số, sạp xổ số chiếm dụng vỉa hè |
| `không có` | không có hoạt động kinh doanh nào chiếm dụng hè |

- **Tính kể cả không có người:** bày hàng / bố trí bàn ghế = vi phạm dù chưa có khách.
- **Ô/dù phục vụ kinh doanh → ghi vào Q2, KHÔNG ghi thêm Q8.** (P3)
- Chắc là kinh doanh nhưng không rõ loại → `cửa hàng bày hàng ra hè`, hoặc bỏ câu.

**Phân biệt 3 nhóm dễ nhầm (dừng ở điều kiện đúng đầu tiên):**

| # | Điều kiện | → Nhãn |
|---|---|---|
| 1 | Có bộ **bàn + ghế** cho khách **ngồi tại chỗ** là hình thức chính | `quán ăn / quán nước` |
| 2 | Có **xe đẩy bánh / máy / thiết bị / quầy** để bán hàng (kể cả cố định không bánh xe) | `xe đẩy bán hàng` |
| 3 | Bày hàng **mang đi** trên sạp/mẹt/bạt/gánh, không bàn ghế, không thiết bị bán hàng | `hàng rong / sạp bán` |

- **Ca biên máy xay nước mía / tủ kem:** không có bánh xe nhưng là thiết bị bán hàng → nhãn `xe đẩy bán hàng` (tiêu chí là mục đích bán hàng, không phải có bánh hay không).
- **Chồng ghế xếp tại quán ăn/dịch vụ** (dù chưa bày ra, dù chưa có khách): mục đích vẫn là phục vụ kinh doanh → Q2 (`quán ăn / quán nước`). Chỉ tính Q8 khi ghế rõ ràng là **đồ cá nhân hộ dân** không liên quan đến hoạt động kinh doanh nào trên hè.

- Tiệm sửa/rửa xe → `sửa xe / rửa xe`, **không** tính sang đỗ xe Q5.
- Xe trưng bày bán → `trưng bày xe để bán`, **không** tính sang đỗ xe Q5.

---

## Q3. "Có biển hiệu/biển quảng cáo nào trong ảnh bị coi là lấn chiếm vỉa hè không?"
**Dạng:** yes/no — `có` / `không` — **Căn cứ:** NĐ 168/2024 Điều 12 kh.7

- `có`: biển **cắm/dựng trên mặt vỉa hè** (chân biển/standee/bảng chữ A chạm mặt hè); hoặc **treo lên cây xanh đô thị / cột đèn / hạ tầng hè**.
- `không`: biển **gắn trên tường nhà**, treo từ mặt tiền nhà — không chạm bề mặt hè, không gắn vào hạ tầng hè.
- **Mấu chốt:** chân biển hoặc điểm gắn thuộc hạ tầng hè = `có`; gắn từ tường nhà trở vào = `không`. Không phân biệt được → bỏ câu.

---

## Q4. "Loại vật liệu/thiết bị/vật tư hoặc máy móc nào sau đây đang lấn chiếm vỉa hè trong ảnh?"
**Dạng:** phân loại (nhiều → nối ` và `) — **Căn cứ:** NĐ 168/2024 Điều 12 kh.9

**Đáp án:** `cát` · `gạch` · `đá` · `xi măng` · `sắt thép` · `gỗ` · `ống nước` · `máy xúc` · `máy trộn bê tông` · `xe lu` · `giàn giáo` · `thiết bị/vật liệu` · `không có`

**Nhãn:** `cát` / `gạch` / `đá` / `xi măng` / `sắt thép` / `gỗ` / `ống nước` / `máy xúc` / `máy trộn bê tông` / `xe lu` / `giàn giáo` / `thiết bị/vật liệu` (dùng khi nhìn rõ là vật liệu hoặc thiết bị xây dựng/sản xuất nhưng không rõ loại cụ thể) / `không có`.

**Phép thử Q4:** *"Đây có phải nguyên vật liệu / máy móc / thiết bị để XÂY DỰNG hoặc SẢN XUẤT–GIA CÔNG không?"*
- Có → Q4.
- **Hàng tiêu dùng bán lẻ** (quần áo, đồ ăn, đồ gia dụng) → không phải Q4 → kinh doanh Q2.
- **Đồ sinh hoạt đặt làm vật cản** (chậu cây, thùng rác, ghế bàn cá nhân) → không phải Q4 → vật cản Q8.
- Có biển/rào công trình thi công (có thể được cấp phép) → không khẳng định vi phạm, bỏ câu.

---

## Q5. "Loại phương tiện nào sau đây đang đỗ trái phép trên vỉa hè trong ảnh?"
**Dạng:** phân loại multi (nối ` và ` theo thứ tự) — **Căn cứ:** NĐ 168/2024 Điều 7 kh.2đ · Điều 6 kh.2đ

**Đáp án:** `xe máy` · `ô tô` · `xe đạp` · `xe đạp điện` · `xe ba gác` · `xe tải` · `không có`

**Nhãn:** `xe máy` / `ô tô` / `xe đạp` / `xe đạp điện` / `xe ba gác` / `xe tải` / `không có`.

- `không có` = không có xe nào **đứng yên** trên mặt vỉa hè.
- Có xe đỗ → chọn **tất cả** loại thấy rõ (vd `xe máy và ô tô`).
- **Không tính:** xe cắt ngang vào nhà; xe lăn; xe đang sửa tại tiệm (đã thuộc Q2); xe đang di chuyển (thuộc Q7).
- Không phân biệt được đỗ hay đang chạy → bỏ câu.

---

## Q6. "Trong ảnh có bao nhiêu phương tiện bị coi là đỗ trái phép trên vỉa hè?"
**Dạng:** đếm — một **chữ số nguyên**; không có → `0`

- Đếm từng xe rời đỗ trái phép. Loại trừ tương tự Q5.
- Quá nhiều / bị che, đếm không chắc → bỏ câu. Phải khớp: Q5 = `không có` ⇒ Q6 = `0`.

---

## Q7. "Có xe nào đang di chuyển vi phạm trên vỉa hè trong ảnh không?"
**Dạng:** yes/no — `có` / `không` — **Căn cứ:** NĐ 168/2024 Điều 7 kh.7a

- `có`: xe đang **chạy dọc** trên hè (motion blur, bánh nghiêng đang lăn, tư thế lái đang điều khiển) hoặc người **đang dắt xe đi tới theo hướng dọc hè**.
- `không`: không có xe di chuyển dọc hè (hè trống; chỉ có xe đứng yên → thuộc Q5; hoặc xe chỉ cắt ngang vào nhà).

**Các trường hợp loại trừ → Q7 = `không`:**

| Trường hợp | Lý do |
|---|---|
| Xe cắt ngang vuông góc qua hè vào cổng/nhà (thấy rõ cổng/cửa) | Ngoại lệ Điều 7 kh.7a |
| Xe lăn người khuyết tật | Hợp lệ theo Luật 36/2024 |
| Người dắt xe quay đầu để dựng đỗ tại chỗ | Kết quả là đỗ, không di chuyển dọc |

- Ảnh tĩnh không phân biệt được đứng yên hay đang chạy → **bỏ câu**.

---

## Q8. "Vỉa hè trong ảnh có loại vật cản/cấu trúc nào sau đây đang lấn chiếm?"
**Dạng:** phân loại multi (chọn tất cả, nối ` và ` theo thứ tự) — **Căn cứ:** NĐ 168/2024 Điều 12 kh.11a

**Đáp án:** `chậu cây cá nhân` · `thùng rác/bọc rác cá nhân` · `bục-bậc tự xây` · `mái che/ô dù` · `ghế-bàn cá nhân` · `không có`

| # | Nhãn | Định nghĩa |
|---|---|---|
| 1 | `chậu cây cá nhân` | chậu/bồn cây cảnh của hộ dân/cửa hàng, đặt ngoài quy hoạch. **Không tính** cây xanh đô thị trong bồn xây sẵn (A3). |
| 2 | `thùng rác/bọc rác cá nhân` | thùng xốp, xô, bao tải/bọc rác do hộ dân/cửa hàng tự đặt. **Không tính** thùng công cộng (đồng bộ, có logo thành phố). |
| 3 | `bục-bậc tự xây` | bục bê tông / khung sắt / bậc tam cấp / bệ gạch tự xây **nhô ra chiếm mặt hè**. |
| 4 | `mái che/ô dù` | mái tôn/mái che cố định (bắt vít/hàn/xây gắn) **hoặc** ô/dù gấp di động — nhô ra chiếm không gian hè. **Chỉ dùng khi không phục vụ kinh doanh** — mái/ô/dù đi kèm quán/xe đẩy/sạp đã thuộc Q2. |
| 5 | `ghế-bàn cá nhân` | ghế nhựa, ghế đá, bàn gỗ/sắt... là **đồ cá nhân hộ dân** đặt trên hè, không liên quan đến bất kỳ hoạt động kinh doanh nào. Ghế/bàn thuộc quán ăn/dịch vụ (dù xếp chồng, dù chưa có khách) → Q2. |
| 6 | `không có` | không có vật cản/cấu trúc cá nhân nào trên hè. |

**Quy tắc gate:** không thấy loại nào → `không có`. Thấy nhiều → liệt kê hết theo thứ tự bảng (vd `chậu cây cá nhân và bục-bậc tự xây`).

**Vật không thuộc 5 nhãn trên** (vd hàng rào/cọc chắn tư nhân, bình gas, phuy nước, tủ/kệ cũ...) → **bỏ câu**.

**Phép thử kinh doanh (Q2) vs vật cản (Q8):**
*"Vật này có đang phục vụ bán hàng/dịch vụ ngay trên hè không?"*
- Có (hoặc rõ ràng thuộc quán/dịch vụ) → Q2: bàn ghế bày ra đón khách; ghế xếp chồng của quán; ô/dù/mái che cho quán/xe đẩy.
- Không (đồ cá nhân hộ dân, không liên quan kinh doanh) → Q8: ghế đá/ghế nhựa cá nhân trước nhà dân → `ghế-bàn cá nhân`; mái tôn/ô/dù nhô ra hè không phục vụ kinh doanh → `mái che/ô dù`.

**Không phân biệt được cá nhân vs công cộng** (thùng rác cá nhân hay công cộng; chậu cây cá nhân hay cây đô thị) → **bỏ câu**.

---

## Q9. "Bề mặt vỉa hè có bị bong tróc/sụt lún hoặc nắp cống hỏng/mất tạo hố, ổ gà, ổ voi gây nguy hiểm cho người đi bộ (kể cả người khuyết tật đi xe lăn) không?"
**Dạng:** yes/no — `có` / `không` — **Căn cứ:** Luật 36/2024 Điều 77

- `có`: gạch vỡ tạo mảnh nhọn/hố, ổ gà, ổ voi, nắp cống mất/lõm/hỏng, sụt lún rõ — **nằm trên lối đi** và gây nguy cơ vấp ngã/thương (hoặc chặn bánh xe lăn).
- `không`: mặt hè còn nguyên; hoặc chỉ bong tróc/nứt bề mặt không tạo hố; hoặc hư hỏng ở gốc cây ngoài lối đi.
- **Ngưỡng cụ thể:** mất/bung nguyên ≥ 1 viên gạch (tạo hố/khoảng trống lộ nền) trên lối đi → `có`, dù xung quanh hè vẫn còn nguyên.
- **Phép thử:** *"Người đi bộ hoặc xe lăn có thể vấp/kẹt/bị thương ở chỗ này không?"* Có → `có`.
- Lệch nặng về `không` → báo cáo PABAK / Gwet's AC1 + %exact, không chỉ Cohen's κ.

---

## Q10. "Người đi bộ còn lối đi thông suốt trên vỉa hè trong ảnh không?"
**Dạng:** yes/no (spatial) — `có` / `không` — **Bối cảnh:** NĐ 165/2024 Điều 21 (1,5m)

- **Câu mô tả không gian, không phải phán quyết vi phạm.** Hỏi hệ quả (còn đi được không), độc lập với việc hè có vi phạm hay không. Ví dụ: 1 chậu cây cá nhân nhỏ (Q8 = vi phạm) nhưng hè vẫn còn lối rộng → Q10 = `có`.

**Trả lời `có` khi:**
- Nhìn thấy **khoảng trống liên tục** trên mặt hè — dù hẹp, dù phải lách — đủ để 1 người trưởng thành đi qua **mà không cần bước xuống lòng đường**.
- Hè bị chiếm **một phần** (một bên hoặc từng đoạn) nhưng vẫn còn lối đi bên còn lại.
- Hè trống hoàn toàn.

**Trả lời `không` khi:**
- Vật cản / xe / hàng quán **lấp kín toàn bộ bề ngang hè** — không còn khoảng trống nào để đi qua trên hè.
- Lối còn lại quá hẹp: **người phải nghiêng người / bước chân ra khỏi hè** mới qua được → coi là buộc xuống đường.
- Nhìn thấy người đi bộ trong ảnh **đang đi dưới lòng đường** do hè bị chặn.

**Ca biên:**
- Xe máy đỗ hàng dài nhưng vẫn còn khe đủ 1 người đi giữa xe và tường → `có`.
- Bàn ghế quán trải từ tường ra đến sát bó vỉa, không còn lối nào → `không`.
- Không nhìn được toàn bộ bề rộng hè (góc chụp quá hẹp, bị che khuất) → **bỏ câu**.

---

# PHẦN D — CƠ SỞ PHÁP LÝ

| Văn bản | Nội dung dùng trong guideline |
|---|---|
| **Luật TTATGT đường bộ 2024** (36/2024/QH15), Điều 77 | vỉa hè dành cho người đi bộ; xe lăn người khuyết tật đi như người đi bộ; nhà nước bảo đảm hè an toàn |
| **NĐ 168/2024/NĐ-CP** (hiệu lực 01/01/2025) | Điều 12 kh.7 (kinh doanh/biển hiệu, 2–3tr); kh.9 (máy móc/thiết bị/vật liệu, 3–5tr); kh.11a (vật cản, 6–8tr); Điều 7 kh.2đ (xe máy đỗ vỉa hè); kh.7a (xe máy đi trên vỉa hè, trừ đi qua vào nhà); Điều 6 kh.2đ (ô tô đỗ vỉa hè) |
| **NĐ 165/2024/NĐ-CP**, Điều 21 | sử dụng tạm vỉa hè phải có giấy phép và chừa tối thiểu 1,5m cho người đi bộ |
| **TCVN 9257:2012** | quy hoạch cây xanh đô thị (cây nhà nước trồng là hạ tầng hợp pháp) |

> **Nguyên tắc pháp lý:** khoản 11a chỉ cần "đặt, để trái phép", không đòi "gây cản trở". Mốc 1,5m là điều kiện cấp phép, không phải ngưỡng miễn tội.

---

# PHẦN E — GHI CHÚ v2 VÒNG 2

## E1. Mục tiêu vòng này

Cải thiện IAA cho các câu yếu ở Round 1: Q8 (κ=0.527, 62.8%), Q2 (κ=0.618, 72.4%), Q1/Q4 (mẫu nhỏ). Mục tiêu: κ ≥ 0.7 mỗi câu (hoặc F1 ≥ 0.75 với câu multi-label). Sau vòng này nếu đạt → tiến hành gán full dataset.

## E2. Quy trình 3 bước (2 annotator, không có chuyên gia ngoài)

**Bước 1 — IAA calibration (Vòng 1 này):**
Cả 2 cùng gán **150 ảnh** độc lập → tính κ / F1 → thảo luận bất đồng → nếu κ ≥ 0.8 thì proceed. 150 ảnh đã đồng thuận sau thảo luận = **Gold Set** (lưu lại dùng Bước 3).

**Bước 2 — Gán toàn bộ dataset (rolling batch):**
- Chia ~8.850 ảnh còn lại: mỗi người ~4.425 ảnh, gán độc lập.
- Làm theo **lô**: lô 1 = 200 ảnh (thử nghiệm), lô 2 trở đi = 500 ảnh/lô.
- Sau mỗi lô: lấy ngẫu nhiên **10% lô 1 (20 ảnh), 5% từ lô 2 trở đi (25 ảnh)** trộn ẩn vào → người kia gán lại → kiểm tra agreement.

**Bước 3 — Spot-check chất lượng mỗi lô:**

| Kết quả spot-check | Hành động |
|---|---|
| ≥ 85% đồng thuận | Chấp nhận lô, làm lô tiếp theo |
| 75–84% | Thảo luận nhanh — xem bất đồng tập trung câu nào → làm rõ guideline → tiếp tục (không cần gán lại) |
| < 75% | Dừng, tìm nguyên nhân, gán lại lô đó |

## E3. Đo lường bắt buộc

| Câu | Thống kê |
|---|---|
| Q1, Q3, Q9, Q10 (yes/no) | Cohen's κ + %exact |
| Q7 (yes/no, kỳ vọng lệch) | PABAK / Gwet's AC1 + %exact + Cohen's κ để tham chiếu |
| Q2, Q4 (phân loại đơn) | κ per-label (one-vs-rest) + overall accuracy |
| Q5, Q8 (phân loại multi) | κ per-label + multi-label F1 |
| Q6 (đếm) | %exact + MAE |

## E4. Bẫy thường gặp ở Vòng 3

| Bẫy | Câu | Cách tránh |
|---|---|---|
| Gán Q8 cho mái/ô/dù đang phục vụ quán | Q8 | Mái/ô/dù phục vụ kinh doanh → Q2, không tính Q8 |
| Q7 = `có` cho xe cắt ngang vào nhà | Q7 | Cắt ngang vào cổng/nhà = `không` (xem bảng loại trừ Q7) |
| Không phân biệt được thùng rác cá nhân vs công cộng | Q8 | Không chắc → bỏ câu theo B3 |
| Vật không thuộc 5 nhãn Q8 → gán nhãn không có | Q8 | Không thuộc 5 nhãn → **bỏ câu** |
| Dùng `xà bần` cho Q4 | Q4 | Nhãn đã bỏ → dùng `thiết bị/vật liệu` nếu không rõ loại |

## E5. Quy trình sau Vòng 3

- Vòng 3 là vòng **"frozen"** — không sửa guideline, không thêm/bớt câu. Kết quả IAA vòng này dùng để báo cáo chính thức.
- Nếu κ ≥ 0.7 tất cả câu → **tiến hành gán full dataset** (Bước 2 theo E2).
- Ca thật sự mơ hồ sau thảo luận → đánh dấu `ambiguous`, loại khỏi dataset.
