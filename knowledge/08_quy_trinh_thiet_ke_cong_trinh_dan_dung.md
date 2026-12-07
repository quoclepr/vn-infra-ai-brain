# TÀI LIỆU KIẾN THỨC #8: QUY TRÌNH THIẾT KẾ CÔNG TRÌNH DÂN DỤNG (`[MÃ LĨNH VỰC: DD]`)

> **Phạm vi & Chống nhầm lẫn (Domain Gate):**
> - **Mã lĩnh vực:** **`DD`** (Nhà ở, chung cư, công trình công cộng: trường học, bệnh viện, văn phòng, khách sạn, TTTM, nhà hỗn hợp).
> - **Đơn vị bản vẽ CAD/BIM mặc định:** **`mm`** *(khác hoàn toàn `m` của Giao thông `GT` / Thủy lợi `TL` / Quy hoạch `QH`)*.
> - **⛔ CẤM TRỘN LẪN:** Không áp dụng tiêu chuẩn đường (`TCVN 4054:2005`, `TCVN 10380:2014`, `TCCS 38:2022`, `TDT VNRoad`, `QCVN 41:2024`) cho công trình `DD`; và ngược lại không áp dụng `QCVN 06:2022`, `TCVN 5687:2024`, đơn vị `mm` cho tuyến đường `GT`.
> - **Cập nhật lần cuối:** `2026-12-07` (Tổng hợp từ bộ tài liệu `quy-trinh-thiet-ke-dan-dung`).

---

## 1. Khung Pháp Quy Áp Dụng Cho Công Trình Dân Dụng (Từ `01/07/2026`)

### 1.1. Quản lý đầu tư xây dựng, Thẩm định, Chi phí & PCCC
- **Luật Xây dựng `135/2025/QH15`** & **`NĐ 217/2026/NĐ-CP`** *(hiệu lực `01/07/2026`, thay `NĐ 175/2024`)*:
  - **Thẩm định phân tầng mới:** Cơ quan chuyên môn về xây dựng (CMXD) tập trung thẩm định **BCNCKT / BCKTKT** (`Điều 35`, `Mẫu số 01, 02, 04 Phụ lục I`). Bước thiết kế triển khai **sau TKCS (TKKT/TKBVTC)** thông thường do **Chủ đầu tư tự tổ chức thẩm định và phê duyệt** (`Điều 41`, căn cứ báo cáo thẩm tra `Mẫu số 11`).
  - **BIM bắt buộc (`Điều 8`):** Áp dụng cho mọi công trình xây dựng mới **từ cấp II trở lên** (`TT 34/2026/TT-BXD`), không phân biệt nguồn vốn, triển khai ngay từ bước BCNCKT/BCKTKT; nộp qua CDE định dạng chuẩn mở **IFC** (và file gốc khi được yêu cầu).
  - **Chỉ dẫn kỹ thuật (`K3 Đ24`):** Bắt buộc lập thành tài liệu riêng cho công trình cấp đặc biệt, cấp I hoặc quy mô lớn, kỹ thuật phức tạp (**từ cấp II trở lên**), đưa vào HSMT.
  - **Thẩm tra bắt buộc (`Phụ lục IV`):** Chung cư, nhà ở tập thể và công trình công cộng (y tế, giáo dục, thể thao, văn hóa, thương mại, dịch vụ) **từ cấp II trở lên**; đóng dấu thẩm tra **`Mẫu số 14`** (`4–6 cm × 6–9 cm`).
- **Quản lý chất lượng, Chi phí, Hợp đồng, Năng lực, Vật liệu, Quyết toán, Bảo hiểm:** `NĐ 207/2026/NĐ-CP` (thay `06/2021`), `NĐ 206/2026/NĐ-CP` (thay `10/2021`), `NĐ 210/2026/NĐ-CP`, `NĐ 212/2026/NĐ-CP`, `NĐ 209/2026/NĐ-CP`, `NĐ 193/2026/NĐ-CP`, `NĐ 220/2026/NĐ-CP` (bảo hiểm bắt buộc công trình tối thiểu bằng giá trị đầy đủ khi hoàn thành), `TT 34/36/37/38/2026/TT-BXD` và **`QĐ 1986/QĐ-BXD`** (`18/11/2026`, thay `QĐ 348/QĐ-BXD` về BIM).
- **PCCC & CNCH (`Luật 55/2024/QH15`, `NĐ 105/2025/NĐ-CP`, `NĐ 347/2026/NĐ-CP` hiệu lực `15/09/2026`):**
  - Phân định **2 luồng thẩm định song song:** Cơ quan CMXD thẩm định phần xây dựng & chống khói lồng ghép trong BCNCKT; Cơ quan Công an thẩm định độc lập phần hệ thống PCCC, báo cháy, chữa cháy, cấp nước CC, đèn sự cố/PA, CNCH, điện PCCC (`Điều 9`, tối đa `06`/`10 ngày` làm việc).
  - **Ngưỡng bắt buộc thẩm định PCCC (`Phụ lục III NĐ 105/2025`):** Chung cư / Hỗn hợp / Khách sạn / Văn phòng `≥ 7 tầng` hoặc `≥ 3.000 m²`; Bệnh viện `≥ 5 tầng` hoặc `≥ 2.000 m²`; Trường phổ thông–ĐH `≥ 5 tầng` hoặc `≥ 3.000 m²`; Nhà trẻ/Mầm non `≥ 150 cháu` hoặc `≥ 2.000 m²`.
  - Từ `15/09/2026` (`NĐ 347/2026/NĐ-CP`): Bỏ thủ tục kiểm tra nghiệm thu PCCC tách rời, thay bằng biên bản nghiệm thu hoàn thành công trình/hạng mục PCCC theo pháp luật xây dựng.

### 1.2. Hệ thống QCVN & Lộ trình chuyển tiếp (`12/2026 – 03/2027`)
| QCVN | Phạm vi & Mốc hiệu lực | Yêu cầu thiết kế cốt lõi |
| :--- | :--- | :--- |
| `QCVN 06:2022/BXD` + SĐ `1:2023` | An toàn cháy (✅ Đang hiệu lực) | Bậc chịu lửa, khoang cháy, khoảng cách PCCC, lối thoát nạn, buồng thang N1/N2/N3, hút khói. |
| `QCVN 10:2025/BCA` | Phương tiện PCCC, CNCH (✅ Từ `30/12/2025`) | Báo cháy, chữa cháy tự động, cấp nước CC, bình chữa cháy, đèn exit/sự cố, loa PA, CNCH. |
| `QCVN 04:2021/BXD` + **SĐ `01:2026`** | Nhà chung cư (🔜 Hiệu lực **`15/12/2026`**) | Áp dụng cả mới & hiện hữu (6 tháng cải tạo): sạc xe điện khoang cháy riêng; tách ô tô vs xe máy (`≥ 2 m` hoặc vách `≥ 2 m`); **tủ đổi pin cách thang thoát nạn/sảnh thang máy/cửa `≥ 6 m`**; cảnh báo khí độc (`CO/HF`), ngắt điện tự động + khẩn cấp, camera `24/24`. |
| `QCVN 01:2021` → **`QCVN 01:2026/BXD`** | Quy hoạch ĐT&NT (🔜 Hiệu lực **`01/01/2027`**) | Bắt buộc trụ sạc xe điện tại bãi đỗ/TTTM/chung cư; ô tô mặt đất `25 m²/chỗ`, nhiều tầng/ngầm `10–30 m²/chỗ`, đi bộ `≤ 500 m`. Xem chuyển tiếp Mục 5.4. |
| `QCVN 09:2017` → **`QCVN 04-3:2026/BXD`** | Sử dụng năng lượng hiệu quả (🔜 **`01/02/2027`**) | Bắt buộc công trình xây mới/cải tạo **tổng diện tích sàn `≥ 2.500 m²`** (`OTTV`, `LPD`, `COP` HVAC). Xem chuyển tiếp Điều 3 `TT 61/2026`. |
| `QCVN 10:2024/BXD` | Tiếp cận sử dụng (✅ Từ `01/02/2025`) | Thay `QCVN 10:2014`: đường dốc `≤ 1:12`, thang máy, WC tiếp cận. |
| `QCVN 12:2014/BXD` | Hệ thống điện hạ áp ≤ `1.000V` (✅ Hiệu lực) | *(Dự thảo `QCVN 04-4:2026/BXD` thay thế hiện đang lấy ý kiến, chưa ban hành)*. |
| `QCVN 07:2023/BXD` + SĐ `1:2025` & **`QCVN 07-11:2026/BXD`** | HTKT & Bãi đỗ xe (🔜 `07-11` hiệu lực **`30/03/2027`**) | `QCVN 07-11:2026/BXD` (`TT 74/2026/TT-BXD`) quy định kỹ thuật, PCCC & trạm sạc bãi đỗ xe. |
| `QCVN 22:2016/BYT`, `QCVN 33:2019/BTTTT` | Chiếu sáng nơi làm việc & Cáp ngoại vi VT | Đều đang có hiệu lực. |

### 1.3. Bảng TCVN chuyên ngành Dân dụng (`DD`) — Cấm dùng bản hết hiệu lực
- **Kiến trúc & Khảo sát:** `TCVN 4319:2012` (công cộng), `TCVN 4451:2012` (nhà ở), `TCVN 9363:2012` (ĐCCT nhà cao tầng), `TCVN 9401:2024` (GNSS địa hình).
- **Kết cấu & Nền móng:** `TCVN 2737:2023` (thay `1995`, Đ11 & PL G thay PL M `5574:2018`), `TCVN 5574:2018` (BTCT), **`TCVN 5575:2024`** (thép — ⛔ cấm bản `2012`), `TCVN 9386:2012` (động đất), **`TCVN 9362:2026`** (nền — ⛔ cấm bản `2012`), **`TCVN 10304:2025`** (móng cọc — ⛔ cấm bản `2014`).
- **MEP:** `TCVN 9206:2012`, `TCVN 9207:2012`, Bộ `TCVN 7447` (`7447-5-54:2015`), `TCVN 9385:2012` (chống sét), `TCVN 7114-1:2008` (chiếu sáng), `TCVN 10251:2013` (ELV), **`TCVN 5687:2024`** (HVAC — ⛔ cấm bản `2010`), `TCVN 4513:1988` & `TCVN 4474:1987` (CTN).
- **PCCC:** `TCVN 3890:2023`, **`TCVN 7568-14:2025`** (báo cháy — ⛔ `TCVN 5738:2021` đã bị hủy bỏ), `TCVN 7336:2021` (Sprinkler).
- **BIM & Bản vẽ:** `TCVN 14177-1/2:2024` (ISO 19650), `TCVN 5571:2012`, `TCVN 7285:2003`, `TCVN 7286:2003`, `TCVN 8-24:2002`, `TCVN 4608:2012`, `TCVN 7284`.

---

## 2. Quy Trình Thiết Kế 1/2/3 Bước & 5 Bộ Môn Trọng Tâm
1. **Số bước thiết kế:** 1 bước (`BCKTKT` → `TKBVTC`), 2 bước (`BCNCKT/TKCS` → `TKBVTC`), 3 bước (`TKCS` → `TKKT` → `TKBVTC` cho công trình phức tạp/cấp đặc biệt/cấp I).
2. **Luồng phối hợp 5 bộ môn:**
   - **Kiến trúc:** Tổng MB, chỉ tiêu QH, giao thông/bãi đỗ xe chữa cháy, khoang cháy, thoát nạn, tiếp cận `QCVN 10:2024`, vỏ bao che năng lượng, cao độ hoàn thiện vs kết cấu, lỗ mở Builder's Work.
   - **Kết cấu:** ĐCCT (`TCVN 9363:2012`), mô hình 3D gió/động đất (`TCVN 2737:2023`, `9386:2012`), nền/móng cọc (`9362:2026`, `10304:2025`), BTCT/Thép (`5574:2018`, `5575:2024`), gia cường lỗ mở MEP.
   - **MEP:** Điện – Chiếu sáng – Chống sét – ELV (tách nguồn ưu tiên PCCC, tính ngắn mạch/sụt áp, Dialux, tách máng ELV); CTN (tách hoặc bảo vệ thể tích nước PCCC, độ dốc tự chảy); HVAC & Hút khói (`TCVN 5687:2024`, tăng áp thang N2/N3 `20–50 Pa`, van FD/MDF xuyên khoang cháy).
   - **PCCC & CNCH:** Tách đúng hồ sơ CMXD (phần XD + hút khói) vs Công an (báo cháy `7568-14:2025`, chữa cháy `7336:2021`, `QCVN 10:2025/BCA`), lập **Ma trận liên động (Cause & Effect)** với thang máy/cửa từ/HVAC/PA/trạm sạc.
   - **Dự toán & Chỉ dẫn kỹ thuật:** Lập đủ 6 khoản mục ($G_{XD}, G_{TB}, G_{QLDA}, G_{TV}, G_K, G_{DP}$) theo `TT 36–38/2026/TT-BXD`, bảo hiểm `NĐ 220/2026`, kiểm soát bẫy đơn vị (`100m³`/`100m²`/`tấn`), bẫy trùng đào đất/cốt thép, không vượt TMĐT duyệt; công trình cấp II+ bắt buộc lập **Chỉ dẫn kỹ thuật riêng**.

---

## 3. Phối Hợp BIM – CAD & Kiểm Soát Xung Đột (Clash Detection)
- **BIM theo `QĐ 1986/QĐ-BXD` & `TCVN 14177`:** Chuyển từ `LOD` sang **`LOIN` (Level of Information Need)**; chu trình `EIR → BEP → CDE (WIP / Shared / Published / Archive) → AIM`. Khóa chung 1 điểm gốc VN-2000 & cao độ Hòn Dấu giữa tất cả bộ môn.
- **Thứ tự ưu tiên tránh va chạm (6 cấp từ cứng → mềm):** (1) Kết cấu chịu lực → (2) Ống thoát nước tự chảy → (3) Ống gió lớn (HVAC/Hút khói) → (4) Ống PCCC chính & Chiller → (5) Máng cáp Điện/PCCC → (6) Ống cấp áp lực nhỏ, nước ngưng, ELV, nhánh Sprinkler. Đưa **Hard Clash về `0`** trước khi xuất `Published` / đóng dấu TKBVTC.
- **Quy cách xuất bản vẽ CAD/PDF (`mm`):** Khổ & lề `TCVN 7285:2003` (trái `20 mm`, còn lại `10 mm`), khung tên `TCVN 5571:2012` đủ chữ ký + ô chờ đóng dấu thẩm định/thẩm tra `4–6 cm × 6–9 cm` (`Mẫu số 14`), tỷ lệ `TCVN 7286:2003`, nét `TCVN 8-24:2002`, chữ Unicode `TCVN 4608:2012`.

---

## 4. Checklist QC, Thẩm Tra Chéo 3 Chiều & Biểu Mẫu Hồ Sơ
- **Đối chiếu 3 chiều:** `Trục 1 (Pháp lý, QH, PCCC, Cấp CT)` ↔ `Trục 2 (BIM/IFC, Bản vẽ 5 bộ môn, Thuyết minh, Bảng tính)` ↔ `Trục 3 (BOQ, Dự toán 6 khoản mục, Chỉ dẫn kỹ thuật)`.
- **Phân cấp lỗi:** 🔴 Nghiêm trọng (cấm phát hành) / 🟠 Trung bình (sửa trước khi trình) / 🟡 Nhẹ (tối ưu).
- **Biểu mẫu hành chính chuẩn:** `Mẫu số 01/04` (tờ trình BCNCKT/BCKTKT), `Mẫu số 02` (BCKQ thẩm tra TKCS), `Mẫu số 11` (BCKQ thẩm tra sau TKCS để CĐT tự thẩm định/duyệt), `Mẫu số 14` (dấu thẩm tra/thẩm định).
