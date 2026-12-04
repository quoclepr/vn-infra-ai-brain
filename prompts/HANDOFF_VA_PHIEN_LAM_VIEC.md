# Bộ Lệnh Mở Phiên, Kiểm Tra Độc Lập 2 Phần & Bàn Giao Đa AI

> Dùng chung cho **Claude**, **ChatGPT / Codex**, **Google Gemini** và **Antigravity** khi luân chuyển giữa nhiều nền tảng AI trên cùng kho `https://github.com/quoclepr/vn-infra-ai-brain`.

---

## 1. Lời Nhắc Bắt Đầu Phiên (`START_SESSION`)

```text
Bộ não chung của tôi nằm tại https://github.com/quoclepr/vn-infra-ai-brain (nhánh main).
Hãy dùng nguồn GitHub đã được cấp quyền, Raw URL hoặc bản clone đã chạy `git pull --ff-only` để đọc:
- BRAIN.md
- prompts/AI1_THUC_THI.md (hoặc prompts/AI2_QA_AUDITOR.md nếu tôi giao việc kiểm tra độc lập)
- Các file liên quan trong knowledge/ và resources/.

Trước khi làm việc, báo ngắn gọn 3 ý để xác minh kết nối thật:
1. Chế độ truy cập thực tế (GitHub trực tiếp / bản clone cục bộ / tệp đính kèm).
2. Mã commit HEAD (40 ký tự nếu đọc được từ Git/GitHub) và phiên bản ghi ở dòng đầu BRAIN.md.
3. Không bịa nội dung hay tuyên bố đã đồng bộ nếu không truy cập được kho gốc.

Công việc hiện tại: [ghi yêu cầu ở đây]
```

---

## 2. Phiếu Kiểm Tra Độc Lập 2 Phần (`BLIND QA AUDIT` — Chống Sao Chép AI 1)

> **Nguyên tắc bắt buộc:** Tuyệt đối **KHÔNG** dán kết quả hoặc kết luận của AI 1 cho AI 2 trước khi AI 2 tự tính xong — tránh việc AI 2 đọc lướt rồi chép lại kết luận của AI 1.

### Phần A — Dán cho AI 2 (QA Auditor độc lập)
```text
Bạn đóng vai AI 2 (QA Auditor độc lập, tuân thủ BRAIN.md & prompts/AI2_QA_AUDITOR.md tại commit <HEAD_SHA>).
Nhiệm vụ: Tự kiểm tra độc lập dữ liệu đính kèm bên dưới theo đủ 5 lớp:
1. Ground-Truth bản vẽ / cao độ tim vs diện tích mặt cắt: bắt buộc đối chiếu (Z_HT - Z_đáy) * B với (S_đào - S_đắp) từng mặt cắt.
2. Số học & Bẫy Excel: BẮT BUỘC in đầy đủ mã Python bạn đã thực chạy và kết quả in ra (không in mã Python thực chạy = không tính là kiểm chứng).
3. Logic lời văn & Pháp lý khóa 01/07/2026 (Luật XD 135/2025, NĐ 206/2026, TT 36–38/2026, QĐ 646/QĐ-SXD Khánh Hòa).
4. Kỹ thuật hình học & Kết cấu (TCVN 4054/10380/13592, TCCS 38:2022, QCVN 41:2024).
5. Trình bày bản vẽ TCVN / TDT.

Xuất duy nhất: Bảng lỗi 3 mức 🔴/🟠/🟡 + bảng tổng hợp tự tính bằng Python + Kết luận duyệt.
```

### Phần B — Chỉ Kỹ sư giữ để đối chiếu sau khi AI 2 trả lời
- Đối chiếu từng tổng khối lượng & kinh phí giữa AI 1 và AI 2.
- Nếu chênh lệch khối lượng `> 0,001 m³` hoặc khác kết luận pháp lý/kỹ thuật → yêu cầu AI 1 và AI 2 cùng in lại mã Python & căn cứ gốc để chốt chân lý trước khi sửa.

---

## 3. Lời Nhắc Kết Thúc Phiên / Chuyển AI (`END_SESSION`)

```text
Hãy tóm tắt bàn giao công việc theo mẫu bên dưới:
- Kết quả đã hoàn thành & đường dẫn file đầu ra.
- Nguồn kiểm chứng thực tế (mã Python, KTALL, ảnh chụp _.PNGOUT, git diff).
- Quyết định kỹ thuật đã chốt vs điều còn giả định / chờ Kỹ sư duyệt.
- Bài học ẩn danh mới (nếu có) để ghi vào `knowledge/05_nhat_ky_duc_ket_kinh_nghiem.md`.

Quy tắc đồng bộ Git:
- Nếu có bài học chung đã ẩn danh (KHÔNG tên công trình thật, KHÔNG tên đơn vị/chủ đầu tư, KHÔNG đường dẫn máy riêng, KHÔNG file hồ sơ thật): pull bản mới trước khi sửa, chỉ `git add` đúng file đã đổi (dùng `git -c core.autocrlf=input add` khi chạy trên máy ảo), kiểm tra từ cấm, commit và `git push origin main` (KHÔNG force-push). Báo rõ đường dẫn, nhánh và mã commit.
- Nếu không có quyền ghi GitHub: trả nội dung Markdown đầy đủ và ghi rõ "chưa lưu vào kho gốc".
- Công việc cụ thể của dự án thật ghi vào nhật ký riêng trên máy cục bộ, KHÔNG đẩy lên repo public.
```

---

## 4. Mẫu Bản Bàn Giao Chuẩn (`HANDOFF_TEMPLATE`)

```markdown
# Bàn giao phiên — YYYY-MM-DD HH:MM (Asia/Ho_Chi_Minh)

- **AI thực hiện:** [Claude / ChatGPT / Gemini / Antigravity]
- **Dự án (mã ẩn danh):** [VD: DA-TEST-01]
- **Commit bộ não đã dùng:** `<HEAD_SHA>` (`BRAIN.md v2.5`)

## 1. Đã hoàn thành
- ...

## 2. File đã tạo / cập nhật
- `path/to/file`: mô tả ngắn thay đổi.

## 3. Kiểm chứng thực tế
- Python / `unittest` / `KTALL` / ảnh `_.PNGOUT`: [kết quả cụ thể].

## 4. Việc còn lại & Điểm cần Kỹ sư quyết
- ...

## 5. Bài học mới rút ra (đã ẩn danh)
- ...
```
