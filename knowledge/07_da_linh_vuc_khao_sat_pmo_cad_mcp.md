# TÀI LIỆU KIẾN THỨC #7: MỞ RỘNG 6 LĨNH VỰC, KHẢO SÁT ĐỊA HÌNH, CAD MCP & ĐIỀU HÀNH PMO (`v3.0 · 12/2026`)

> **Mục đích:** Mở rộng bộ não dùng chung `vn-infra-ai-brain` từ hạ tầng giao thông sang đầy đủ **6 lĩnh vực thiết kế (`DD, GT, TL, HT, EL, QH`)**, **Khảo sát địa hình (`KS`)**, **cầu nối AutoCAD 2024 CAD MCP** và **tầng Điều hành dự án PMO theo Stage-Gate (`G0 → G4`)**.

> **Kiểm toán chi phí khi thiết kế/thẩm tra — cập nhật 10/12/2026:** đọc [QT-CP-BH-01](09_kiem_toan_he_so_chi_phi_bao_hiem.md). Tách tỷ lệ tra bảng/nội suy với phí bảo hiểm, quyết toán; bảo toàn nguồn và đối chiếu đầu ra. Các nội dung chi phí tương ứng trong tài liệu này áp dụng cùng hướng dẫn cập nhật đó.

## 1. Mô hình phân vai 4 AI (Hub-and-Spoke)
- **AI 0 — Gemini (PMO Orchestrator & QA Gate):** Đọc `prompts/AI0_GEMINI_PMO.md`, giữ nguồn chân lý dự án (`PROJECT_BRAIN.md`, `pmo_master_state.json`, `raid_log.csv`, `change_request_log.csv`), phân rã phiếu việc JSON, quản trị 5 cổng Stage-Gate (`G0 → G4`) và kiểm duyệt ảnh render PNG + số liệu.
- **AI 1a — Antigravity & Claude Desktop (AutoCAD 2024 CAD MCP + Python):** Kết nối trực tiếp AutoCAD 2024 bản đầy đủ (`COM` / `autocad-mcp` + TDT VNRoad), đọc tệp gốc ở chế độ chỉ đọc, ghi bản nháp `_AI_DRAFT.dxf/.dwg`, đo bóc hình học và chạy các script kiểm chứng trong `scripts/`.
- **AI 1b — ChatGPT (Thuyết minh, Định mức & Dự toán):** Biên soạn thuyết minh, quy định quản lý quy hoạch, kiểm tra định mức – đơn giá, tách rõ tổng chênh lệch lỗi `P1` với tổng toàn bảng và lập dự thảo Báo cáo thẩm tra.
- **AI 2 — QA Auditor độc lập (Blind QA 5 lớp):** Tuân thủ `prompts/AI2_QA_AUDITOR.md` và `prompts/HANDOFF_VA_PHIEN_LAM_VIEC.md` để phản biện độc lập trước khi trình kỹ sư chủ trì ký duyệt.

## 2. Chuẩn hóa 7 mã lĩnh vực & đơn vị bản vẽ (`resources/aec_layers_7_modules.csv`)
| Mã | Lĩnh vực | Đơn vị | Tiêu chuẩn / Quy chuẩn trọng tâm (cập nhật 12/2026) |
| :--- | :--- | :---: | :--- |
| `KS` | Khảo sát địa hình công trình & quy hoạch | `m` | `TCVN 9398:2026`, `TCVN 9401:2024` (GNSS), `TT 68/2015/TT-BTNMT`, `QCVN 81:2024/BTNMT`, `NĐ 288/2025/NĐ-CP` (UAV), VN-2000 `108°15'` / Hòn Dấu |
| `DD` | Công trình dân dụng | `mm` | Luật XD `135/2025`, `NĐ 217/2026` (BIM LOIN `QĐ 1986`, CĐT tự thẩm định sau TKCS), `NĐ 105/2025` & `NĐ 347/2026`, `QCVN 06:2022` (SĐ `1:2023`), `QCVN 10:2025/BCA`, `QCVN 04-3:2026/BXD`, `TCVN 7568-14:2025`, `TCVN 9362:2026`, `TCVN 10304:2025`, `TCVN 5687:2024` *(Chi tiết: `knowledge/08_quy_trinh_thiet_ke_cong_trinh_dan_dung.md`)* |
| `GT` | Công trình giao thông | `m` | `Luật Đường bộ 35/2024/QH15`, `TCVN 4054:2005`, `TCVN 10380:2014`, `TCVN 13592:2022`, `QCVN 41:2024/BGTVT` |
| `TL` | Công trình thủy lợi | `m` | `TT 37/2026/TT-BNNMT` (định mức chuyên ngành), TCVN thiết kế thủy lợi & báo cáo thủy văn – thủy lực |
| `HT` | Công trình hạ tầng kỹ thuật | `m` | `TCVN 13606:2023` (Cấp nước), `TCVN 7957:2023` (Thoát nước), `QCVN 01:2021/BXD` → `QCVN 01:2026/BXD` (từ `01/01/2027`) |
| `EL` | Công trình điện | `mm/m` | `Luật Điện lực 61/2024/QH15`, `TT 02/2025/TT-BCT`, `QĐ 278/QĐ-EVN` (25/02/2026) |
| `QH` | Lập quy hoạch đô thị & nông thôn | `m` | `Luật 47/2024/QH15` (sửa bởi `144/2025/QH15`), `NĐ 178/2025/NĐ-CP` (sửa bởi `34/2026/NĐ-CP`), `QCVN 01:2026/BXD` (`TT 46/2026/TT-BXD`, hiệu lực `01/01/2027`) |

TCVN 9398:2026 được công bố theo QĐ 3843/QĐ-BKHCN ngày 19/09/2026; danh mục VSQI xác nhận bản hiện hành và bản 2012 đã bị thay thế. TCVN 9401:2024 là bản hiện hành cho GNSS. Nguồn: [VSQI — TCVN 9398:2026](https://tieuchuan.vsqi.gov.vn/tieuchuan/view?sohieu=TCVN+9398%3A2026), [VSQI — TCVN 9401:2024](https://tieuchuan.vsqi.gov.vn/tieuchuan/view?sohieu=TCVN+9401%3A2024). Khóa phiên bản theo ngày lập hồ sơ; hệ tọa độ và cao độ phải được xác định trong nhiệm vụ khảo sát, không tự suy ra từ tên tiêu chuẩn.

> **Quy tắc phân nhánh chống nhầm lẫn cho đa AI:** Mọi phiếu việc/hồ sơ dự án bắt buộc gắn đúng 1 mã lĩnh vực chính (`KS, DD, GT, TL, HT, EL, QH`). Khi mã là **`DD`**, chỉ nạp nhánh tri thức tại `knowledge/08_quy_trinh_thiet_ke_cong_trinh_dan_dung.md` (đơn vị `mm`), **tuyệt đối không** áp dụng tiêu chuẩn đường (`TCVN 4054:2005`, `TCCS 38:2022`, `TDT VNRoad`) sang `DD` và ngược lại.

## 3. Bộ 3 động cơ kiểm định mới bổ sung trong `scripts/`
- `scripts/khao_sat_validator.py`: Quét điểm trùng tọa độ VN-2000, điểm đột biến cao độ Hòn Dấu và mật độ điểm đo (`điểm/ha`).
- `scripts/tham_tra_reconciler.py`: Đối soát 100% khối lượng bóc tách từ CAD MCP với Dự toán Excel CSV, phân loại lỗi `P1/P2` và tính giá trị tăng/giảm.
- `scripts/pmo_controller.py`: Kiểm tra điều kiện cứng chuyển cổng Stage-Gate (`G0 → G4`) từ `pmo_master_state.json`, `raid_log.csv`, `change_request_log.csv` và xuất báo cáo điều hành Markdown.
