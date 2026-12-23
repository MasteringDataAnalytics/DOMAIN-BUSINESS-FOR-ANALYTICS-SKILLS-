# Định nghĩa, dữ liệu, riêng tư và cách trình bày

Mở file này khi cần chốt định nghĩa, xin hoặc kiểm tra dữ liệu, thiết kế mô hình dữ liệu và dashboard, chọn mốc so sánh, chọn biểu đồ, hoặc xử lý dữ liệu cá nhân.

Mục lục: 1 Định nghĩa phải chốt trước · 2 Chỉ số dễ nhầm · 3 Mốc sàng lọc · 4 Hệ thống nguồn · 5 Mô hình dữ liệu gợi ý · 6 Kiểm tra dữ liệu · 7 Riêng tư · 8 So sánh · 9 Biểu đồ · 10 Thống kê tối thiểu · 11 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" đến từ ba khái niệm này. Ghi lựa chọn lên đầu báo cáo.

| Khái niệm | Câu hỏi phải trả lời | Mặc định gợi ý nếu người dùng chưa chốt |
|---|---|---|
| Headcount | Có tính thử việc, thai sản, tạm hoãn hợp đồng, lao động bên ngoài không? Phạm vi công ty mẹ hay hợp nhất? Chốt ngày nào? | Người có hợp đồng lao động còn hiệu lực ở ngày cuối tháng, gồm thử việc và thai sản, không gồm lao động bên ngoài |
| Nghỉ việc | Theo ngày nộp đơn hay ngày hiệu lực? Loại nào là tự nghỉ? Ai đánh dấu "đáng tiếc"? | Ngày hiệu lực; tách tự nghỉ, công ty cho nghỉ, nghỉ hưu và khác |
| Lương | Lương cơ bản, lương đóng bảo hiểm hay tổng thu nhập? Theo tháng hay năm? | So dải lương và công bằng lương dùng lương cơ bản; chi phí dùng tổng chi phí nhân sự |

Mặc định chỉ để làm tiếp được khi chưa có câu trả lời. Luôn nêu rõ đang dùng mặc định nào.

## 2. Chỉ số dễ nhầm

| Cặp dễ nhầm | Khác nhau ở đâu | PT |
|---|---|---|
| Tỷ lệ giữ người và 100% trừ tỷ lệ nghỉ | Mẫu số khác nhau, không cộng thành 100% | 18 |
| Tỷ lệ lũy kế 12 tháng và tỷ lệ quy năm | Quy năm từ vài tháng đầu năm bị méo vì mùa nghỉ sau Tết | 18 |
| Tỷ lệ còn làm theo lứa và tỷ lệ nghỉ của người mới theo kỳ | Ví dụ minh họa cho ba số 71,9%, 33,3%, 84,1% trên cùng dữ liệu; nói với quản lý thì dùng số theo lứa | 10 |
| Thời gian lấp vị trí, thời gian xử lý hồ sơ, thời gian tới ngày vào làm | Ba cặp mốc ngày khác nhau; nguồn bên ngoài thường tính từ lúc ứng viên nộp hồ sơ | 07 |
| Tỷ lệ lấp nội bộ và tỷ lệ ứng viên nội bộ được chọn | Một bên chia cho vị trí đã lấp, một bên chia cho ứng viên nội bộ | 03 |
| Chênh lệch thu nhập thô và chênh lệch có kiểm soát | Hai thước đo khác nhau, không trừ trực tiếp cho nhau | 24 |
| Lỗi lương và chi trả ngoài kỳ | Chi trả ngoài kỳ có thể hợp lệ, như thanh toán cho người nghỉ việc | 27, 45 |
| Tỷ lệ dùng phúc lợi và giá trị của phúc lợi | Dùng nhiều chưa chắc được coi trọng, dùng ít chưa chắc vô ích | 27, 46 |
| Headcount và FTE | Năng suất và chi phí dùng FTE; phải nhất quán giữa hai kỳ | 01, 26 |
| Chi phí nhân sự và tổng chi phí lực lượng lao động | Khoản lao động bên ngoài thường nằm ở mua ngoài | 11, 26 |
| Vắng mặt và nghỉ phép | Phép năm không tính vào tỷ lệ vắng | 28 |
| Tần suất tai nạn trên 1.000.000 giờ và trên 200.000 giờ | Chênh nhau 5 lần, quy về cùng hệ số trước khi so | 41 |
| Hiệu suất cao và tiềm năng cao | Hiệu suất là kết quả đã có, tiềm năng là phán đoán về tương lai | 15 |

## 3. Mốc sàng lọc

Các mốc dưới đây dùng để chọn chỗ cần xem trước. Không có mốc nào là chuẩn ngành cho Việt Nam.

| Mốc | Giá trị | Nguồn gốc |
|---|---|---|
| Tầm quản lý | 5 đến 15 cấp dưới trực tiếp là dải trung tính | Workday |
| Tỷ số công bằng giữa hai nhóm | Dưới 0,8 hoặc trên 1,25 thì điều tra | Mốc sàng lọc, kèm kiểm định |
| Tỷ lệ nữ | 40 đến 60% là dải trung tính | Workday |
| Điểm khớp kỹ năng | Trên 0,45 là mức mạnh | Workday, thang riêng của hệ thống này |
| Nhóm nhỏ | Từ 5 người trở xuống không báo cáo | Workday tự lọc khỏi phát hiện tự động |
| Tỷ lệ tham gia khảo sát | Dưới 60% cần thận trọng | Kinh nghiệm |
| Thăng chức theo nhóm | Dưới 30 sự kiện thì gộp 24 tháng | Kinh nghiệm |
| Mô hình lý do nghỉ | Trên 200 sự kiện mới chạy hồi quy | Kinh nghiệm |
| Compa-ratio | 0,9 đến 1,1 là vùng giữa dải; dưới 0,8 cần rà | Kinh nghiệm |
| Mẫu chấm AI | Ít nhất 200 trường hợp | Kinh nghiệm |

Workday là hệ quy chiếu về định nghĩa, không phải khuyến nghị mua. ISO 30414:2025 là khung báo cáo vốn nhân lực, dùng làm danh mục kiểm tra khi viết từ điển chỉ số.

## 4. Hệ thống nguồn

| Hệ thống | Dữ liệu điển hình | Ví dụ phần mềm tại Việt Nam |
|---|---|---|
| HRIS, hồ sơ nhân sự | Mã nhân viên, khối, chức danh, cấp bậc, quản lý trực tiếp, hợp đồng, sự kiện tuyển, nghỉ, thăng chức | 1Office, Base HRM, SAP SuccessFactors, Workday, bảng tính |
| ATS, tuyển dụng | Yêu cầu tuyển, hồ sơ, vòng tuyển, lời mời, nguồn | Base E-Hiring, TopCV, VietnamWorks, LinkedIn Recruiter |
| Bảng lương | Lương cơ bản, phụ cấp, thưởng, làm thêm, khấu trừ | MISA AMIS Tiền lương, phần mềm nội bộ, Excel |
| Chấm công, xếp ca | Giờ công, ca, vắng mặt, làm thêm | |
| LMS, học tập | Khóa học, lượt học, giờ học, chứng chỉ | |
| Đánh giá, nhân tài | Mục tiêu, xếp loại, tiềm năng, người kế nhiệm | |
| Khảo sát, phỏng vấn | Điểm gắn kết, bình luận, phỏng vấn nghỉ việc | Google Forms, Microsoft Forms, công cụ ẩn danh |
| Yêu cầu nhân sự | Loại yêu cầu, thời gian xử lý, mức hài lòng | |
| Kế toán, ERP | Chi phí nhân sự theo khoản mục, doanh thu, kế hoạch | |
| Bảo hiểm xã hội | Danh sách tham gia, mức đóng | Cổng dịch vụ công, VssID, phần mềm kê khai |
| Mua hàng | Hợp đồng nhà cung cấp lao động, hóa đơn | |

Tên phần mềm chỉ là ví dụ phổ biến, không phải khuyến nghị.

## 5. Mô hình dữ liệu gợi ý

Phần này do người dựng skill suy ra từ yêu cầu dữ liệu của các phân tích, không có sẵn trong ebook. Điều chỉnh theo hệ thống thật.

| Bảng | Độ chi tiết | Dùng cho |
|---|---|---|
| Fact_ChotNhanSu | Một dòng cho mỗi nhân viên mỗi cuối tháng: khối, địa điểm, cấp bậc, quản lý, loại hợp đồng, FTE | 01, 02, 18 và mẫu số của mọi tỷ lệ |
| Fact_SuKienNhanSu | Một dòng mỗi sự kiện: tuyển, nghỉ, thăng chức, điều chuyển; ngày hiệu lực, lý do, từ đâu, đến đâu | 01, 03, 04, 18, 19 |
| Fact_TuyenDung | Một dòng mỗi cặp ứng viên và yêu cầu tuyển, có ngày vào từng vòng | 06, 07, 08, 09 |
| Fact_Luong | Nhân viên, tháng, khoản mục | 24, 25, 26, 27 |
| Fact_ChamCong | Nhân viên, ngày: giờ kế hoạch, giờ làm, làm thêm, loại vắng | 28, 29, 41 |
| Fact_NhuCauCa | Ca, ngày, bộ phận: khối lượng dự báo, khối lượng thực tế, số người đã xếp | 44 |
| Dim_ThamSoLuong | Tham số có ngày bắt đầu, ngày kết thúc: trần bảo hiểm, bậc thuế, giảm trừ, lương tối thiểu | 45 |
| Fact_DanhGia, Fact_KhaoSat, Fact_HocTap, Fact_YeuCau, Fact_TaiNan | Theo sự kiện hoặc kỳ | 13, 14, 30, 34, 41, 43 |
| Dim_NhanVien (lưu lịch sử thay đổi), Dim_ToChuc, Dim_Ngay, Dim_ChucDanh, Dim_LyDoNghi | | Cắt lát |

Ba điểm hay làm sai:

- Headcount là số tại một thời điểm. Trong Power BI, lấy giá trị cuối kỳ hoặc bình quân các tháng, không cộng dồn qua tháng.
- Gắn sự kiện nghỉ việc với khối và quản lý tại ngày nghỉ, không phải khối hiện tại trong hồ sơ. Vì vậy cần lưu lịch sử thay đổi.
- Lưu bản chốt hằng tháng thay vì ghi đè. Không có bản chốt thì sửa hồi tố sẽ làm báo cáo cũ và mới lệch nhau.

Phân quyền: lương cá nhân, xếp loại, sức khỏe, khiếu nại tách bảng hoặc tách quyền riêng. Quản lý chỉ xem đội của mình.

## 6. Kiểm tra dữ liệu trước khi kết luận

1. Đầu kỳ + tuyển - nghỉ + chuyển đến - chuyển đi có bằng cuối kỳ ở từng khối không (lệnh `cau_noi`).
2. Mã nhân viên trùng, người tuyển lại có mã mới, người nghỉ rồi vẫn còn trong bảng lương.
3. Headcount cùng ngày giữa hồ sơ, bảng lương, bảo hiểm. Lệch thì liệt kê từng mã, tách độ trễ thủ tục khỏi sai thật.
4. Người không có quản lý, báo cáo vòng, mã quản lý không tồn tại (lệnh `tam_quan_ly`).
5. Ngày hiệu lực nghỉ trước ngày vào, ngày hết hạn hợp đồng để trống hoặc trước ngày ký.
6. Lý do nghỉ, nguồn tuyển mã "khác" chiếm bao nhiêu. Trên một phần ba thì chưa nên vẽ Pareto.
7. Các phần cộng lại có đúng bằng tổng không.

## 7. Riêng tư và ranh giới

Hồ sơ nhân sự là dữ liệu cá nhân, một phần là dữ liệu nhạy cảm (Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP). Một câu trả lời đúng số nhưng lộ người vẫn gây hại.

- Làm việc với mã nhân viên, không với tên, số căn cước, số điện thoại. File người dùng gửi có các trường đó thì không chép lại trong kết quả, và nhắc họ thay bằng mã.
- Không báo cáo nhóm từ 5 người trở xuống. Kiểm tra cả trường hợp suy ngược: công ty 100 người, một khối bị ẩn, lấy tổng trừ đi là ra.
- Rủi ro nghỉ việc chỉ dùng ở mức nhóm để ưu tiên chương trình. Không dùng để quyết định cho nghỉ, thưởng, thăng chức của một người. Được yêu cầu lập danh sách tên người "sắp nghỉ" thì chuyển sang mức nhóm và giải thích: mô hình sai nhiều ở mức cá nhân, và quản lý ngừng đầu tư vào người bị gắn cờ sẽ làm dự báo tự thành đúng.
- Thai sản, ốm đau, khiếu nại, tham gia công đoàn không dùng để đánh giá hiệu suất hay chọn người cắt giảm.
- Không suy đoán sức khỏe tâm thần của cá nhân từ dữ liệu làm việc.
- AI trong tuyển dụng, thăng chức, cho nghỉ: con người quyết định cuối, theo dõi kết quả theo giới tính và độ tuổi, đối chiếu danh mục rủi ro cao của Luật 134/2025/QH15.

## 8. Ba loại so sánh

| So với | Trả lời | Bẫy |
|---|---|---|
| Chính mình theo thời gian | Đang tốt lên hay xấu đi? | So tháng sau Tết với tháng thường |
| Kế hoạch, mục tiêu | Có đạt điều đã cam kết? | Kế hoạch tuyển không tính người mới nghỉ trong năm |
| Nhóm tương đồng, thị trường | Ở mức nào so với khối khác, thị trường? | So số cả năm của mình với khảo sát đo theo kỳ khác |

## 9. Chọn biểu đồ

| Câu hỏi của người xem | Biểu đồ | PT mẫu |
|---|---|---|
| Nhóm nào cao, thấp so với một ngưỡng? | Thanh ngang có đường tham chiếu | 02, 07, 09, 24, 33, 41 |
| Con số thay đổi từ đâu sang đâu, do những gì? | Thác nước | 01, 26, 36 |
| Rơi rụng ở bước nào? | Phễu | 06 |
| Hai đại lượng liên hệ ra sao? | Phân tán | 08, 12 |
| So vài hạng mục, vài mốc thời gian | Cột | 21, 23, 25, 29, 38, 42 |
| So hai thước đo trên cùng các nhóm | Cột nhóm | 14, 20, 31 |
| Cơ cấu của một tổng thể | Thanh chồng | 03, 17, 28, 34 |
| Xu hướng theo thời gian | Đường | 10, 18, 39 |
| Khoảng cách giữa hai giá trị của cùng một đối tượng | Hai điểm nối | 11, 13, 32 |
| Nhiều nhóm, nhiều chỉ tiêu cùng lúc | Bản đồ nhiệt, lưới | 05, 15, 35 |
| Nguyên nhân nào chiếm phần lớn? | Pareto | 19, 27, 43 |
| Hạng mục nào trên, dưới mức chung? | Thanh lệch hai phía | 30 |
| Hai, ba thước đo nhỏ cạnh nhau | Nhiều ô nhỏ | 04, 16, 22, 37, 40 |

Tiêu đề biểu đồ là kết luận, ví dụ "Tuyển 460 người để tăng thêm 100 người", không phải "Biến động nhân sự". Mỗi biểu đồ trả lời một câu hỏi.

## 10. Thống kê tối thiểu

- Khối nhỏ dao động mạnh: với 115 người, mỗi người nghỉ làm tỷ lệ đổi gần 0,9 điểm. Kèm khoảng tin cậy (`so_ty_le`, `an_toan`).
- Chia nhỏ nhiều chiều sẽ luôn tìm ra một nhóm trông bất thường do ngẫu nhiên. Nhóm tìm được theo cách này là giả thuyết, kiểm lại ở kỳ sau.
- So người tham gia chương trình với toàn công ty là so sai nhóm, vì họ được chọn. Dùng nhóm đối chứng tương đương, hoặc chạy thử trên một nửa số đội.
- Lứa chưa đủ 12 tháng và yêu cầu tuyển còn mở phải được tính là "chưa xảy ra", không bị bỏ đi (`song_sot`).
- Hồi quy logistic, mô hình sống sót, phân rã chênh lệch lương cho biết mức liên hệ, chưa phải nhân quả.

## 11. Thuật ngữ

| Thuật ngữ | Nghĩa |
|---|---|
| ATS (Applicant Tracking System) | Hệ thống theo dõi ứng viên |
| Compa-ratio | Lương thực tế chia điểm giữa dải lương |
| eNPS (employee Net Promoter Score) | Chỉ số sẵn lòng giới thiệu nơi làm việc |
| FTE (Full-Time Equivalent) | Lao động quy đổi toàn thời gian |
| Headcount | Số nhân viên đang làm việc tại ngày chốt |
| Headhunt | Dịch vụ săn đầu người |
| HRIS (Human Resource Information System) | Hệ thống thông tin nhân sự |
| Job requisition | Yêu cầu tuyển một vị trí đã được duyệt |
| LMS (Learning Management System) | Hệ thống quản lý học tập |
| NEO (Net Employment Outlook) | Chỉ số triển vọng tuyển dụng ròng |
| Regrettable attrition | Nghỉ đáng tiếc: người nghỉ mà công ty muốn giữ |
| Span of control | Tầm quản lý: số cấp dưới trực tiếp của một quản lý |
| 9-box grid | Lưới xếp nhân viên theo hiệu suất và tiềm năng |
