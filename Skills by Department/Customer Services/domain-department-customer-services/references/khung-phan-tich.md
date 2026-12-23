Hệ thống dữ liệu, quy trình phân tích, chọn biểu đồ, thang trưởng thành, lộ trình áp dụng, nhịp theo dõi.

## Mục lục (số dòng)
- Chương 3. Khung phân tích chăm sóc khách hàng: từ câu hỏi kinh doanh đến chỉ số: dòng 9-82
- Chương 4. Lộ trình áp dụng cho Data Analyst và Business User: dòng 83-145

# Khung phân tích

## Chương 3. Khung phân tích chăm sóc khách hàng: từ câu hỏi kinh doanh đến chỉ số

47 phân tích không đứng riêng lẻ. Mỗi phân tích bắt đầu từ một câu hỏi kinh doanh, lấy dữ liệu từ một hệ thống cụ thể, đi qua một chỉ số đã thống nhất định nghĩa, và chỉ có ý nghĩa khi được đặt cạnh một mốc so sánh phù hợp.

Mỗi Phần 2 đến 11 mở đầu bằng một **cây chỉ số riêng cho nhóm đó**. Các nhóm còn liên kết chéo: một cam kết hoàn tiền vượt năng lực (nhóm A) làm quy trình đổi trả quá tải (nhóm C), kéo tỷ lệ giải quyết ngay lần đầu xuống (nhóm G) và đẩy khách rời bỏ (nhóm F).

### 3.1 Dữ liệu chăm sóc khách hàng nằm ở những hệ thống nào?

| Hệ thống | Dữ liệu điển hình | Đối tượng tương ứng trong Salesforce Service Cloud |
|---|---|---|
| Quản lý khách hàng và yêu cầu (CRM, Customer Relationship Management) | Yêu cầu hỗ trợ, trạng thái, kênh, lý do, lịch sử khách | Case, CaseHistory |
| Cam kết dịch vụ (SLA, Service Level Agreement) | Mốc phản hồi, mốc giải quyết, vi phạm | Entitlement, CaseMilestone |
| Tổng đài thoại | Thời điểm vào hàng chờ, trả lời, kết thúc, bỏ cuộc, ghi âm | VoiceCall |
| Nhắn tin, mạng xã hội | Phiên trò chuyện, thời điểm, kênh | MessagingSession |
| Định tuyến đa kênh | Mục việc được giao, thời gian nhận, thời gian xử lý | AgentWork[35] |
| Cơ sở tri thức | Bài viết, trạng thái, liên kết với yêu cầu | Knowledge, CaseArticle |
| Khảo sát | Điểm hài lòng, điểm nỗ lực, ý kiến tự do | Survey, SurveyResponse |
| AI agent, chatbot | Phiên, chủ đề, kết quả phiên | Agent Analytics[33] |
| Xếp ca (WFM, Workforce Management) | Lịch ca, giờ công, mức tuân thủ | Hệ thống ngoài |
| Đơn hàng, giao vận, kế toán | Đơn, vận đơn, hoàn tiền, chi phí | Order, hệ thống ngoài |

*Bảng 3.1. Các hệ thống chứa dữ liệu chăm sóc khách hàng. Tên đối tượng Salesforce mang tính định hướng; cần đối chiếu tài liệu Object Reference theo phiên bản doanh nghiệp đang dùng.*

Ở doanh nghiệp không dùng Salesforce, logic vẫn giữ nguyên: cần một bảng yêu cầu, một bảng tương tác theo kênh, một bảng mốc cam kết, một bảng khảo sát và khóa nối là mã khách hàng, mã đơn hàng.

### 3.2 Quy trình phân tích: bản rút gọn và thực tế

Để 47 phân tích dễ theo dõi, tài liệu trình bày mỗi phân tích theo một trình tự rút gọn gồm năm việc:

1. **Đặt câu hỏi kinh doanh.** Ví dụ: "Vì sao lượt liên hệ về đổi trả tăng 20% dù số đơn đổi trả không đổi?" thay vì "Làm báo cáo tổng đài tháng".
2. **Thống nhất chỉ số và định nghĩa.** Đếm theo lượt hay theo vấn đề, liên hệ lại tính trong mấy ngày, tin trả lời tự động có được tính là phản hồi đầu tiên không; đây là nguồn gốc của phần lớn tranh luận "số của ai đúng".
3. **Chuẩn bị dữ liệu** từ tổng đài, chat, hệ thống quản lý yêu cầu, khảo sát, đơn hàng, rồi nối chúng bằng mã khách hàng và mã đơn hàng.
4. **Tách nhân tố** theo cây chỉ số, so với kỳ trước, cam kết và nhóm tham chiếu.
5. **Diễn giải thành hành động**, có người phụ trách và thời hạn, kể cả khi người phụ trách nằm ngoài bộ phận chăm sóc khách hàng.

### 3.3 Ba loại so sánh giúp một con số có ý nghĩa

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Tỷ lệ giải quyết ngay lần đầu tháng này so với cùng tháng năm trước | So tháng khuyến mãi lớn với tháng thường |
| Với cam kết hoặc mục tiêu | Có đạt điều đã hứa? | Thời gian hoàn tiền thực tế so với cam kết 5 ngày | Tính từ lúc kế toán nhận hồ sơ thay vì từ lúc khách yêu cầu |
| Với nhóm tương đồng | Ở mức nào so với đối thủ, nhóm khác? | Mức dịch vụ giữa các ca, các nhóm | So số đo nội bộ của mình với số đo bằng khảo sát của đơn vị khác |

*Bảng 3.2. Ba loại so sánh và bẫy thường gặp.*

### 3.4 Chọn đúng biểu đồ cho đúng câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong tài liệu | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, thêm đường bình quân khi cần mốc so sánh | PT 01, 02, 04, 09, 15, 16, 26, 35, 39 |
| Nguyên nhân nào lớn nhất? | Pareto (cột xếp hạng kèm đường lũy kế) | PT 28 |
| Thay đổi theo thời gian, theo khung giờ thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 19, 21, 30, 31, 40, 42 |
| Phần nào mất đi qua từng bước, tổng gồm những phần nào? | Phễu, thác nước, thanh xếp chồng | PT 07, 08, 10, 13, 18, 23, 25, 36, 44, 46 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 05, 06, 14, 24, 29 |
| Hai điểm trên cùng một thước đo cách nhau bao xa? | Quả tạ | PT 12, 32, 47 |
| So các nhóm trên một hoặc hai chỉ số? | Cột, cột nhóm, khung nhỏ | PT 03, 17, 20, 22, 33, 34, 37, 45 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 11, 27, 38, 43 |
| Chênh lệch là thật hay ngẫu nhiên? | Khoảng tin cậy | PT 41 |

*Bảng 3.3. Chọn loại biểu đồ theo câu hỏi.*

### 3.5 Thang trưởng thành bốn bậc cho nhóm A đến F

Với 27 phân tích thuộc nhóm A đến F, ngoài chỉ số định lượng, người phân tích có thể chấm hiện trạng trên thang bốn bậc của Umbrex [U] để so sánh giữa các hạng mục và theo dõi qua các năm. MDA quy đổi bốn bậc thành điểm 1 đến 4 để tính trung bình.

| Bậc | Tên | Dấu hiệu chung |
|---|---|---|
| 1 | Sơ khai | Làm theo vụ việc, không có quy trình, dữ liệu rời rạc |
| 2 | Đang phát triển | Có quy trình và số đo cơ bản nhưng áp dụng không đều |
| 3 | Thành thục | Làm có hệ thống, nhất quán, có bằng chứng kết quả |
| 4 | Tối ưu | Cải tiến liên tục, có dự báo, được xem là chuẩn tham chiếu |

*Bảng 3.4. Thang trưởng thành bốn bậc. Mỗi điểm chấm cần kèm bằng chứng; lãnh đạo và tuyến đầu nên được báo cáo riêng vì thường chấm khác nhau.*

## Chương 4. Lộ trình áp dụng cho Data Analyst và Business User

Không ai cần nắm cả 47 phân tích cùng lúc. Cách hiệu quả nhất là hiểu khách liên hệ vì điều gì và vấn đề nào chưa xong, bắt đầu từ một nhóm nhỏ chỉ số có tác động lớn, thống nhất định nghĩa với các phòng ban, rồi mới mở rộng sang chiến lược, con người và AI.

### 4.1 Đơn vị của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết đơn vị mình đang ở cấp độ nào về dữ liệu, vì mỗi cấp cần một nhóm phân tích khác nhau.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Số liệu tổng đài và chat nằm riêng; đếm theo lượt, chưa đếm theo vấn đề; lý do liên hệ là văn bản tự do | PT 28, 29, 35: khách hỏi gì, vấn đề nào không xong, tốn bao nhiêu |
| 2. Chuẩn hóa | Mọi kênh nối theo mã khách và mã đơn; định nghĩa chỉ số thống nhất; báo cáo hằng tuần | Thêm PT 30, 31 nếu cam kết thời gian đang trượt; PT 22, 33 nếu khiếu nại tăng; PT 02, 12, 15 |
| 3. Nối tới kinh doanh | Phát hiện có người phụ trách; chỉ số dịch vụ nối với rời bỏ và lợi nhuận | Thêm PT 08, 09, 26, 39 đến 47 và các phân tích còn lại của nhóm A đến F |
| 4. AI có kiểm soát | AI agent chạy trên tri thức đã làm sạch, có đo kết quả đã xác minh | PT 36, 37, 38 |

*Bảng 4.1. Bốn cấp độ trưởng thành phân tích dữ liệu chăm sóc khách hàng. Nguồn: nhận định của tác giả.*

### 4.2 Kế hoạch 90 ngày để hiểu mảng chăm sóc khách hàng

1. **Ngày 1-30: đi theo một vấn đề của khách.** Ngồi nghe cuộc gọi cùng nhân viên, đọc đoạn chat, theo một yêu cầu hoàn tiền từ lúc khách gọi tới lúc tiền về. Vẽ lại cây chỉ số nhóm G cho chính đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai chịu trách nhiệm.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 28, 29, 30, 31, 32, 35), viết định nghĩa, công thức, đơn vị đếm, cửa sổ thời gian, rồi xác nhận với tổng đài, vận hành và tài chính. Đặc biệt thống nhất thế nào là một "vấn đề" và thế nào là "liên hệ lại".
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ lượt liên hệ về đổi trả tăng. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu tổng đài, đơn hàng và kế toán theo mã đơn, trình bày kết quả kèm hành động và phòng ban phụ trách.

**Hai vai trò, một ngôn ngữ**

Data Analyst tính đúng con số, Business User ra quyết định từ con số. Ở mảng chăm sóc khách hàng, Business User là trưởng bộ phận, trưởng nhóm tổng đài, người làm chất lượng, hoạch định nhân lực, và cả trưởng vận hành, kế toán, sản phẩm, vì nguyên nhân của phần lớn lượt liên hệ nằm ở đó.

### 4.3 Đọc theo chuỗi nguyên nhân

Các ví dụ minh họa trong tài liệu nối với nhau thành một chuỗi: cam kết hoàn tiền 5 ngày không khớp năng lực (PT 02, 12), quy trình đổi trả 7 bước mất 8,2 ngày (PT 11), luồng đổi trả trên ứng dụng chỉ hoàn thành 41% (PT 18), nhân viên phải xin duyệt khoản nhỏ và chờ 19 giờ (PT 22), tỷ lệ giải quyết ngay lần đầu của đổi trả chỉ 44% (PT 29), tạo ra 240.000 lượt liên hệ (PT 28), và khách có vấn đề chưa xong rời bỏ nhiều hơn (PT 26). Tăng người trực hotline chỉ xử lý mắt xích cuối của chuỗi này.

Sáu cặp chỉ số nên luôn đọc cùng nhau:

- Thời gian xử lý với tỷ lệ giải quyết ngay lần đầu: nhanh hơn nhưng khách gọi lại thì không phải cải thiện.
- Chi phí mỗi lượt với chi phí mỗi vấn đề: lượt lặp lại làm chi phí mỗi lượt đẹp giả tạo.
- Tỷ lệ tự phục vụ danh nghĩa với tỷ lệ thực; tỷ lệ AI chấm đã giải quyết với tỷ lệ đã xác minh.
- Mức hài lòng với tỷ lệ trả lời khảo sát; số khiếu nại với mức dễ tiếp cận của kênh khiếu nại.

### 4.4 Nhịp theo dõi: ai xem gì, khi nào

Không phải chỉ số nào cũng cần xem mỗi ngày. Bảng dưới đây xếp các chỉ số theo tốc độ thay đổi và theo người ra quyết định.

| Nhịp | Người xem | Chỉ số nên có | Quyết định thường gặp |
|---|---|---|---|
| Trong ngày | Trưởng ca, điều phối | Mức dịch vụ, số lượt chờ, lượt theo chủ đề tăng bất thường (PT 30, 42) | Điều người giữa các kênh, bật lời nhắn sự cố |
| Hằng tuần | Quản lý vận hành | Lý do liên hệ, liên hệ lặp, tồn đọng, sai số dự báo (PT 28, 29, 30, 40) | Sửa ca trực, gửi vấn đề cho phòng ban gây ra |
| Hằng tháng | Giám đốc chăm sóc khách hàng | Chi phí mỗi vấn đề, khiếu nại, mức hài lòng, chất lượng, đối tác, AI agent (PT 07, 32, 33, 35, 36, 43) | Chọn quy trình cần sửa, chỉnh hợp đồng đối tác |
| Hằng quý | Ban điều hành | Lời hứa bị phá vỡ, khách rời bỏ, giá trị ròng, danh tiếng, tuân thủ (PT 02, 26, 38, 44, 46, 47) | Đầu tư, đổi chính sách, đổi cam kết với khách |

*Bảng 4.2. Nhịp theo dõi chỉ số theo vai trò. Nguồn: nhận định của tác giả.*

### 4.5 Vai trò của AI trong phân tích chăm sóc khách hàng

Đến năm 2027, AI có thể hỗ trợ bộ phận chăm sóc khách hàng ở ba tầng: tự động gán lý do liên hệ và chấm chất lượng cho toàn bộ tương tác thay vì một mẫu nhỏ, trả lời câu hỏi về số liệu bằng ngôn ngữ tự nhiên ("vì sao lượt liên hệ tuần này tăng?"), và trực tiếp trả lời khách dưới dạng AI agent. Cả ba tầng đều dựa trên cùng một nền: dữ liệu tương tác nối được theo khách, tri thức còn đúng và định nghĩa chỉ số thống nhất.

AI chỉ trả lời đúng khi doanh nghiệp đã thống nhất định nghĩa chỉ số. Định nghĩa lệch nhau, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: thứ tự đúng là tư duy, mã khách dùng chung và định nghĩa chỉ số trước, AI sau. Dữ liệu hội thoại là dữ liệu cá nhân, nên AI agent dùng dữ liệu này cần kiểm soát quyền truy cập và có nhật ký.

- Hiểu đường đi của một vấn đề từ lúc khách liên hệ tới lúc xong, rồi bắt đầu từ PT 28, 29 và 35.
- Data Analyst và Business User cần chung một định nghĩa cho vấn đề, lượt liên hệ lại và lần giải quyết.
- AI hiệu quả nhất khi đứng trên dữ liệu đã nối theo khách và tri thức đã làm sạch.
