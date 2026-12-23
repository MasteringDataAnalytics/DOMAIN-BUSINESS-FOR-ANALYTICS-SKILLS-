Số trong mục "Ví dụ minh họa" là **số giả định**, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Công nghệ: dòng 15-18
- Cây chỉ số nhóm D: Công nghệ: dòng 19-36
- PT 15. Năng lực phân tích dữ liệu khách hàng (Data Analytics): dòng 37-99
- PT 16. Phương pháp triển khai công nghệ (Methodology): dòng 100-161
- PT 17. Cá nhân hóa (Personalization): dòng 162-223
- PT 18. Nền tảng trải nghiệm số (Digital Experience Platforms and Systems): dòng 224-285

# Phần 5. Nhóm D: Công nghệ

**Câu hỏi của nhóm:** Công cụ và dữ liệu có đang giảm công sức cho khách và cho nhân viên không?

## Tổng quan nhóm Công nghệ

Công nghệ chỉ có giá trị khi làm khách tự xong việc nhanh hơn hoặc làm nhân viên trả lời đúng hơn. Bốn phân tích trong nhóm này kiểm tra dữ liệu khách hàng có nối được không, dự án công nghệ có đạt kết quả kinh doanh không, cá nhân hóa có tác dụng thật không, và kênh số đang đẩy bao nhiêu khách sang tổng đài.

## Cây chỉ số nhóm D: Công nghệ

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Lượt liên hệ tránh được [nhờ kênh số]
  - Phiên số hoàn thành thực
    - Phiên bắt đầu [PT 18]
    - (×) Tỷ lệ hoàn thành thực [PT 18, 34]
  - (×) Tỷ lệ thay thế liên hệ [PT 34]

Yếu tố bao quanh: Dữ liệu nối được [PT 15]; Cách triển khai [PT 16]; Cá nhân hóa [PT 17].

### Đọc cây chỉ số này thế nào

Gốc của cây là **số lượt liên hệ tránh được nhờ kênh số**. Nó bằng **số phiên số hoàn thành thực nhân với tỷ lệ thay thế liên hệ**, tức phần phiên mà nếu không có kênh số thì khách đã gọi tới (PT 34). Số phiên hoàn thành thực bằng số phiên bắt đầu nhân với tỷ lệ hoàn thành tác vụ sau khi trừ các phiên khách vẫn phải liên hệ lại (PT 18). Ba yếu tố bao quanh là dữ liệu có nối được theo mã khách không (PT 15), cách triển khai dự án (PT 16) và mức cá nhân hóa (PT 17).

**Ví dụ truy vết (minh họa).** Luồng yêu cầu đổi trả trên ứng dụng của Công ty Bán lẻ Minh Họa có 96.000 phiên bắt đầu nhưng chỉ 25.360 phiên hoàn thành thực (26,4%). Với tỷ lệ thay thế giả định 60%, luồng này tránh được khoảng 15.200 lượt liên hệ. Đi xuống cây, số phiên bắt đầu không thấp; điểm yếu là tỷ lệ hoàn thành, rơi mạnh nhất ở bước tải ảnh sản phẩm trên điện thoại. Nếu nâng tỷ lệ hoàn thành thực lên 60%, số lượt tránh được tăng lên khoảng 34.600. Kết luận: sửa một bước giao diện có giá trị hơn mua thêm một công cụ mới.

## PT 15. Năng lực phân tích dữ liệu khách hàng (Data Analytics)

**Câu hỏi kinh doanh:** Bao nhiêu tương tác biết được là của khách nào, và nhãn lý do liên hệ đáng tin tới đâu?
**Ai dùng:** Phân tích dữ liệu, công nghệ thông tin, chăm sóc khách hàng.

### Mục tiêu phân tích

Đánh giá dữ liệu khách hàng có đủ sạch, nối được với nhau và thật sự được dùng để ra quyết định hay không, đồng thời xác định khoảng trống về công cụ và kỹ năng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục nguồn dữ liệu và khóa liên kết | Theo nguồn | Tài liệu hệ thống |
| Tương tác có và không có mã khách | Theo lượt, kênh | CRM, tổng đài, chat |
| Mẫu 400 tương tác để kiểm tra nhãn lý do | Theo lượt | Tổng đài, ghi âm, chat |
| Danh sách quyết định lặp lại và dữ liệu được dùng | Theo quyết định | Phỏng vấn quản lý |

### Cách tính

```
Tỷ lệ liên kết (%) = Số lượt tương tác gắn được mã khách / Tổng số lượt tương tác × 100
Độ chính xác nhãn (%) = Số nhãn lý do đúng / Số mẫu kiểm tra × 100
Tỷ lệ quyết định dùng dữ liệu (%) = Số quyết định lặp lại có dùng dữ liệu / Tổng số quyết định lặp lại × 100
```

Vẽ sơ đồ nguồn dữ liệu và kiểm tra khả năng nối theo mã khách. Lấy mẫu ngẫu nhiên 400 tương tác, nghe hoặc đọc lại để kiểm tra lý do liên hệ được gán đúng không; với cỡ mẫu này, sai số của tỷ lệ ước tính vào khoảng 4-5 điểm phần trăm ở mức tin cậy 95%.

### Lưu ý khi phân tích

- **Nhãn lý do do nhân viên chọn vội** thường dồn vào mục đầu danh sách.
- **Tương tác không gắn được mã khách** tập trung ở mạng xã hội và khách mới, tạo thiên lệch.
- **Tập trung dữ liệu cá nhân** cần phân quyền truy cập và mục đích sử dụng rõ ràng (PT 38).

### Định dạng kết quả đầu ra

Thanh ngang tỷ lệ liên kết theo kênh, có đường bình quân, kèm sơ đồ nguồn dữ liệu và ma trận bài toán theo giá trị và độ sẵn sàng dữ liệu.

Tiêu đề biểu đồ mẫu (số giả định): "Mạng xã hội chỉ gắn được mã khách cho 22% tương tác".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): có 8 nguồn dữ liệu, 5 nguồn nối được theo mã khách. 852.000 trên 1.200.000 lượt tương tác gắn được mã khách (71%): hotline 86%, email 81%, chat 62%, tại quầy 52%, mạng xã hội 22%. Độ chính xác nhãn lý do liên hệ trên mẫu 400 là 78%, khoảng tin cậy 95% xấp xỉ 74% tới 82%. Có 8 trên 22 quyết định lặp lại dùng dữ liệu (36,4%).

29% tương tác không biết của ai, nên mọi phân tích theo khách hàng, gồm phân khúc và rời bỏ, đều thiếu phần này. Nhãn đúng 78% đủ để nhìn các chủ đề lớn, chưa đủ để kết luận về chủ đề nhỏ dưới 5% khối lượng.

### Tham chiếu và bối cảnh Việt Nam

- Trong khảo sát của Salesforce, doanh nghiệp hợp nhất dữ liệu các kênh dịch vụ có khả năng báo cáo triển khai AI "rất thành công" cao gấp 1,4 lần, và 88% lãnh đạo dịch vụ ưu tiên tích hợp công nghệ để gom dữ liệu.[32]
- "Dữ liệu và khả năng nắm bắt hành vi, cảm xúc khách hàng" là khoảng trống đầu tiên trong năm khoảng trống mà báo cáo năm 2025 nêu.[10]
- Chưa có số liệu công khai về tỷ lệ tương tác gắn được mã khách tại doanh nghiệp Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng mô hình ngôn ngữ gán lý do liên hệ tự động từ nội dung hội thoại và so với nhãn của nhân viên; chỗ lệch nhiều là nơi danh mục lý do cần sửa. Trong Salesforce, trường lý do của yêu cầu nên là danh sách có kiểm soát thay vì văn bản tự do.

### Hành động cải thiện chỉ số

1. Xác định khách bằng số điện thoại hoặc mã đơn ở đầu mỗi tương tác.
2. Rút danh mục lý do liên hệ xuống khoảng 20 đến 30 mã, định nghĩa không chồng lấn.
3. Kiểm tra nhãn hằng tháng trên mẫu ngẫu nhiên.
4. Đào tạo trưởng nhóm tự đọc và lọc dashboard; bắt đầu với bài toán dự báo khối lượng trước các mô hình phức tạp hơn.

## PT 16. Phương pháp triển khai công nghệ (Methodology)

**Câu hỏi kinh doanh:** Các dự án công nghệ dịch vụ có đạt chỉ số kinh doanh đã đặt, và tính năng đã mua có được dùng không?
**Ai dùng:** Giám đốc công nghệ, giám đốc chăm sóc khách hàng, tài chính.

### Mục tiêu phân tích

Đánh giá cách doanh nghiệp chọn, triển khai và cải tiến công nghệ chăm sóc khách hàng: có phương pháp rõ ràng, gắn mục tiêu kinh doanh và có người dùng cuối tham gia hay không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh sách dự án 24 tháng: ngân sách, tiến độ, phạm vi | Theo dự án | Quản lý dự án, tài chính |
| Chỉ số kinh doanh ban đầu và kết quả | Theo dự án | Báo cáo quản trị |
| Mức sử dụng tính năng sau triển khai | Theo tính năng, tuần | Nhật ký ứng dụng |
| Mức tham gia của nhân viên trong thiết kế, kiểm thử | Theo dự án | Phỏng vấn nhân viên |

### Cách tính

```
Tỷ lệ đạt mục tiêu (%) = Số dự án đạt chỉ số kinh doanh / Tổng số dự án × 100
Tỷ lệ sử dụng tính năng (%) = Số tính năng được dùng hằng tuần / Số tính năng đã triển khai × 100
```

Lập bảng dự án với kế hoạch và thực tế về thời gian, chi phí. Kiểm tra mỗi dự án có chỉ số kinh doanh từ đầu và có đo lại sau triển khai không.

### Lưu ý khi phân tích

- **Dự án thường được tuyên bố thành công** khi đưa vào chạy, không phải khi đạt kết quả.
- **Số dự án ít** nên tỷ lệ phần trăm biến động mạnh; đọc kèm số tuyệt đối.
- **Chi phí ẩn** như tích hợp và đào tạo hay bị bỏ ngoài ngân sách.

### Định dạng kết quả đầu ra

Thanh ngang xếp hạng năm tỷ lệ của danh mục dự án, kèm bảng từng dự án và danh sách nguyên nhân lệch kế hoạch.

Tiêu đề biểu đồ mẫu (số giả định): "Chỉ 2 trên 9 dự án công nghệ đạt chỉ số kinh doanh đã đặt".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): trong 9 dự án, 5 dự án có chỉ số kinh doanh từ đầu (55,6%), 4 đúng ngân sách (44,4%), 3 đúng tiến độ (33,3%) và 2 đạt chỉ số kinh doanh (22,2%). Tỷ lệ sử dụng tính năng là 47%.

Hơn một nửa tính năng đã trả tiền không được dùng thường xuyên; trước khi mua công cụ mới, nên khai thác phần đã có. 4 dự án không có chỉ số kinh doanh nên không thể kết luận thành công hay thất bại.

### Tham chiếu và bối cảnh Việt Nam

- 68% doanh nghiệp được khảo sát năm 2025 xem AI là ưu tiên chiến lược trong hai năm tới, nhưng mới 22% đã triển khai AI trong vận hành.[10]
- 79% lãnh đạo dịch vụ trong khảo sát của Salesforce coi đầu tư vào AI agent là thiết yếu.[32] Đây là khảo sát nhận thức, không phải bằng chứng về hiệu quả.
- Chưa có số liệu công khai về tỷ lệ dự án công nghệ dịch vụ đạt mục tiêu kinh doanh tại Việt Nam.

### Bổ sung kỹ thuật 2027

Với dự án AI agent, bổ sung bước kiểm thử trước khi chạy thật: bộ câu hỏi chuẩn, tiêu chí đạt, kịch bản chuyển sang nhân viên. Chia dự án thành các đợt 4 đến 6 tuần và đo sau mỗi đợt.

### Hành động cải thiện chỉ số

1. Chỉ duyệt dự án khi có chỉ số kinh doanh, số đo nền và người chịu trách nhiệm từ phía chăm sóc khách hàng.
2. Cho nhân viên tuyến đầu tham gia chọn công cụ và kiểm thử.
3. Rà soát mức sử dụng sau 90 ngày, tắt tính năng không cần và đào tạo lại phần còn giá trị.
4. Ghi đủ chi phí tích hợp và đào tạo vào ngân sách dự án.

## PT 17. Cá nhân hóa (Personalization)

**Câu hỏi kinh doanh:** Cá nhân hóa có thật sự làm khách mua lại nhiều hơn, và nhân viên có thấy lịch sử của khách khi trả lời không?
**Ai dùng:** Marketing, chăm sóc khách hàng, phân tích dữ liệu.

### Mục tiêu phân tích

Đo mức cá nhân hóa hiện tại trên từng kênh, kiểm chứng bằng thử nghiệm xem cá nhân hóa có tạo ra kết quả không, và xác định dữ liệu còn thiếu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Nội dung gửi khách và tiêu chí nhắm chọn | Theo chiến dịch, kênh | Marketing |
| Kết quả thử nghiệm: mua lại, mở tin, hủy nhận tin | Theo nhóm thử, nhóm đối chứng | Marketing, đơn hàng |
| Thông tin nhân viên nhìn thấy khi khách liên hệ | Theo kênh | CRM |
| Trạng thái đồng ý nhận tin của khách | Theo khách | CRM |

### Cách tính

```
Tỷ lệ có ngữ cảnh (%) = Số tương tác hiển thị lịch sử khách cho nhân viên / Tổng số tương tác × 100
Mức tăng tương đối (%) = (Tỷ lệ nhóm thử − Tỷ lệ nhóm đối chứng) / Tỷ lệ nhóm đối chứng × 100
```

Chạy thử nghiệm có nhóm đối chứng được chia ngẫu nhiên, kiểm định ý nghĩa thống kê và báo khoảng tin cậy của chênh lệch.

### Lưu ý khi phân tích

- **So khách nhận ưu đãi với khách không nhận** mà không chia ngẫu nhiên sẽ phóng đại hiệu quả.
- **Cá nhân hóa trên dữ liệu sai** gây phản cảm hơn nội dung chung.
- **Kiểm định nhiều chỉ số cùng lúc** làm tăng khả năng thấy khác biệt giả.

### Định dạng kết quả đầu ra

Hai cột so sánh tỷ lệ mua lại của nhóm đối chứng và nhóm thử, ghi rõ khoảng tin cậy, kèm bảng mức cá nhân hóa theo kênh.

Tiêu đề biểu đồ mẫu (số giả định): "Email theo lịch sử mua tăng tỷ lệ mua lại 1,9 điểm phần trăm".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): mỗi nhóm 40.000 khách. Nhóm đối chứng nhận email chung có tỷ lệ mua lại trong 60 ngày 14,0%; nhóm thử nhận email theo lịch sử mua đạt 15,9%. Chênh lệch 1,9 điểm phần trăm, khoảng tin cậy 95% từ 1,4 tới 2,4 điểm; mức tăng tương đối 13,6%. Chỉ 1 trên 5 kênh có cá nhân hóa, và 34% tương tác hiển thị lịch sử mua cho nhân viên.

Khoảng tin cậy không chứa 0, nên cá nhân hóa email có tác dụng trong thử nghiệm này. Khoảng trống lớn nhất nằm ở tuyến đầu: hai phần ba tương tác diễn ra khi nhân viên không biết khách đã mua gì.

### Tham chiếu và bối cảnh Việt Nam

- Zalo có khoảng 30.000 tài khoản chính thức của tổ chức, doanh nghiệp đang hoạt động vào tháng 6/2026,[5] là kênh gửi tin chăm sóc phổ biến.
- Luật Bảo vệ quyền lợi người tiêu dùng yêu cầu thông báo mục đích, phạm vi thu thập, sử dụng thông tin và được người tiêu dùng đồng ý.[26]
- Chưa có số liệu công khai về tác động của cá nhân hóa lên tỷ lệ mua lại tại Việt Nam.

### Bổ sung kỹ thuật 2027

Đồng bộ ngữ cảnh giữa các kênh để khách không phải kể lại vấn đề khi chuyển từ chatbot sang nhân viên. Trong khảo sát người tiêu dùng châu Á của Genesys và Twimbit, 59% khó chịu khi phải lặp lại thông tin;[46] khảo sát này không gồm Việt Nam.

### Hành động cải thiện chỉ số

1. Hiển thị lịch sử mua và liên hệ gần nhất cho nhân viên trên mọi kênh.
2. Mở rộng thử nghiệm từ email sang tin nhắn và ứng dụng, luôn giữ nhóm đối chứng.
3. Cho khách tự chọn chủ đề và tần suất nhận tin.
4. Rà soát căn cứ đồng ý trước mỗi chiến dịch dùng dữ liệu cá nhân.

## PT 18. Nền tảng trải nghiệm số (Digital Experience Platforms and Systems)

**Câu hỏi kinh doanh:** Tác vụ nào khách không tự làm được trên web, ứng dụng, và bao nhiêu phiên thất bại tràn sang tổng đài?
**Ai dùng:** Sản phẩm số, công nghệ thông tin, chăm sóc khách hàng.

### Mục tiêu phân tích

Đánh giá website, ứng dụng và các kênh số giúp khách tự hoàn thành việc cần làm tới đâu, và điểm lỗi nào trên nền tảng số đang đẩy khách sang tổng đài.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Phiên theo tác vụ: bắt đầu, từng bước, hoàn thành | Theo phiên | Web, ứng dụng |
| Tỷ lệ lỗi, tốc độ tải, thiết bị | Theo phiên | Nhật ký ứng dụng |
| Lượt liên hệ trong 24 giờ sau phiên | Theo khách | CRM, tổng đài |
| Kết quả kiểm thử người dùng | Theo tác vụ | Tài liệu sản phẩm |

### Cách tính

```
Tỷ lệ hoàn thành tác vụ (%) = Số phiên hoàn thành / Số phiên bắt đầu × 100
Tỷ lệ tràn sang nhân viên (%) = Số phiên thất bại có liên hệ trong 24 giờ / Tổng số phiên thất bại × 100
```

Chọn các tác vụ khách làm nhiều nhất, định nghĩa điểm bắt đầu và điểm hoàn thành, dựng phễu từng tác vụ và tách theo thiết bị để tìm bước rơi nhiều nhất.

### Lưu ý khi phân tích

- **Không phải phiên nào dừng giữa chừng cũng là thất bại**; khách có thể chỉ xem thông tin.
- **Khách không đăng nhập** khó nối với lượt liên hệ.
- **Dữ liệu trình duyệt** có thể thiếu do khách từ chối cookie.

### Định dạng kết quả đầu ra

Biểu đồ phễu của tác vụ yếu nhất, kèm bảng tỷ lệ hoàn thành và tỷ lệ tràn sang nhân viên theo tác vụ.

Tiêu đề biểu đồ mẫu (số giả định): "Bước tải ảnh làm mất 30% số phiên yêu cầu đổi trả".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): tác vụ theo dõi đơn hàng có 300.000 phiên bắt đầu, 252.000 phiên hoàn thành (84%). Tác vụ yêu cầu đổi trả có 96.000 phiên bắt đầu, 39.360 phiên hoàn thành (41%); trong 56.640 phiên thất bại, 31% liên hệ nhân viên trong 24 giờ, tương đương khoảng 17.560 lượt. Bước rơi nhiều nhất là tải ảnh sản phẩm trên điện thoại.

Tác vụ đổi trả thất bại nhiều hơn thành công và trùng với giai đoạn có điểm ưu tiên cao nhất ở PT 09. Một lỗi tải ảnh có thể tạo ra hàng nghìn lượt liên hệ; sửa giao diện rẻ hơn tăng người trực.

### Tham chiếu và bối cảnh Việt Nam

- Một ngân hàng cho biết khoảng 85% giao dịch mở tài khoản đã thực hiện trên kênh số, khoảng 80% khách tự thực hiện và hài lòng, khoảng 20% còn gặp khó khăn và phải chuyển phương thức khác.[11]
- Trung tâm chăm sóc khách hàng của Tổng công ty Điện lực miền Bắc tiếp nhận hơn 13,29 triệu yêu cầu năm 2025, trong đó tổng đài thoại nhận gần 1,5 triệu cuộc gọi.[13]
- Chưa có số liệu công khai về tỷ lệ hoàn thành tác vụ đổi trả trên ứng dụng bán lẻ Việt Nam.

### Bổ sung kỹ thuật 2027

Nối mã phiên số với mã yêu cầu hỗ trợ để tính tỷ lệ tràn tự động hằng tuần. Đặt nút gặp nhân viên ngay tại bước khách hay dừng và chuyển kèm dữ liệu đã nhập, để khách không phải làm lại từ đầu.

### Hành động cải thiện chỉ số

1. Sửa bước tải ảnh trên điện thoại, cho phép gửi ảnh sau.
2. Thêm nút trò chuyện với nhân viên tại bước khách hay dừng, chuyển kèm dữ liệu đã nhập.
3. Theo dõi tỷ lệ tràn sang nhân viên hằng tuần theo tác vụ.
4. Kiểm thử người dùng trước mỗi lần thay đổi lớn.
