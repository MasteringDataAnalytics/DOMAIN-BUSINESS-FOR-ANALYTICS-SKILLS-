# Quy ước: định nghĩa, dữ liệu, quyền riêng tư, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Dữ liệu trẻ em và nhóm nhỏ · 4 Mã nối dữ liệu của một người học · 5 Hệ thống chứa dữ liệu · 6 Ba loại so sánh · 7 Tương quan và nguyên nhân · 8 Chọn biểu đồ · 9 Cấp độ dữ liệu và lộ trình 90 ngày · 10 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong cơ sở giáo dục nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch thế nào nếu nhầm |
|---|---|---|---|
| Học sinh đang học | Có hay không tính em bảo lưu, học thử, đã giữ chỗ nhưng chưa đi học | Đang học và đã phát sinh học phí vào ngày chốt số; nêu rõ ngày | Tuyển sinh, đào tạo, kế toán ra ba con số |
| Tái ghi danh | Mẫu số có hay không lớp cuối cấp; tử số có tính học sinh mới chuyển đến | Loại lớp 5, 9, 12; chỉ đếm học sinh cũ | Trộn học sinh mới làm tỷ lệ đẹp lên |
| Chuyển cấp nội bộ | Tính cả hệ thống hay từng cơ sở | Cả hệ thống, báo thêm theo cơ sở | Đổi cơ sở bị đếm thành mất học sinh |
| Tỷ lệ nhập học đại học | Trên số trúng tuyển hay trên chỉ tiêu | Báo cả hai, ghi mẫu số ngay cạnh | Hai tỷ lệ trả lời hai câu hỏi khác nhau |
| Tốt nghiệp đúng hạn | Chia cho số nhập học hay số còn lại ở năm cuối | Số nhập học của khóa | Chia cho số còn lại làm mất hết phần thôi học |
| Thôi học | Có hay không tính chuyển ngành, bảo lưu | Tách riêng cả hai | Báo động sai |
| Tỷ lệ có việc làm | Trên người trả lời hay trên người tốt nghiệp | Báo cả hai kèm tỷ lệ trả lời | Khoa ít người trả lời trông tốt hơn thật |
| Vắng kéo dài | Vắng không phép hay mọi lượt vắng; 10% hay ngưỡng khác | Mọi lượt vắng, từ 10% số buổi | Bỏ vắng có phép là bỏ mất em đi luyện thi, em ốm lâu |
| Đạt chuẩn | Nhận xét của giáo viên hay bài chung | Bài chung; nhận xét báo bên cạnh | Khoảng trống bị che tới lúc thi thật |
| Trúng tuyển nhờ phương thức | Một em trúng nhiều phương thức được tính mấy lần | Tính cho phương thức đã dùng để nhập học | Cộng các phương thức vượt tổng số học sinh |
| Học phí thực thu | Trước hay sau hoàn phí; học bổng là giảm trừ hay chi phí | Sau mọi giảm trừ và hoàn phí | So doanh thu mỗi học sinh giữa các cấp bị lệch |
| Sĩ số hòa vốn | Chỉ chi phí trực tiếp hay cả phần chi phí chung | Báo cả hai; quyết định đóng lớp dùng mức trực tiếp | Đóng nhầm lớp vẫn đang góp trả chi phí chung |
| CAC | Có hay không gồm lương tư vấn, sự kiện, học bổng đầu vào | Gồm mọi chi phí để có học sinh, trừ học bổng (nằm ở giảm trừ) | Kênh nhiều người tư vấn trông rẻ |
| Doanh thu trung tâm | Tiền thu bán gói hay giá trị buổi đã dạy | Giá trị buổi đã dạy; tiền thu trước là nghĩa vụ | Doanh số tăng che việc thiếu tiền để dạy |
| Người dùng hoạt động | Mở ứng dụng hay làm xong một bài | Làm xong ít nhất một hoạt động học | Lượt mở thông báo bị tính là học |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Trùng người**: một em có hai mã sau khi chuyển cấp, một gia đình xuất hiện ở ba kênh. Khử trùng theo số điện thoại phụ huynh, họ tên, ngày sinh.
2. **Ngày chốt số**: hai báo cáo lấy ở hai thời điểm khác nhau trong tháng 9 có thể lệch hàng chục em.
3. **Thang điểm**: thang 10, thang 30, thang 4, thang của kỳ đánh giá năng lực nằm lẫn trong một cột.
4. **Người biến mất khỏi mẫu**: học viên bỏ dở không có điểm đầu ra, cựu học sinh không trả lời. Nêu số người thiếu, đừng tính như thể họ không tồn tại.
5. **Nhóm nhỏ**: dưới 60 học sinh thì tỷ lệ nhảy mạnh giữa các năm; gộp hai, ba khóa hoặc báo số tuyệt đối.
6. **Đổi quy định giữa chuỗi số**: chương trình mới từ kỳ thi 2025, bỏ bằng tốt nghiệp trung học cơ sở từ 2026, sắp xếp còn 34 tỉnh, thành phố. Đánh dấu mốc đứt gãy, không nối thành một đường.

Báo số dòng bị loại và lý do.

## 3. Dữ liệu trẻ em và nhóm nhỏ

- Làm việc trên mã học sinh. File có họ tên, số điện thoại, địa chỉ, bệnh án thì không chép lại trong kết quả.
- Với sức khỏe tinh thần, kỷ luật, bắt nạt: chỉ báo cáo theo nhóm, và không báo cáo nhóm dưới khoảng 10 em. Con số 10 là thông lệ thận trọng, không phải quy định pháp luật; đơn vị có quy định chặt hơn thì theo quy định đó.
- Điểm rủi ro của một em là gợi ý để người lớn tới hỏi thăm. Không dùng để kỷ luật, xếp lớp, từ chối nhận hoặc cho thôi học.
- Cảnh báo sớm hiển thị cho đúng người cần biết: chủ nhiệm, tổ tư vấn, ban giám hiệu.
- Dữ liệu trẻ em cần cơ sở pháp lý và sự đồng ý theo Luật Bảo vệ dữ liệu cá nhân; nhà cung cấp phần mềm có xử lý dữ liệu học sinh cần hợp đồng (PT 44). Kèm khuyến nghị xác nhận với pháp chế.

## 4. Mã nối dữ liệu của một người học

```text
Gia đình quan tâm (số điện thoại, nguồn, ngày)
   → Hồ sơ dự tuyển (mã hồ sơ)
      → Mã học sinh duy nhất, giữ nguyên khi chuyển lớp, chuyển cấp, chuyển cơ sở
         → Lớp, thời khóa biểu, giáo viên      → Điểm, học bạ, bài thi, chứng chỉ
         → Điểm danh theo tiết, theo chuyến xe  → Khảo sát (ẩn danh thì không nối)
         → Học phí, giảm trừ, công nợ
            → Đầu ra: trúng tuyển, việc làm, cựu học sinh, giới thiệu gia đình mới
```

Ba chỗ đứt thường gặp: mã hồ sơ tuyển sinh không đi tiếp thành mã học sinh; mỗi cấp học cấp một mã mới; nguồn giới thiệu không được ghi lúc nhập học nên không tính được PT 05 và PT 29.

## 5. Hệ thống chứa dữ liệu

Ví dụ phần mềm chỉ để dễ hình dung, không phải khuyến nghị. Ở trường nhỏ, một số "hệ thống" vẫn là bảng tính và nhóm chat.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình | Ví dụ |
|---|---|---|---|
| SIS | Student Information System, quản lý học sinh, đào tạo | Hồ sơ, lớp, điểm, học bạ, tình trạng học | vnEdu, SMAS, MISA EMIS, phần mềm quản lý đào tạo |
| CRM | Customer Relationship Management, quan hệ gia đình, tuyển sinh | Gia đình quan tâm, lịch hẹn, nguồn | HubSpot, Salesforce, Bitrix24, bảng tính tuyển sinh |
| LMS | Learning Management System, quản lý học tập | Bài học, bài nộp, điểm thành phần | Moodle, Google Classroom, Canvas, Microsoft Teams |
| Khảo thí | Ngân hàng câu hỏi, thi và chấm | Kết quả từng câu, ma trận đề | Ngân hàng câu hỏi, phần mềm chấm thi |
| Điểm danh | Theo tiết, theo chuyến xe | Có mặt, vắng, lên xuống xe | Thẻ học sinh, ứng dụng điểm danh, sổ điện tử |
| Thời khóa biểu | Xếp lớp, phòng, giáo viên | Tiết dạy, phòng, nhóm môn | Phần mềm xếp thời khóa biểu, lịch phòng |
| Nhân sự | Hồ sơ, hợp đồng, chấm công | Định mức, thâm niên, nghỉ việc | Phần mềm nhân sự, chấm công, bảng lương |
| Kế toán học phí | Phải thu, giảm trừ, sổ cái | Học phí, công nợ, chi phí | MISA, Fast, phần mềm thu học phí |
| Khảo sát | Phụ huynh, học sinh, cựu học sinh | Hài lòng, giới thiệu, giờ học | Google Forms, Microsoft Forms, SurveyMonkey |
| Sản phẩm số | Nhật ký sự kiện của ứng dụng | Mở ứng dụng, làm bài, trả phí | Google Analytics, Mixpanel, Firebase |

## 6. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Tỷ lệ tái ghi danh khối 10 so với khóa trước | So điểm thi tuyệt đối giữa hai năm có đề khác nhau |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Số nhập học so với chỉ tiêu | Nhầm mẫu số giữa trúng tuyển và chỉ tiêu |
| Với nhóm tương đồng | Ở mức nào so với nơi khác? | Điểm môn so với toàn quốc cùng năm | So trường chọn lọc đầu vào với trường không chọn lọc |

## 7. Tương quan và nguyên nhân

Dữ liệu trường học rất dễ dẫn tới kết luận nhân quả sai, vì học sinh hiếm khi được chia ngẫu nhiên. Em tham gia câu lạc bộ, tự tìm tư vấn, học đều trên ứng dụng thường vốn đã có động lực cao hơn.

| Bằng chứng đang có | Cách viết phù hợp |
|---|---|
| Hai chỉ số cùng tăng hoặc cùng giảm | "đi cùng", "gợi ý", "cần kiểm tra" |
| So hai nhóm tự hình thành | "nhóm A cao hơn nhóm B; một phần có thể do cách chọn nhóm" |
| Trước và sau, có nhóm đối chứng tương đương | "góp phần làm tăng khoảng ..." |
| Chia ngẫu nhiên (A/B, bốc thăm lớp thử nghiệm) | "làm tăng ..." kèm khoảng sai số |

## 8. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 02, 03, 05, 08, 12, 16, 19, 25, 27, 33, 35, 37, 38, 43, 46, 47, 51, 55, 60 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 20 |
| Thay đổi theo thời gian, theo khối thế nào? | Đường, có đường ngưỡng | PT 09, 15, 57, 58 |
| Phần nào bị mất qua từng bước? | Phễu, thác nước, cột âm dương | PT 01, 10, 39, 42, 53, 59 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, chia ô | PT 04, 34, 56 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 11, 13, 18, 23, 48 |
| Thiết kế và thực tế cách nhau bao xa? | Quả tạ | PT 41, 49, 52 |
| So hai con số của từng nhóm? | Cột nhóm | PT 07, 17, 26, 29, 40, 45, 50 |
| Phân bố hoặc xu hướng của ít nhóm? | Cột đơn | PT 21, 22, 30, 32, 54 |
| Hai thước đo khác đơn vị? | Hai khung cạnh nhau | PT 06, 14, 24, 28, 31, 36 |
| Nhiều nhóm trên nhiều tiêu chí? | Bản đồ nhiệt | PT 44 |

Mỗi biểu đồ một ý, tiêu đề là câu kết luận, ghi mẫu số và ngày chốt số. Trục không bắt đầu từ 0 thì phải ghi chú. Hai khung khác đơn vị thì không so chiều cao. Không đặt hai nguồn khác phạm vi trên cùng một trục (ba ước tính EdTech là ví dụ điển hình).

## 9. Cấp độ dữ liệu và lộ trình 90 ngày

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân loại này là nhận định của tác giả, không phải chuẩn ngành.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Bảng tính, sổ giấy; mỗi bộ phận một danh sách học sinh | PT 02, 12, 17, 42, thêm PT 46 cho đại học, PT 55 và 57 cho trung tâm |
| 2. Chuẩn hóa | Một mã học sinh dùng chung; đề và định nghĩa thống nhất; báo cáo theo tháng | Thêm PT 01, 03, 05, 09, 10, 34, 40, 41, 47, 48, 58 |
| 3. Dự báo và tối ưu | Cảnh báo sớm, mô phỏng, thử nghiệm có đối chứng | Thêm PT 06, 13, 14, 28, 43, 50, 59, 60 |

1. **Ngày 1-30: đi theo một người học.** Ngồi cùng tư vấn viên nghe một cuộc gọi, dự một buổi tham quan, dự một tiết học, xem giáo viên nhập điểm và kế toán thu học phí. Vẽ lại cây chỉ số của nhóm mình phụ trách, ghi rõ mỗi con số nằm ở hệ thống nào và ai nhập.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi, viết định nghĩa, công thức, mẫu số và kỳ so sánh, rồi xác nhận với tuyển sinh, đào tạo và kế toán. Đặc biệt thống nhất ai được tính là "học sinh đang học" vào ngày chốt số.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ vì sao học sinh lớp 9 không ở lại. Đi xuống cây chỉ số để tìm nguyên nhân, nối dữ liệu theo mã học sinh, trình bày kết quả và hành động trước mốc tiếp theo của lịch năm học.

**AI trong phân tích giáo dục.** AI hỗ trợ được ba tầng: phát hiện bất thường (lớp có chuyên cần giảm đột ngột), trả lời câu hỏi bằng ngôn ngữ tự nhiên, và gợi ý quyết định (em nào cần gặp trước). Nếu tuyển sinh tính tỷ lệ nhập học trên trúng tuyển còn đào tạo tính trên chỉ tiêu, AI sẽ trả lời rất tự tin và vẫn sai. Cần kiểm soát ai xem được gì, truy vết được câu trả lời, và không để AI tự quyết định về một học sinh cụ thể.

## 10. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|---|---|---|
| ABC | Activity-Based Costing | Tính chi phí theo hoạt động |
| AI | Artificial Intelligence | Trí tuệ nhân tạo |
| CAC | Customer Acquisition Cost | Chi phí để có một học sinh, khách hàng |
| CRM | Customer Relationship Management | Quản lý quan hệ gia đình, tuyển sinh |
| DAU, MAU | Daily, Monthly Active Users | Người dùng hoạt động trong ngày, trong tháng |
| DFW | D, F, Withdraw | Điểm D, điểm F và rút học phần |
| ESSA | Every Student Succeeds Act | Đạo luật giáo dục Hoa Kỳ, có thang bằng chứng bốn mức |
| IELTS | International English Language Testing System | Kỳ thi tiếng Anh quốc tế, thang 9 |
| IRT | Item Response Theory | Lý thuyết ứng đáp câu hỏi |
| LMS | Learning Management System | Hệ thống quản lý học tập |
| LTV | Lifetime Value | Giá trị vòng đời |
| NPS | Net Promoter Score | Chỉ số sẵn sàng giới thiệu |
| NPV | Net Present Value | Giá trị hiện tại ròng |
| OECD | Organisation for Economic Co-operation and Development | Tổ chức Hợp tác và Phát triển Kinh tế |
| PISA | Programme for International Student Assessment | Chương trình Đánh giá Học sinh Quốc tế |
| ROI | Return on Investment | Tỷ suất lợi ích trên chi phí |
| SIS | Student Information System | Hệ thống quản lý học sinh, đào tạo |
| STEM | Science, Technology, Engineering, Mathematics | Khoa học, công nghệ, kỹ thuật và toán |
| CAC biên | Marginal CAC | Chi phí để có thêm một học sinh khi tăng ngân sách |
| Độ lệch chuẩn | Standard deviation | Thước đo mức phân tán; mức tăng 0,2 độ lệch chuẩn trở lên thường được coi là đáng kể trong giáo dục, đây là quy ước tham khảo |
| Giá trị gia tăng | Value-added | Phần tiến bộ cao hơn mức kỳ vọng của học sinh có cùng đầu vào |
| Sĩ số hòa vốn | Break-even class size | Số học sinh tối thiểu để lớp bù đủ chi phí |
