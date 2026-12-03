# Quy trình thiết kế vạch sơn và biển báo đường bộ

**Phạm vi:** thiết kế/bổ sung/khôi phục báo hiệu trên đường đang khai thác; lập bản vẽ và cơ sở đo bóc. Hồ sơ cụ thể vẫn phải theo nhiệm vụ thiết kế, số liệu khảo sát, cấp đường, thẩm quyền và tiêu chuẩn được duyệt.

**Ngày kiểm tra nguồn:** 03/12/2026. Trước mỗi dự án, kiểm tra lại hiệu lực văn bản và tiêu chuẩn trên nguồn chính thức.

## 1. Cơ sở kỹ thuật và thứ tự ưu tiên

1. Đọc nhiệm vụ, phạm vi, quyết định/chấp thuận liên quan, hồ sơ khảo sát và hiện trạng. Ghi rõ chủ đầu tư, đơn vị quản lý đường, đoạn tuyến, hướng/lý trình, điểm đầu-cuối, loại đường, tốc độ khai thác/thiết kế có căn cứ và công việc bao gồm.
2. Tra văn bản đang có hiệu lực tại ngày lập hồ sơ. Quy chuẩn kỹ thuật quốc gia và hồ sơ được phê duyệt là cơ sở bắt buộc; tiêu chuẩn TCVN được áp dụng theo hồ sơ, hợp đồng và quy định có liên quan. Ghi phiên bản, ngày tra và điều khoản/bảng/phụ lục áp dụng trong ma trận thiết kế.
3. Dùng QCVN 41:2024/BGTVT để chọn loại, ý nghĩa, màu, hình dạng, kích thước, vị trí và cách phối hợp của báo hiệu đường bộ. Tra đúng quy định chung và phụ lục của từng mã vạch/biển; không quyết định theo tên layer, ký hiệu trong hồ sơ cũ hoặc ảnh ở vị trí khác.
4. Chọn tiêu chuẩn vật liệu theo hệ sơn thực sự đề xuất. Cơ sở đã tra tại VSQI ngày 03/12/2026 gồm: TCVN 8786:2011 (sơn hệ nước), TCVN 8787:2011 (sơn hệ dung môi), TCVN 8788:2011 (thi công/nghiệm thu sơn hệ dung môi và hệ nước), TCVN 8791:2011 (vật liệu phản quang nhiệt dẻo) và TCVN 7887:2018 (màng phản quang biển). Tình trạng hiện hành phải được tra lại khi lập dự án; không đưa tất cả tiêu chuẩn vào mọi hồ sơ một cách máy móc.
5. Khi điều chỉnh hình học đường, làn, nút giao hoặc khoảng nhìn, tra thêm tiêu chuẩn thiết kế hình học phù hợp loại đường và nhiệm vụ. Kết cấu cột/cần vươn/móng biển phải có cơ sở tính kết cấu riêng khi thuộc phạm vi; QCVN 41 không thay thế tính toán kết cấu.

## 2. Bộ công cụ

| Công cụ | Dùng cho | Cách kiểm soát |
|---|---|---|
| Cổng văn bản Chính phủ/Công báo | Lấy Thông tư và bản QCVN ban hành kèm theo | Lưu đường dẫn, số văn bản, ngày hiệu lực, ngày truy cập; tìm văn bản sửa đổi/thay thế |
| Cơ sở tra cứu VSQI | Tra tên, phạm vi và trạng thái TCVN | Ghi kết quả tra, tránh dùng nhầm bản đã bị thay thế |
| AutoCAD/Civil 3D | Đọc DWG gốc, biên tập Model/Layout, kiểm tra xref, in thử | Kiểm đường dẫn, đơn vị, UCS/WCS, layer, block, tỷ lệ; tạo bản phiên bản mới trước khi sửa |
| AutoCAD MCP/LISP | Truy vấn hoặc thao tác trực tiếp trong phiên CAD được chọn | Xác nhận backend, đường dẫn và bản vẽ đang active trước lệnh; chụp/zoom vùng làm việc; lưu và mở lại kiểm tra |
| QGIS | Ghép lớp GIS, kiểm CRS, georeference ảnh chưa có tọa độ, số hóa sơ bộ | Khai báo CRS của từng lớp; dùng GCP phân bố hợp lý, ghi sai số và nguồn; giữ lớp gốc bất biến |
| Ảnh hiện trường, GNSS/toàn đạc, hồ sơ quản lý đường | Xác nhận vị trí và tình trạng | Ghi ngày, tọa độ/hướng chụp, lý trình và nguồn; ưu tiên khảo sát kiểm soát cho kích thước, ảnh bản đồ chỉ dùng đối chiếu |
| Python: ezdxf, Shapely, openpyxl | Kiểm tra DXF, thống kê hình học, đo bóc lặp lại, rà công thức bảng | Chạy trên bản sao; lưu script, đầu vào, đầu ra và log; mở kết quả DXF trong CAD để kiểm tra trước khi phát hành |
| Excel | Bảng thống kê, dự toán và đối chiếu | Dùng công thức/liên kết, đơn vị rõ; giữ mẫu đã duyệt; kiểm tra tổng ngang/dọc và liên kết ngoài |
| PDF/ảnh chụp theo vùng | Rà soát và trao đổi | Chụp từ bản vẽ đã lưu, ghi số tờ/tỷ lệ/lý trình; PDF chỉ là đầu ra, DWG/DXF đã kiểm soát là nguồn hình học |

Không cần cài tất cả công cụ cho mọi công việc. AutoCAD là nguồn hình học của bản vẽ; GIS hỗ trợ vị trí/nguồn; bảng tính dùng để tổng hợp; phép đo cuối phải quay lại đối chiếu CAD.

## 3. Quy trình thực hiện

### Bước 0 — Khởi tạo và bảo toàn

- Tạo manifest gồm tên/mã dự án, phạm vi, đầu-cuối, nguồn DWG, phiên bản, đơn vị, CRS/datum, mốc lý trình, người duyệt, bộ tiêu chuẩn, tình trạng hồ sơ và ngày cập nhật.
- Phân loại dữ liệu: khảo sát/chính thức, hiện trạng quan sát, ảnh bản đồ, suy diễn, giả định chờ duyệt. Đánh mức tin cậy theo từng vị trí.
- Giữ nguyên hồ sơ nguồn. Tạo thư mục làm việc và bản dự phòng có hậu tố phiên bản; ghi nhận xref, ảnh raster, font, kiểu in và dữ liệu ngoài bản vẽ.
- Nếu có bản vẽ đang mở, xác nhận tên, đường dẫn đầy đủ, tab/layout và trạng thái chưa lưu trước khi sửa.

### Bước 1 — Đọc và chuẩn hóa bình đồ

- Kiểm tra đơn vị, UCS/WCS, CRS/datum, lưới tọa độ, tỷ lệ, layer, block, Xref, raster, viewport và khung tên. So sánh ít nhất hai điểm khống chế hoặc chi tiết nền biết tọa độ để phát hiện dịch hệ.
- Xác định tim/mép đường, chiều lý trình, nút giao, nhánh, đảo, dải phân cách, cầu, điểm mở rộng/thu hẹp và phạm vi quản lý.
- Dùng một trục lý trình nhất quán. Lập bảng ánh xạ lý trình–tọa độ–hướng tuyến cho các nút và điểm thiết kế.
- Dùng QGIS Georeferencer khi ảnh cần nắn; ghi CRS nguồn/đích, GCP, phép biến đổi và sai số. Không dùng ảnh nền web làm số đo kích thước nếu chưa kiểm soát tọa độ.
- Chốt bình đồ và ranh đầu-cuối trước khi bố trí báo hiệu; đánh dấu đoạn chưa đủ căn cứ để khảo sát bổ sung.

### Bước 2 — Khảo sát và kiểm kê hiện trạng

- Chia tuyến theo lý trình, hướng xe chạy, nút giao và đoạn đồng nhất. Ghi vạch cũ, biển cũ, bó vỉa/lề, vật cản, tầm nhìn, lối ra vào, đèn tín hiệu và tình trạng mặt đường.
- Với mỗi vị trí, lưu mã ảnh/biên bản, ngày, hướng tiếp cận, lý trình hoặc tọa độ, loại dữ liệu và độ tin cậy. Ảnh cần nhìn được cả biển/vạch và quan hệ với nhánh/làn.
- Phân biệt: hiện trạng xác nhận; dấu vết cũ; đề xuất mới; hạng mục giữ lại; hạng mục xóa/bóc; điểm cần kiểm tra thực địa. Không chuyển mọi vạch có trên nền thành khối lượng sơn mới.
- Nếu ảnh hoặc nền bản đồ lệch với CAD, kiểm CRS, datum, múi chiếu, kinh tuyến trục, đơn vị và điểm khống chế trước khi dịch hình học.

### Bước 3 — Lập ma trận yêu cầu báo hiệu

Tạo một dòng cho từng loại/vị trí, tối thiểu gồm:

`ID | Lý trình/tọa độ | Hướng | Hiện trạng | Đề xuất | Mã QCVN | Điều khoản/hình/bảng | Màu/kích thước/nhịp | Lý do | Nguồn xác nhận | Tin cậy | Người duyệt | Trạng thái`

- Với vạch: xác định ý nghĩa và đối tượng áp dụng trước; sau đó tra màu, bề rộng, nét liền/đứt, chiều dài nét/khe, phạm vi, chuyển tiếp và phối hợp với vạch khác/biển/đèn.
- Với biển: xác định nguy cơ/điều khiển cần truyền đạt, hướng tiếp cận, nhóm và mã biển, biển phụ, kích thước theo điều kiện áp dụng, hướng mặt biển, vị trí, độ cao/khoảng lùi và khả năng quan sát. Ghi cơ sở áp dụng từ QCVN và điều kiện đường.
- Không tự thêm biển chỉ vì giao cắt có trên bản đồ. Xét quyền ưu tiên, hướng nhánh, tổ chức giao thông hiện hữu, che khuất và biển/đèn đã có.
- Mọi đề xuất cần có lý do kỹ thuật hoặc nguồn căn cứ; tách rõ hạng mục đã chốt và hạng mục chờ khảo sát/duyệt.

### Bước 4 — Thiết kế trên bình đồ

- Bố trí theo từng vùng đã chia; zoom và kiểm tra hướng xe chạy. Ghi mã vạch/biển, lý trình, hướng, kích thước và chú giải theo cùng quy ước toàn tuyến.
- Giữ khoảng trống, nét đứt theo chu kỳ và vùng kết thúc đúng quy định/ý đồ tổ chức giao thông. Chỉ nối khe khi xác định là lỗi hình học; giữ khe ở nút giao, vạch qua đường, đảo, nhánh nhập/tách, chuyển loại vạch và đầu-cuối có chủ đích.
- Kiểm tra vị trí vạch dừng so với vạch người đi bộ, tín hiệu và hướng xe; kiểm tra vạch qua đường với tầm nhìn, dốc, cong và điểm sang đường theo QCVN.
- Kiểm tra biển từ hướng người lái: không quay lưng, không che khuất, không đặt sau đối tượng cần cảnh báo, không xung đột cây xanh/đèn/nhà/biển hiện hữu. Bổ sung chi tiết nút giao khi bình đồ chung không đủ thể hiện.
- Gắn mỗi phần tử với mã thống kê ổn định (ID), tuyến/hướng, lý trình và trạng thái để theo dõi thay đổi.

### Bước 5 — Cấu tạo và chỉ dẫn thi công

- Chọn vật liệu, hệ sơn, chiều dày, bi thủy tinh/phản quang, màng biển, tấm nền, trụ, liên kết và móng theo tiêu chuẩn phù hợp, hồ sơ vật liệu và yêu cầu khai thác. Không ấn định vật liệu/chiều dày chỉ từ mẫu công trình khác.
- Ghi điều kiện bề mặt, xử lý vạch cũ, định vị, nhiệt độ/độ ẩm hoặc điều kiện thi công nếu tiêu chuẩn/vật liệu yêu cầu; yêu cầu kiểm tra mẫu, chứng chỉ, lô vật liệu, chiều dày, độ phản quang/độ bám dính và nghiệm thu theo tiêu chuẩn được chỉ định.
- Bố trí thi công trên đường đang khai thác và phân luồng tạm khi nằm trong nhiệm vụ; tra yêu cầu hiện hành riêng. Không xem bản vẽ báo hiệu thường trực là phương án tổ chức giao thông trong thi công.
- Tính kết cấu đỡ biển, cột/cần vươn và móng nếu phạm vi thiết kế yêu cầu; ghi tải trọng, điều kiện nền và tiêu chuẩn kết cấu áp dụng. Đánh dấu chờ thiết kế kết cấu nếu đầu vào còn thiếu.

### Bước 6 — Hoàn thiện bản vẽ và bảng biểu

- Bản vẽ tối thiểu: bình đồ tổng, chi tiết nút/đoạn đặc biệt, bảng thống kê vạch, bảng thống kê biển/trụ/móng, chi tiết điển hình, quy định vật liệu/thi công và danh mục cơ sở thiết kế.
- Bảng vạch phải phân biệt chiều dài bố trí và chiều dài thực sơn; với vạch rời dùng tổng chiều dài nét thực. Diện tích dải sơn tính theo hình thực, không tính khoảng trống hoặc hình bao. Mũi tên/ký hiệu tính theo biên thực và quy tắc thống kê đã nêu.
- Bảng biển tách số mặt biển theo mã/kích thước, số bộ biển, số trụ, giá đỡ và móng. Nhiều mặt biển chung một trụ phải thể hiện rõ để tránh tính thiếu/thừa.
- Kiểm tra mã, số hiệu, hướng, chú giải, đơn vị, lý trình, tỷ lệ, khung, tên tờ và liên kết giữa bình đồ với bảng.

### Bước 7 — Đo bóc và dự toán sau khi chốt hình học

- Chỉ đo bóc sau QA và chốt bản vẽ. Lấy hình học gốc từ Model/đối tượng thiết kế; loại bản sao PaperSpace, khung, overlay, viewport, block hiển thị trùng và lớp không tính khối lượng.
- Dùng đo bóc CAD/Data Extraction hoặc script Python có quy tắc đã ghi. Lưu kết quả trung gian theo ID, loại báo hiệu, tuyến/hướng, lý trình, kích thước, số lượng, đơn vị và nguồn hình học.
- Tách khối lượng: sơn liền; tổng nét sơn của vạch đứt; dải/vùng/ký hiệu; bóc xóa vạch cũ nếu có; mặt biển; trụ/giá; móng; vận chuyển/lắp đặt và tổ chức giao thông tạm nếu thuộc phạm vi.
- Đối chiếu bảng tổng hợp với tổng chi tiết và kiểm tra ngược một số vị trí bằng zoom CAD. Không lấy bảng khối lượng có sẵn làm đúng nếu khác hình học.
- Lập dự toán theo bộ đơn giá, định mức, giá vật liệu/nhân công/máy và thời điểm/địa bàn được phép áp dụng. Ghi nguồn, ngày, giả định và đơn vị; tách số liệu đã xác minh khỏi chờ báo giá/duyệt.

### Bước 8 — QA độc lập và bàn giao

**QA hình học/CAD:** đúng bản, đúng CRS/đơn vị; không mất xref; vạch/biển đúng hướng; không chồng lấn gây hiểu nhầm; giữ nhịp/khoảng ngắt đúng; khép các lỗi đứt đã xác nhận; không nối qua khe có chủ đích; điểm đầu-cuối khớp phạm vi.

**QA quy chuẩn:** mỗi mã vạch/biển có căn cứ điều khoản/hình/bảng; màu, kích thước, ứng dụng, vị trí và phối hợp phù hợp; kích thước không sao chép từ mã khác.

**QA thống kê/chi phí:** đếm theo đối tượng nguồn; tránh tính trùng layer/overlay; kiểm tra đơn vị, công thức, tổng; bảng chi tiết khớp bảng tổng hợp và dự toán.

**QA trình bày:** xem Model và từng Layout; kiểm tra tờ đầu, nút giao, đoạn cong, vị trí qua đường, đoạn cuối và các tờ bảng/chi tiết; xuất PDF kiểm tra khi được yêu cầu. Lưu bản cuối, mở lại và ghi phiên bản.

Bàn giao gồm DWG gốc đã lưu, bản PDF nếu yêu cầu, bảng thống kê/BOQ, dự toán và thuyết minh khi hoàn thành; manifest, nhật ký sửa, ma trận căn cứ, báo cáo QA và danh sách vấn đề chờ. Kết luận rõ phần nào hoàn tất, phần nào là giả định và phần nào cần người có thẩm quyền duyệt.

## 4. Quy tắc đo bóc và kiểm lỗi thường gặp

- Vạch đứt: tổng chiều dài nét sơn khác chiều dài hành lang bố trí. Ưu tiên đo tổng nét hình học thực; công thức theo chu kỳ chỉ dùng khi điểm bắt đầu/kết thúc và pha đã xác nhận.
- Vạch qua đường: tránh đếm đồng thời polyline mặt sơn và lớp chi tiết/overlay mô tả cùng hình.
- Biển: phân biệt số mặt, bộ biển lắp chung, trụ, tay đỡ và móng; bảng thống kê phải có ID truy về vị trí bình đồ.
- Thay đổi hình học phải cập nhật đồng bộ chú giải, chi tiết, bảng thống kê, khối lượng và thuyết minh. Nếu chỉ sửa chữ, ghi rõ hình học và khối lượng không đổi.
- Ảnh web, PDF scan và preview hỗ trợ rà soát; chúng không thay thế dữ liệu CAD khảo sát cho tọa độ/kích thước.
- Khi thiếu căn cứ, giữ trạng thái “chờ xác minh”; không bù bằng số lượng hoặc đơn giá từ dự án khác.

## 5. Nguồn và tài liệu công cụ

### Văn bản và tiêu chuẩn

- [Thông tư 51/2024/TT-BGTVT — Cổng văn bản Chính phủ](https://vanban.chinhphu.vn/?docid=211908&pageid=27160), ban hành QCVN 41:2024/BGTVT; trang văn bản ghi hiệu lực 01/01/2025. Xem tài liệu đính kèm để tra nội dung quy chuẩn.
- [Công báo điện tử — Thông tư 51/2024/TT-BGTVT](https://congbao.chinhphu.vn/van-ban/thong-tu-so-51-2024-tt-bgtvt-43387/53155.htm).
- [VSQI — TCVN 8786:2011](https://tieuchuan.vsqi.gov.vn/tieuchuan/view?sohieu=TCVN+8786%3A2011), [TCVN 8787:2011](https://tieuchuan.vsqi.gov.vn/tieuchuan/view?sohieu=TCVN+8787%3A2011), [TCVN 8788:2011](https://tieuchuan.vsqi.gov.vn/tieuchuan/view?sohieu=TCVN+8788%3A2011), [TCVN 8791:2011](https://tieuchuan.vsqi.gov.vn/tieuchuan/view?sohieu=TCVN+8791%3A2011), [TCVN 7887:2018](https://tieuchuan.vsqi.gov.vn/tieuchuan/view?sohieu=TCVN+7887%3A2018). Các trang được tra ghi “còn hiệu lực” tại ngày kiểm tra ở đầu tài liệu.

### Tài liệu phần mềm

- [QGIS User Manual — Georeferencer](https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/georeferencer.html) và [Working with Projections/CRS](https://docs.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html).
- [Autodesk — Data Extraction Wizard](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-Core/files/GUID-D1433C93-0E7F-46D0-8D05-78DF3626B146.htm) để trích thuộc tính đối tượng/block ra bảng.
- [ezdxf — tài liệu chính thức](https://ezdxf.readthedocs.io/en/stable/): đọc/kiểm tra DXF và xuất kiểm tra; không coi DXF do thư viện sửa là thay thế DWG nguồn cho đến khi mở/QA lại trong CAD.

**Giới hạn:** tra cứu trạng thái tiêu chuẩn không thay cho bản tiêu chuẩn đầy đủ. Kỹ sư thiết kế phải đọc bản chính thức được cấp phép và xác nhận yêu cầu của dự án trước khi phát hành.
