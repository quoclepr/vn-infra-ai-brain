# PHÂN LOẠI QUY TRÌNH CHUẨN THEO TỪNG LOẠI DỰ ÁN (`QT-PL-01`)

> **Mục tiêu:** Khi bắt đầu bất kỳ dự án nào, AI và Kỹ sư xác định ngay **2 trục**: **(1) Nhóm Lĩnh vực (`GT / DD / EL-HT / TL / QH-KS`)** và **(2) Loại Nhiệm vụ (`BCĐX / TKBVTC / THẨM TRA / QUY HOẠCH`)** để nạp đúng tiêu chuẩn, đúng đơn vị bản vẽ, đúng mẫu dự toán và đúng bộ sản phẩm đầu ra — **tuyệt đối không trộn nhầm**.

---

## Phần 1. Phân Loại Theo 5 Nhóm Lĩnh Vực Chuyên Ngành

| Mã | Nhóm dự án | Đơn vị bản vẽ | Công cụ / Phần mềm chính | Bộ quy chuẩn – tiêu chuẩn lõi (`12/2026`) | Ranh giới cấm nhầm |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **`GT`** | **Giao thông & ATGT** *(Đường GTNT, đường đô thị, cầu, vạch sơn – biển báo)* | **`m`** | TDT VNRoad / NOVA, AutoCAD, `KTALL`, Python | `TCVN 4054:2005`, `10380:2014`, `13592:2022`, `TCCS 38:2022`, `QCVN 41:2024/BGTVT`, `Luật Đường bộ 35/2024` | Cấm dùng `QCVN 06`, `mm` hay hệ số DD. |
| **`DD`** | **Dân dụng & Công cộng** *(Nhà văn hóa, trụ sở, chợ, trường học, nhà làm việc)* | **`mm`** *(Tổng MB: `m`)* | AutoCAD (`DD_*`), `shapely`, Python, Bắc Nam | `QCVN 06:2022` SĐ `1:2023`, `NĐ 105/2025`, `NĐ 347/2026`, `TCVN 3890:2023`, `7568-14:2025`, `QCVN 10:2024`, `TCVN 5574:2018`, `5575:2024` | Cấm dùng tiêu chuẩn đường/TDT hay `TCVN 5738:2021`. |
| **`EL / HT`** | **Điện, Chiếu sáng & HTKT** *(Chiếu sáng công cộng, NLMT, cấp/thoát nước)* | **`m`** *(tủ/chi tiết: `mm`)* | AutoCAD, Dialux, Excel Bắc Nam | `TT 02/2025/TT-BCT`, `QĐ 278/QĐ-EVN`, `TCVN 13608:2023`, `13606:2023`, `7957:2023`; bảng `HTKT` PL VIII `TT 38/2026` | Không lấy dòng Dân dụng cho `HTKT`; kiểm riêng bảo hiểm (`knowledge/09`). |
| **`TL`** | **Thủy lợi** *(Kênh mương, cống, kè, nạo vét, trạm bơm)* | **`m`** | AutoCAD, HEC-RAS/thủy văn Python, Bắc Nam | `TCVN 4118`, `8421`, `9162`, `QCVN 04-05:2022/BNNPTNT` | Không trộn định mức giao thông/dân dụng. |
| **`QH / KS`** | **Quy hoạch & Khảo sát ĐH** *(QH chung, phân khu, 1/500, đo đạc GNSS)* | **`m`** | AutoCAD, GIS/QGIS, Python `MCA`, `VN-2000` | `QCVN 01:2021` *(chuyển tiếp `01:2026` từ `01/01/2027`)*, `TCVN 9401:2024`, `TCVN 9398:2026` | Bắt buộc kiểm tọa độ `VN-2000` & lọc điểm đo lạ. |

---

## Phần 2. Phân Loại Theo 4 Quy Trình Nhiệm Vụ (Workflow)

### Quy trình 1 — Lập Báo cáo Đề xuất Chủ trương đầu tư (`BCĐX`)
1. **Đầu vào bắt buộc:** Quyết định/Chủ trương địa phương, phạm vi sơ bộ, trần vốn dự kiến.
2. **Các bước thực hiện:**
   - Khảo sát nhanh hiện trạng / ảnh vệ tinh / bình đồ nền `VN-2000` (`m`).
   - Lập bảng khối lượng sơ bộ theo suất đầu tư hoặc đơn giá tham chiếu địa phương.
   - Cân đối TMĐT trong trần vốn (tách rõ phần dự phòng, không để âm dự phòng).
3. **Đầu ra chuẩn:** Bình đồ phạm vi (`.dwg/.pdf`) + Bảng TMĐT khái toán (`.xlsx`) + Báo cáo ĐXCTĐT (`.docx/.pdf`).

### Quy trình 2 — Lập Thiết kế & Dự toán (`BCKTKT / TKBVTC`) — Mô hình 2 AI Khép Vòng
1. **Đầu vào bắt buộc:** Nhiệm vụ thiết kế/QĐ phê duyệt, số liệu khảo sát (`KS`) đã lọc sạch, `GEMINI.md` dự án.
2. **Các bước thực hiện:**
   - **Cổng G1 (Hiện trạng):** Kiểm tra tọa độ `VN-2000`, lọc điểm đo lạ, lập `Inventory` hiện trạng.
   - **Cổng G2 (Phương án):** Đề xuất & kiểm hình học (`shapely`/TDT), trình Kỹ sư chốt phương án trước khi triển khai hàng loạt.
   - **Cổng G3–G4 (Triển khai & Đồng bộ 3 chiều):** Xuất bộ bản vẽ CAD chuẩn `TCVN` (`KT/KC/EL/HT/PCCC`) → Bóc khối lượng tự động bằng Python từ DXF/DWG → Nạp Bắc Nam (`TT 36–38/2026`, `QĐ 646` đúng Vùng II/III, CBG mới nhất) → Nội suy tỷ lệ & tính bảo hiểm (`knowledge/09`) → Xuất Thuyết minh + Tờ trình khớp **`0 đồng`**.
   - **QA Auditor (`AI 2`):** Soi đủ 5 lớp (`RED = 0, ORANGE = 0`).
3. **Đầu ra chuẩn:** Bộ CAD/PDF A3 + Excel Bắc Nam/TMĐT + Thuyết minh/Tờ trình + ZIP bàn giao.

### Quy trình 3 — Thẩm tra Hồ sơ Thiết kế & Dự toán (`THAM_TRA`)
1. **Nguyên tắc bất biến:** **Tuyệt đối không sửa đè file gốc**; toàn bộ file chỉnh sửa lưu hậu tố `... - THAM TRA.xls` (tô đỏ ô sửa).
2. **Các bước thực hiện:**
   - Khóa phiên bản hồ sơ nhận (kiểm SHA-256 / danh mục).
   - Kiểm đếm pháp lý (`Luật 135/2025`, `NĐ 206/217/220/2026`, `TT 36–38/2026`, `QĐ 646`).
   - Kiểm toán Python toàn bộ `BOQ / Dự toán / THKP / KSDH` (bẫy `100m`/`100m³`, trùng đào khuôn, vùng lương `NKS/NC/NL`, hệ số nội suy, bảo hiểm VAT `10%`, không âm dự phòng).
   - Đối chiếu Ground-Truth DWG/DXF ↔ Thuyết minh ↔ Dự toán.
   - Phân loại lỗi 3 mức: 🔴 Nghiêm trọng / 🟠 Trung bình / 🟡 Nhẹ; tính chênh lệch `Sau thẩm tra − Thiết kế`.
3. **Đầu ra chuẩn:** Báo cáo kết quả thẩm tra theo mẫu (`.docx/.pdf`) + Bộ `... - THAM TRA.xls` + Bộ PDF gộp có bookmark + ZIP 5 phần.

### Quy trình 4 — Đồ án Quy hoạch (`QH`)
1. **Đầu vào bắt buộc:** Bản đồ nền `VN-2000`, ranh quy hoạch, chỉ tiêu dân số/đất đai hiện trạng.
2. **Các bước thực hiện:** Tổng hợp hiện trạng GIS/CAD → Tính cân bằng sử dụng đất & hạ tầng kỹ thuật bằng Python → Lập ma trận đánh giá đa tiêu chí (`MCA`) so sánh phương án → Xuất thuyết minh & bản vẽ trình hội đồng.

---

## Phần 3. Quy Tắc Khởi Động & Tự Động Phân Việc Đa Tác Tử
1. **Đầu phiên (Auto-Routing):** Chạy `python "D:\CLAUDE\vn-infra-ai-brain\scripts\project_workflow_router.py" "<THU_MUC_DU_AN>"` để tự nhận diện loại dự án, tạo `WORKFLOW_CONFIG.json`, `GEMINI.md` và `RUN_PIPELINE.ps1`, đồng thời xác nhận ngay dòng đầu tiên:
   > **`[Phân loại dự án]: Nhóm <GT / DD / EL-HT / TL / QH-KS> | Quy trình: <BCDX / TKBVTC / THAM_TRA / QUY_HOACH> | Đơn vị CAD: <m / mm> | Vùng lương: <Vùng II / Vùng III Khánh Hòa>`**
2. **Sau khi Kỹ sư chốt phương án (Auto-Dispatch):** Ngay khi người dùng xác nhận chốt phương án, AI chủ trì **tự động gọi `run_workflow`** với `ScriptPath = "D:/CLAUDE/vn-infra-ai-brain/scripts/wf_post_plan_auto_dispatch.py"` để các tác tử tự phân việc song song (`CAD & BOQ` + `Dự toán Excel` + `Thuyết minh/Tờ trình`), kiểm toán chéo 5 lớp qua `AI 2 QA Auditor`, tự sửa (`Auto-Heal`) nếu còn lỗi 🔴/🟠 và đóng gói trình Kỹ sư duyệt.
