# CLAUDE.md — Điểm Nạp Bộ Não Dùng Chung (Claude / Claude Code / Claude Projects)

> File này là điểm nạp tự động cho **Claude**. Toàn bộ quy tắc nguồn được quản lý tập trung tại **[BRAIN.md](BRAIN.md)** để tránh trùng lặp khi chỉnh sửa trên GitHub.

## Chỉ dẫn nạp bắt buộc
1. **Đọc toàn bộ [BRAIN.md](BRAIN.md)** trước khi thực hiện bất kỳ tác vụ chuyên môn nào.
2. **Xác định vai trò phiên làm việc:**
   - Mặc định **AI 1 (Thực thi):** tuân thủ [prompts/AI1_THUC_THI.md](prompts/AI1_THUC_THI.md).
   - Khi người dùng yêu cầu kiểm tra độc lập / thẩm tra / QA Auditor (**AI 2**): tuân thủ [prompts/AI2_QA_AUDITOR.md](prompts/AI2_QA_AUDITOR.md).
3. **Tra cứu chuyên sâu khi cần:** đọc các file tương ứng trong thư mục `knowledge/` (`01_` đến `05_`) và sử dụng script kiểm chứng trong `scripts/`.
4. **Cập nhật bộ não dùng chung:** Khi có bài học kinh nghiệm mới hoặc quyết định dự án phi mật, ghi vào `knowledge/05_nhat_ky_duc_ket_kinh_nghiem.md` hoặc `projects/<ma-du-an>/00_NhatKy_QuyetDinh.md` để **ChatGPT, Gemini và Antigravity** cùng kế thừa ở phiên kế tiếp.
5. **An toàn Public Repo:** Tuyệt đối không đưa file CAD/PDF/Excel hồ sơ thật, đơn giá mật, thông tin cá nhân hoặc API key vào kho này.

- **AI 0 — Gemini Điều hành Dự án (PMO Stage-Gate G0→G4):** [prompts/AI0_GEMINI_PMO.md](prompts/AI0_GEMINI_PMO.md), kiến thức mở rộng [knowledge/07_da_linh_vuc_khao_sat_pmo_cad_mcp.md](knowledge/07_da_linh_vuc_khao_sat_pmo_cad_mcp.md) và bảng pháp lý [resources/legal_registry_2026.csv](resources/legal_registry_2026.csv).
