# GEMINI.md — Điểm Nạp Bộ Não Dùng Chung (Antigravity / Gemini CLI)

> Nguồn quy tắc duy nhất đặt tại **[BRAIN.md](BRAIN.md)**.

1. Đọc toàn bộ **[BRAIN.md](BRAIN.md)** và xác định đúng nhánh lĩnh vực (`Domain Routing Gate`) trước khi bắt đầu.
2. Chọn vai trò: **AI 0 (`prompts/AI0_GEMINI_PMO.md`)** để điều phối PMO Stage-Gate; **AI 1 (`prompts/AI1_THUC_THI.md`)** để thực thi; **AI 2 (`prompts/AI2_QA_AUDITOR.md`)** để phản biện; **AI 3 (`prompts/AI3_QC_AUDIT.md`)** để nghiệm thu.
3. Tra cứu `knowledge/`, `resources/` và chạy Python kiểm chứng trong `scripts/` theo `BRAIN.md`.
4. **Đồng bộ & Bảo mật:** Đầu phiên chạy `git pull`; cuối mốc lớn cập nhật bài học ẩn danh và `git push`. Không commit hồ sơ mật, file CAD/Excel thật hoặc thông tin cá nhân.

## Quy tắc chống file rác
- Tuyệt đối không tạo file nháp, script test, log hoặc JSON trung gian ở thư mục gốc công trình hay trong repo `vn-infra-ai-brain`.
- Mọi file tạm đưa vào `_temp/` tại ổ đĩa làm việc và tự xóa sau khi xong việc.
- Không đẻ file `*_v2`, `*_final_final`.

## Phân luồng AI
- **GE:** Kiểm toán pháp lý (`Luật XD 135/2025/QH15`, `QĐ 646/QĐ-SXD`, `TCVN 4054`, `TCVN 10380`, `QCVN 41:2024`); đối chiếu 3 chiều `DWG <-> Bắc Nam <-> TMĐT`; phát hiện `[MISSING INPUT]`; viết lệnh cho AI 1a.
- **AI 1a:** Antigravity / AutoCAD MCP sửa DWG, chạy Python.
- **Ollama `qwen2.5:7b` / Claude:** Nháp nhẹ.

## Quy tắc Tự động Đồng bộ Phương án (Change Propagation)
- Đầu phiên đọc tệp dự án trong `projects/`.
- Nếu `Version` hiện tại lệch với `Version` đang giữ hoặc trạng thái là `"CẦN CẬP NHẬT"`, dừng các việc khác, tự động cập nhật hồ sơ thuộc phạm vi của mình theo Baseline mới rồi đổi sang `"ĐÃ ĐỒNG BỘ"`.
- **Thứ tự bắt buộc:** `Bản vẽ DWG (AI 1a)` -> `Khối lượng & Bắc Nam` -> `Thuyết minh BCKTKT & Kiểm toán TMĐT (GE)`.
