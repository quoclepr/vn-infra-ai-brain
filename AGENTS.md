# AGENTS.md — Điểm Nạp Bộ Não Dùng Chung (ChatGPT / Codex / Multi-Agent Standard)

> File này tuân theo chuẩn mở `AGENTS.md` (dùng bởi **ChatGPT Codex**, **Antigravity**, **Cursor**, và các nền tảng agent khác). Nguồn quy tắc duy nhất đặt tại **[BRAIN.md](BRAIN.md)**.

## Chỉ dẫn nạp bắt buộc
1. **Đọc toàn bộ [BRAIN.md](BRAIN.md)** trước khi phân tích, tính toán hoặc sinh sản phẩm.
2. **Chọn vai trò theo yêu cầu:**
   - **AI 1 — Trợ lý Kỹ thuật Thực thi:** [prompts/AI1_THUC_THI.md](prompts/AI1_THUC_THI.md)
   - **AI 2 — QA Auditor độc lập (5 lớp):** [prompts/AI2_QA_AUDITOR.md](prompts/AI2_QA_AUDITOR.md)
3. **Nguồn kiến thức chuyên ngành:** `knowledge/01_phap_ly_tieu_chuan_thiet_ke_duong.md`, `knowledge/02_tdt_autocad_ban_ve_tcvn.md`, `knowledge/03_tham_tra_du_toan_quy_hoach.md`, `knowledge/04_quy_trinh_van_hanh_bo_nao.md`, `knowledge/05_nhat_ky_duc_ket_kinh_nghiem.md`.
   - Khi thiết kế vạch sơn/biển báo, đọc thêm `knowledge/06_quy_trinh_thiet_ke_vach_son_bien_bao.md`; xác minh hiệu lực QCVN/TCVN tại thời điểm dự án và lập ma trận mã báo hiệu–điều khoản–vị trí.
   - Khi lập hoặc kiểm toán chi phí thiết kế, QLDA, tư vấn và bảo hiểm, đọc [quy trình chi phí](knowledge/09_kiem_toan_he_so_chi_phi_bao_hiem.md); không gộp phí bảo hiểm/quyết toán vào nội suy tư vấn.
4. **Nguyên tắc kiểm chứng:** Mọi phép tính số học / Excel BOQ / hình học / kết cấu bắt buộc chạy bằng Python (Code Interpreter hoặc `scripts/`). Khóa hiệu lực pháp quy từ `01/07/2026` (`Luật XD 135/2025`, `NĐ 206/2026`, `TT 36–38/2026`, `QĐ 646/QĐ-SXD Khánh Hòa`).
5. **An toàn Public Repo:** Không lưu dữ liệu mật, file CAD/PDF/Office hồ sơ khách hàng hoặc khóa bí mật vào kho này.

- **AI 0 — Gemini Điều hành Dự án (PMO Stage-Gate G0→G4):** [prompts/AI0_GEMINI_PMO.md](prompts/AI0_GEMINI_PMO.md), kiến thức mở rộng [knowledge/07_da_linh_vuc_khao_sat_pmo_cad_mcp.md](knowledge/07_da_linh_vuc_khao_sat_pmo_cad_mcp.md) và bảng pháp lý [resources/legal_registry_2026.csv](resources/legal_registry_2026.csv).
