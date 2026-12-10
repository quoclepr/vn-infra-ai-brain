# Kiểm toán hệ số chi phí và bảo hiểm trong thiết kế, thẩm tra

**Mã:** QT-CP-BH-01. **Phiên bản:** 1.0. **Ngày ghi nhận tra cứu:** 10/12/2026.

Áp dụng khi lập thiết kế, dự toán, tổng mức đầu tư và kiểm toán thẩm tra. Đây là hướng dẫn kiểm soát nội bộ, không thay văn bản, hợp đồng, thẩm quyền hoặc chữ ký chuyên môn. Bài học đã ẩn danh; ví dụ tính dưới đây là số giả lập.

## 1. Cổng xác định đầu vào

Trước khi tính phải ghi nguồn vốn, loại/cấp công trình, bước thiết kế, mục tiêu đầu tư hay sửa chữa bảo trì, ngày hồ sơ, phạm vi công việc và hình thức quản lý dự án. Hồ sơ có cả sửa chữa và làm mới phải xác định nhánh bằng nhiệm vụ/quyết định; không chọn bảng chỉ từ tên công trình.

Mỗi khoản lập một dòng: khoản chi phí; văn bản/phiên bản; bảng/dòng/cột/điều khoản; cơ sở chi phí và đơn vị; hai mốc và tỷ lệ nếu có; hệ số điều chỉnh và điều kiện; thuế; kết quả Python; vị trí Excel; người kiểm; revision. Không dùng một biến G cho mọi khoản nếu cơ sở khác nhau. Việc có bao gồm nhà tạm, thiết bị, thuế hay không phải giải trình riêng theo khoản đang xét.

## 2. Chọn bảng và tính tỷ lệ

Tra định mức tại Phụ lục VIII TT 38/2026/TT-BXD [S01], phương pháp chi phí tại TT 36 và bản đính chính/hợp nhất [S02]. Số tra cứu cần tái xác minh ở ngày áp dụng.

| Nội dung | Vị trí trong S01 | Ghi nhận giới hạn |
|---|---|---|
| QLDA | Bảng 1.1, PDF 7 | HTKT, cột ≤10 tỷ: 2,901% |
| Lập BCKTKT | Bảng 2.4, PDF 14 | HTKT: 1 tỷ 5,8%; 3 tỷ 4,2% |
| Sửa chữa nhằm mục đích bảo trì nhóm C | Bảng 2.5, PDF 15 | HTKT: 1 tỷ 4,37%; 3 tỷ 3,17% |
| Thẩm tra thiết kế | Bảng 2.19, PDF 39 | HTKT, cột ≤10 tỷ: 0,197% |
| Thẩm tra dự toán | Bảng 2.20, PDF 41 | HTKT, cột ≤10 tỷ: 0,191% |
| Giám sát thi công | Bảng 2.24, PDF 47 | HTKT, cột ≤10 tỷ: 2,566% |

Mục 4.4, PDF 33 quy định k=1,2 cho thẩm tra BCKTKT. Đọc riêng điều kiện các hệ số khác tại PDF 5, 10, 40; không cộng/nhân mặc định vì thấy cùng một số trong bảng tính. Không coi tên Ban QLDA là bằng chứng chủ đầu tư tự thực hiện quản lý dự án.

Nội suy giữa hai mốc bao quanh: `N = N_lower + (N_upper - N_lower) * (G - G_lower) / (G_upper - G_lower)`. Cột có ký hiệu ≤ là một miền giá trị; nếu G nằm trong miền đó thì lấy tỷ lệ của cột. Không kéo công thức giữa mốc 10–20 tỷ xuống G nhỏ hơn 10 tỷ.

Kiểm toán Excel phải bắt: chọn sai dòng chuyên ngành; sai khoảng; dùng tỷ thay đồng; làm tròn G trước nội suy; tỷ lệ gõ tay khác bảng tra; ô không được công thức tổng hợp sử dụng; giá trị cache khác công thức. Giữ đủ độ chính xác khi tính, công bố quy tắc làm tròn và lượng hóa ảnh hưởng nếu làm tròn tỷ lệ trước khi nhân tiền.

TT 85/2026/TT-BXD đã ban hành, có hiệu lực 15/01/2027 [S03]; không coi ngày ban hành là ngày áp dụng sớm. Kiểm tra phạm vi sửa đổi/chuyển tiếp trước khi dùng sau mốc này.

## 3. Bảo hiểm: kiểm riêng, không gộp vào nội suy tư vấn

Đọc Điều 32, 33, 37 và Phụ lục III sau sửa đổi bởi NĐ 220/2026 [S04]. Tách nghĩa vụ mua, số tiền được bảo hiểm, tỷ lệ phí, thuế phí bảo hiểm và bên mua. Chưa đủ căn cứ bắt buộc không đồng nghĩa được tự loại chi phí; khoản tự nguyện cần phạm vi, báo giá và quyết định phù hợp.

Số tiền bảo hiểm tối thiểu là giá trị đầy đủ khi hoàn thành, gồm thuế, không thấp hơn giá trị hợp đồng xây dựng. Chưa thể lấy G trước thuế hoặc toàn TMĐT làm đại diện mà không đối chiếu phạm vi. Chọn nhánh biểu theo tỷ trọng lắp đặt thiết bị dưới 50% hay từ 50%.

| Ví dụ trong Mục I Phụ lục III, S04 PDF 17–18 | Tỷ lệ trước VAT |
|---|---|
| Nhà máy nước/xử lý nước sạch, thuộc cấp quy định | 3‰ = 0,30% |
| Trạm bơm nước thô/nước sạch/tăng áp, thuộc cấp quy định | 2‰ = 0,20% |
| Hạ tầng viễn thông thụ động cấp II trở lên | 2,5‰ = 0,25% |

Nhóm HTKT này không có dòng riêng cho chiếu sáng cấp IV; không suy ra tỷ lệ chung 0,2%, hoặc kết luận miễn mua chỉ từ việc không thấy dòng. Yêu cầu căn cứ phân loại/phạm vi và báo giá phù hợp; trường hợp thuộc Điều 37.1.d phải đọc đủ điều kiện thỏa thuận.

Đổi đơn vị đúng: `r = p_percent/100` hoặc `r = p_permille/1000`. Phân biệt số tiền được bảo hiểm với phí bảo hiểm. Bảo hiểm công trình đang thuộc dịch vụ chịu VAT 10%, không thuộc giảm 8% tại ngày tra cứu [S05]; phải kiểm lại chính sách cho ngày phát sinh. Hệ số 1,10 thể hiện VAT phí, không phải hệ số rủi ro.

## 4. Các nguồn đã tra khác và giới hạn

- QĐ 1538/QĐ-BXD đính chính TT 36, trong đó có công thức nhà tạm: lưu cùng bản dùng, đối chiếu Bảng 3.8/3.9 [S02]. Không áp một tỷ lệ nhà tạm cho mọi loại công trình.
- Không loại kiểm toán độc lập chỉ với lý do “dưới 5 tỷ”. Đọc nhánh dự án, nguồn vốn và quyết định/hợp đồng; Bộ Tài chính đã hướng dẫn về trách nhiệm chủ đầu tư đối với dự án nhóm B, C [S06]. Mức phí quyết toán, kiểm toán và phí thẩm định phải tra văn bản riêng, không lấy từ bảng tư vấn TT 38.
- VSQI xác nhận TCVN 13608:2023 còn hiệu lực và phạm vi chiếu sáng ngoài công trình công cộng, HTKT [S07]. Đây là xác minh danh mục/phạm vi; chưa phải đã đọc đầy đủ tiêu chuẩn hay chứng minh đạt độ rọi, độ chói, an toàn điện.
- Luật Xây dựng 135/2025/QH15 có ngày ban hành 10/12/2025, hiệu lực 01/7/2026 theo cổng chính thức [S08]. Vẫn kiểm điều khoản và chuyển tiếp cho từng hồ sơ.

## 5. Kiểm toán dữ liệu và đầu ra

1. Khóa phiên bản bằng danh mục nhận, revision và SHA-256; đối chiếu hash sau đọc. Nếu tệp đổi trong lúc làm việc, đọc lại phần bị tác động và gắn kết quả với bản mới.
2. Hồ sơ ký/xác nhận quyết định phiên bản; CAD cùng revision phục vụ kiểm hình học. Tách đã nhận/đã đọc/đã tính lại/đã kiểm trực quan; tự soát không gọi là kiểm tra độc lập.
3. Chạy Python từ đầu vào và tỷ lệ có căn cứ; kiểm Q×P, tổng hạng mục, các khoản phụ thuộc. Không coi đọc cache XLS là đã tính lại bằng Excel; giữ macro, add-in và liên kết trên nguồn.
4. Không nối m² với tấn chỉ vì số lượng tương tự; không giữ sai đơn vị nhằm bảo toàn một tổng giá trị rồi hẹn sửa khi quyết toán. Phải bóc lại và tính ảnh hưởng trước kết luận liên quan.
5. PDF phải hiện đủ dòng cấu thành tổng, kể cả bảo hiểm. Đối chiếu số lượng cáp theo từng hạng mục, tổng trước/sau thuế, tỷ lệ, bằng chữ và phụ lục; không để vừa “giữ nguyên” vừa “tăng” cho cùng khoản.
6. Bảo lưu dòng khối lượng 0, sheet ẩn và liên kết để kiểm phạm vi. Chỉ làm gọn bản sao có kiểm soát; không xóa sheet hay bẻ liên kết hàng loạt để đưa số lỗi về 0. Giá trị còn cache không chứng minh liên kết ngoài hoạt động.
7. Nếu TMĐT nhập cứng và dự phòng bằng TMĐT trừ phần còn lại, ghi rõ đây là cách giữ trần. Trần không tự chứng minh đủ cơ sở dự phòng; kiểm phương pháp, rủi ro, phạm vi và chấp thuận tương ứng.
8. Chênh lệch báo cáo = sau thẩm tra − thiết kế; không đảo dấu giữa bảng và lời văn. Đóng tồn tại cần bản sửa, bằng chứng tái kiểm tra và người xác nhận.

## 6. Ví dụ giả lập đã kiểm bằng Python

Chỉ để kiểm công thức: G=2.000.000.000 đồng, HTKT, giả định đủ điều kiện Bảng 2.4, chưa có điều chỉnh khác; VAT tư vấn giả định 8% để so sánh. Không phải dữ liệu hay quyết định của một công trình.

| Phép kiểm | Kết quả |
|---|---:|
| Nội suy Bảng 2.4 giữa 1–3 tỷ | 5,0% |
| Nội suy Bảng 2.5 nếu đủ nhánh bảo trì | 3,77% |
| G × 5% × 1,08 | 108.000.000 đồng |
| G × 0,197% × 1,2 × 1,08 | 5.106.240 đồng |
| G × 0,191% × 1,2 × 1,08 | 4.950.720 đồng |

## 7. Sổ nguồn và mức đã đọc tại 10/12/2026

| Mã | Nguồn chính thức | Phạm vi đã đối chiếu; phần cần kiểm tiếp |
|---|---|---|
| S01 | [TT 38 và Phụ lục VIII](https://vanban.chinhphu.vn/?classid=1&docid=218632&pageid=27160&typegroupid=6); [PDF VIII](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/38.2026.tt-bxd-pl8dmqldavatvxd_signed1.pdf) | Đọc công thức, bảng và đoạn nêu ở mục 2; xem ảnh Bảng 2.19/2.20. Kiểm thêm đúng hệ số/nhánh khi dùng, không xác nhận toàn bộ phụ lục |
| S02 | [VBHN 89](https://moc.gov.vn/vn/Pages/chitiettin.aspx?ChuyenmucID=1196&IDNews=97214); [QĐ 1538](https://moc.gov.vn/vn/Pages/chitiettin.aspx?ChuyenmucID=1176&IDNews=96587&tieude=dinh-chinh-thong-tu-so-362026tt-bxd-ngay-26062026-cua-bo-xay-dung-ve-huong-dan-mot-so-noi-dungphuong-phap-xac-dinh-va-quan-ly-chi-phi-dau-tu-xay-dung.aspx) | Đọc thông tin hợp nhất và nội dung đính chính công bố; đọc bản ký/đúng khoản chi phí trước áp dụng |
| S03 | [TT 85/2026](https://vanban.chinhphu.vn/?classid=1&docid=220564&pageid=27160) | Xác minh ngày và hiệu lực; chưa kiểm toàn bộ nội dung sửa đổi |
| S04 | [NĐ 220/2026, PDF ký](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/6/220-ndcp.signed.pdf); [VBHN 64/2026](https://vanban.chinhphu.vn/?docid=220213&orggroupid=4&pageid=27160) | Đọc ảnh PDF 1–9 và 17–20 của NĐ 220; kiểm Điều 32/33 trong kết quả toàn văn chính thức. VBHN xác minh số/ngày, chưa đọc toàn bộ. Không coi đã kiểm mọi dòng của hai nhánh biểu phí |
| S05 | [Bộ Tài chính về VAT và nhóm loại trừ giảm thuế](https://portal.mof.gov.vn/hoidapcstc/home/cthoidap/166486); [Cổng Chính phủ](https://chinhsachonline.chinhphu.vn/nhom-hang-hoa-dich-vu-duoc-giam-thue-gia-tri-gia-tang-81850.htm) | Đọc hướng dẫn thuế và nhóm bảo hiểm; đối chiếu luật/đối tượng cụ thể khi lập hóa đơn |
| S06 | [NĐ 193/2026](https://vanban.chinhphu.vn/?docid=218345&pageid=27160&typegroupid=4); [Hỏi đáp Bộ Tài chính](https://isa.mof.gov.vn/hoidapcstc/home/cthoidap/167389) | Xác minh văn bản và đọc trả lời về dự án B/C từ kết quả tra cứu chính thức; chưa xác nhận mọi ngưỡng, biểu phí hay trường hợp áp dụng |
| S07 | [VSQI: TCVN 13608:2023](https://tieuchuan.vsqi.gov.vn/tieuchuan/view?sohieu=TCVN+13608%3A2023) | Xác minh tình trạng, tên và phạm vi; chưa đọc đầy đủ tiêu chuẩn |
| S08 | [Luật 135/2025/QH15](https://vanban.chinhphu.vn/?classid=1&docid=216514&orggroupid=1&pageid=27160) | Xác minh số, ngày ban hành và hiệu lực; tra điều khoản cụ thể trước kết luận |

Mỗi lần dùng cập nhật ngày kiểm, sửa đổi/đính chính và chuyển tiếp. Kết quả tra hôm nay không phải xác nhận pháp luật cho mọi hồ sơ hoặc mọi thời điểm.
