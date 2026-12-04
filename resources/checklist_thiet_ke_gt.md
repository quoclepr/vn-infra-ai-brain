# Checklist Tự Rà Soát Hồ Sơ Thiết Kế Hạ Tầng Giao Thông (`v3.0 · 12/2026`)

Dùng checklist này trước khi bàn giao thuyết minh, bảng tính, bản vẽ CAD hoặc bảng khối lượng – dự toán:

## 1. Pháp lý & Thông số đầu bài (Khóa hiệu lực từ `01/07/2026`)
- [ ] Tên dự án, địa điểm (**tỉnh Khánh Hòa** sau sáp nhập `01/07/2025`, trừ khi hồ sơ quy định tỉnh khác), phân loại đường (**Luật Đường bộ 35/2024/QH15**), số bước thiết kế (**Luật Xây dựng 135/2025/QH15**, **Nghị định 217/2026/NĐ-CP (thay thế NĐ 217/2026/NĐ-CP, hiệu lực 01/07/2026)**) thống nhất 100% giữa bìa, thuyết minh, bảng tính, bản vẽ và dự toán.
- [ ] Công trình cấp đặc biệt, cấp I, cấp II đã có tài liệu **Chỉ dẫn kỹ thuật** riêng ở bước sau thiết kế cơ sở.
- [ ] Cấp đường, `Vtk`, quy mô mặt cắt ngang, tải trọng trục đúng với chủ trương / nhiệm vụ thiết kế được duyệt.
- [ ] Danh mục pháp lý & QCVN/TCVN/TCCS dẫn chiếu còn hiệu lực (`NĐ 206/2026`, `TT 36–38/2026/TT-BXD`, `NĐ 193/2026`, `NĐ 220/2026`, `QĐ 646/QĐ-SXD Khánh Hòa`); **KHÔNG** viện dẫn văn bản đã hết hiệu lực (`NĐ 10/2021`, `TT 11–13/2021`, `NĐ 15/2021`, `QCVN 41:2019`, `TCXDVN 104:2007`, `22TCN 211-06`).

## 2. Yếu tố hình học, Nền mặt đường & Công trình trên tuyến
- [ ] Chiều dài tuyến (từ điểm đầu đến điểm cuối theo lý trình `Km...`) khớp giữa thuyết minh, bản vẽ CAD (bình đồ/trắc dọc) và BOQ.
- [ ] Đường cong nằm đã kiểm tra $R_{\min}$ (Bảng 11 `TCVN 4054:2005` hoặc `TCVN 13592:2022` / `QCVN 117:2024`), siêu cao $i_{sc}$, chiều dài chuyển tiếp $L_{ct}$ ($\Delta i_p \le \Delta i_{p,\max}$), quay siêu cao 2 giai đoạn không gãy tim (**Mục 5.4.4**), mở rộng bụng đường cong $E$ và tầm nhìn.
- [ ] Trắc dọc đã kiểm tra $i_{\max}$ (Bảng 15), chiết giảm dốc khi $R \le 50\text{ m}$, và **bắt buộc bố trí đường cong đứng lồi/lõm** (Bảng 19: $R_v \ge R_{\min}$, $K_v \ge L_{cd,\min}$) tại mọi đỉnh đổi dốc có $|\Delta i| > 1\%$ ($V_{tk} \ge 60\text{ km/h}$) hoặc $> 2\%$ ($V_{tk} < 60\text{ km/h}$).
- [ ] Nền đắp thấp `< 0,60 m` gặp sườn tự nhiên dốc lên đã bố trí rãnh biên thoát nước (**Mục 8.2 TCVN 4054:2005**); cao độ thiết kế đã đối chiếu tần suất thủy văn thiết kế.
- [ ] Kết cấu áo đường mềm (`TCCS 38:2022/TCĐBVN`: đủ 3 điều kiện `30°C / 60°C / 15°C`, Burmister nhân `1,065`) hoặc áo đường cứng (`QĐ 3230/QĐ-BGTVT`) và xử lý đất yếu (`22TCN 262-2000`) đồng nhất giữa thuyết minh, mặt cắt ngang điển hình và bảng khối lượng.
- [ ] Vị trí, khẩu độ, cao độ đáy cống và giải pháp gia cố thượng/hạ lưu đồng nhất giữa bảng thống kê cống, trắc dọc và thuyết minh thủy văn.

## 3. Tổ chức giao thông & ATGT
- [ ] Hệ thống biển báo, vạch sơn, hộ lan, đinh phản quang, cọc tiêu, cột Km/cọc H tuân thủ **QCVN 41:2024/BGTVT**.
- [ ] Nút giao cùng mức/khác mức có đầy đủ bán kính rẽ, vuốt nối và phân luồng hợp lý.

## 4. Khối lượng (BOQ), Dự toán & Số học (Python-First)
- [ ] Đã kiểm toán công thức bằng `scripts/audit_boq_excel.py` & `scripts/auto_audit_heal_alignment.py`: không lỗi `#REF!/#DIV/0!`, không hard-code đè công thức, không âm dự phòng, không tính trùng Đào khuôn `AB.25123`.
- [ ] Đã đối chiếu $(Z_{\text{HT}} - Z_{\text{đáy}}) \cdot B$ với $(S_{\text{đào}} - S_{\text{đắp}})$ từng mặt cắt và kiểm tra tận dụng đất đào cho đắp trước khi tính mua đất + đổ thải.
- [ ] Đơn vị tính đồng nhất với định mức dự toán (`100 m³` / `100 m²` chia `/100` đúng chuẩn); phân biệt $V_{\text{đắp}}$ hình học vs $V_{\text{đất mua}}$ theo hệ số đầm nén $K_{\text{đn}}$.
- [ ] Các mục còn thiếu số liệu đầu vào gắn cờ `[THIẾU SỐ LIỆU ĐẦU VÀO]` hoặc `[Giả định chờ duyệt]`, không tự ước lượng âm thầm.

## 5. Rà soát đặc thù Đường Giao thông Nông thôn (`TCVN 10380:2014` & `QĐ 4927/QĐ-BGTVT`)
- [ ] Đúng cấp kỹ thuật GTNT (Cấp A / B / C / D); khu dân cư nông thôn áp phân cấp GTNT, không dùng phân cấp đường đô thị.
- [ ] Đường 1 làn hẹp (Cấp B, C) có **chỗ tránh xe** (`≤ 500 m`/vị trí), đoạn dốc `> 5%` dài `≤ 300 m` và mở rộng bụng đường cong tại $R$ nhỏ (`10 – 60 m`).
- [ ] Tỷ lệ xe tải nặng (`> 6 – 10 tấn`): nếu `> 10%` cần cảnh báo xem xét nâng cấp sang `TCVN 4054:2005`.

## 6. Quy cách Trình bày Bản vẽ Kỹ thuật & Hậu kiểm TDT (`TCVN 5571`, `7285`, `7286`, `8-24`, `4608`)
- [ ] Khổ giấy chuẩn (A3 `420×297 mm` hoặc A1 `841×594 mm`), lề trái đóng gáy `20 mm`, 3 lề còn lại `10 mm`, khung bản vẽ nét liền đậm; khung tên góc dưới phải đủ 6 chức danh ký.
- [ ] Tỷ lệ chuẩn ngành đường (Bình đồ `1:500`/`1:1000`/`1:2000`; Trắc dọc đứng phóng `10×` ngang; Trắc ngang `1:100`/`1:200` hoặc `1:1000` tùy yêu cầu), lý trình tăng từ trái sang phải, có mũi tên chỉ Bắc.
- [ ] Chữ tiếng Việt có dấu chuẩn Unicode (`Arial`, `\U+XXXX` khi sinh AutoLISP), chiều cao in `≥ 2,0 mm`, không quá 4 cỡ chữ trên 1 tờ.
- [ ] Trên bản vẽ TDT Native: đã chạy `KTALL` (`7/7 KTBUOC [OK]`, `KTBTH` đạt) và kiểm tra `0` chồng lấn bằng `vla-GetBoundingBox` + ảnh `_.PNGOUT` cận cảnh (`TS_CONG_TN`, `Sơ họa tuyến`, `DAODAP`, chữ bảng hẹp `0,25 m`, khe cột TN & vị trí bảng `BTH`).
