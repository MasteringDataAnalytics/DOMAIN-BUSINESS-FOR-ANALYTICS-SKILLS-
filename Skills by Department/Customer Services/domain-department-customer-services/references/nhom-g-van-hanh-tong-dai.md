Số trong mục "Ví dụ minh họa" là **số giả định**, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Vận hành chăm sóc khách hàng: dòng 19-22
- Cây chỉ số nhóm G: Vận hành chăm sóc khách hàng: dòng 23-42
- PT 28. Khối lượng và lý do liên hệ (Contact Volume and Contact Driver Analysis): dòng 43-116
- PT 29. Giải quyết ngay lần đầu (First Contact Resolution): dòng 117-190
- PT 30. Tốc độ phản hồi, cam kết dịch vụ và tồn đọng (Response Time, SLA and Backlog Analysis): dòng 191-262
- PT 31. Thời gian xử lý, năng suất và hoạch định nhân lực (AHT, Productivity and Workforce Planning): dòng 263-338
- PT 32. Chất lượng tương tác và mức hài lòng (Quality Assurance and CSAT Analysis): dòng 339-401
- PT 33. Khiếu nại, leo thang và khôi phục dịch vụ (Complaint, Escalation and Service Recovery): dòng 402-464
- PT 34. Tự phục vụ và tự động hóa (Self-Service and Automation Analysis): dòng 465-534
- PT 35. Chi phí phục vụ (Cost-to-Serve Analysis): dòng 535-605

# Phần 8. Nhóm G: Vận hành chăm sóc khách hàng

**Câu hỏi của nhóm:** Khách liên hệ vì điều gì, vấn đề nào chưa xong, và mỗi vấn đề tốn bao nhiêu để phục vụ?

## Tổng quan nhóm Vận hành chăm sóc khách hàng

Tám phân tích trong nhóm này là bộ số liệu mà trưởng bộ phận chăm sóc khách hàng dùng hằng tuần: khối lượng và lý do liên hệ, giải quyết ngay lần đầu, tốc độ phản hồi và tồn đọng, thời gian xử lý và nhân lực, chất lượng, khiếu nại, tự phục vụ và chi phí. Nhóm này do MDA bổ sung và đã đối chiếu công thức với bộ chỉ số dịch vụ của Salesforce cùng tài liệu của ICMI, SQM Group và Call Centre Helper.

## Cây chỉ số nhóm G: Vận hành chăm sóc khách hàng

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Chi phí phục vụ [mỗi năm, PT 35]
  - Số lượt liên hệ
    - Vấn đề cần nhân viên [PT 28, 34]
    - (×) Lượt mỗi vấn đề [PT 29, 33]
  - (×) Chi phí mỗi lượt
    - Thời gian xử lý [PT 31]
    - (×) Chi phí mỗi giờ công [PT 31]

Yếu tố bao quanh: Mức dịch vụ, tồn đọng [PT 30]; Chất lượng, hài lòng [PT 32]; Khôi phục dịch vụ [PT 33].

### Đọc cây chỉ số này thế nào

Gốc của cây là **chi phí phục vụ mỗi năm**. Nó bằng **số lượt liên hệ nhân với chi phí mỗi lượt**. Số lượt liên hệ bằng số vấn đề cần nhân viên xử lý (PT 28, sau khi trừ phần khách tự phục vụ được ở PT 34) nhân với số lượt trên mỗi vấn đề (PT 29, 33). Chi phí mỗi lượt bằng thời gian xử lý nhân với chi phí mỗi giờ công, trong đó chi phí giờ công phụ thuộc cách xếp ca và mức hao hụt nhân lực (PT 31). Ba yếu tố bao quanh là mức dịch vụ và tồn đọng (PT 30), chất lượng và mức hài lòng (PT 32), và khả năng khôi phục dịch vụ sau sự cố (PT 33): chúng không nằm trong công thức chi phí nhưng quyết định khách có quay lại không.

**Ví dụ truy vết (minh họa).** Chi phí bộ phận của Công ty Bán lẻ Minh Họa là 54 tỷ đồng. Đi xuống cây: 800.000 vấn đề nhân 1,5 lượt mỗi vấn đề được 1,2 triệu lượt, nhân 45.000 đồng mỗi lượt. Chi phí mỗi lượt không cao bất thường; điểm bất thường là 1,5 lượt mỗi vấn đề, tức 400.000 lượt là liên hệ lại. Tách theo chủ đề, đổi trả và hoàn tiền cần gần 1,9 lượt mỗi vấn đề. Kết luận: giảm liên hệ lại ở một chủ đề có tác dụng lớn hơn ép thời gian xử lý ở mọi chủ đề.

## PT 28. Khối lượng và lý do liên hệ (Contact Volume and Contact Driver Analysis)

**Câu hỏi kinh doanh:** Khách liên hệ vì điều gì, lượt nào tránh được, và phòng ban nào tạo ra nguyên nhân?
**Ai dùng:** Giám đốc chăm sóc khách hàng, vận hành, sản phẩm.

### Mục tiêu phân tích

Xác định khách liên hệ vì điều gì, lượt liên hệ nào có thể tránh được, và phòng ban nào tạo ra nguyên nhân. Đây là phân tích nên làm đầu tiên vì mọi phân tích khác trong nhóm đều dùng kết quả của nó.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Toàn bộ lượt tương tác 12 tháng: thời điểm, kênh, chủ đề, mã khách, mã đơn | Theo lượt | CRM, tổng đài, chat |
| Số đơn hàng và số khách hoạt động | Theo tháng | Đơn hàng |
| Mẫu ghi âm, đoạn chat để kiểm tra nhãn chủ đề | Theo lượt | Tổng đài, ghi âm, chat |
| Lịch khuyến mãi, sự cố, thay đổi chính sách | Theo ngày | Marketing, tài liệu chính sách |

### Cách tính

```
Lượt liên hệ trên 100 đơn = Tổng số lượt liên hệ / Tổng số đơn hàng × 100
Lượt trên mỗi vấn đề = Tổng số lượt liên hệ / Tổng số vấn đề
Tỷ trọng chủ đề (%) = Số lượt của chủ đề / Tổng số lượt × 100
```

Gộp các lượt liên hệ về cùng một nhu cầu của cùng một khách trong 7 ngày thành một "vấn đề" và luôn phân biệt số lượt với số vấn đề. Lập Pareto theo chủ đề, xếp mỗi chủ đề vào một trong bốn hướng xử lý (loại bỏ nguyên nhân, chuyển sang tự phục vụ, đơn giản hóa, đầu tư phục vụ tốt hơn) và gán phòng ban gây ra nguyên nhân, không phải phòng ban trả lời khách.

### Lưu ý khi phân tích

- **Nhãn chủ đề sai** khoảng một phần năm theo PT 15; chủ đề nhỏ cần kiểm tra tay.
- **Khách liên hệ nhiều kênh** cho cùng một vấn đề làm số lượt bị thổi lên.
- **Giảm lượt liên hệ bằng cách giấu số hotline** không phải là cải thiện.

### Định dạng kết quả đầu ra

Biểu đồ Pareto chủ đề theo số lượt, kèm bản đồ nhiệt lượt liên hệ theo giờ và ngày trong tuần, và bảng hướng xử lý cùng phòng ban chịu trách nhiệm.

Tiêu đề biểu đồ mẫu (số giả định): "Giao hàng và đổi trả chiếm gần một nửa số lượt liên hệ".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định):

| Chủ đề | Số vấn đề | Số lượt | Tỷ trọng lượt | Hướng xử lý |
|---|---|---|---|---|
| Tình trạng đơn, giao hàng | 240.000 | 315.000 | 26,3% | Loại bỏ, tự phục vụ |
| Đổi trả, hoàn tiền | 128.000 | 240.000 | 20,0% | Đơn giản hóa |
| Hướng dẫn sử dụng, kỹ thuật | 144.000 | 216.000 | 18,0% | Tự phục vụ |
| Thanh toán, hóa đơn | 112.000 | 164.500 | 13,7% | Đơn giản hóa |
| Tài khoản, tích điểm | 96.000 | 123.000 | 10,3% | Tự phục vụ |
| Khiếu nại chất lượng, thái độ | 48.000 | 96.750 | 8,1% | Đầu tư phục vụ |
| Khác | 32.000 | 44.750 | 3,7% | Rà soát nhãn |
| **Tổng** | **800.000** | **1.200.000** | **100%** | |

Có 57,1 lượt liên hệ trên 100 đơn và trung bình 1,5 lượt cho mỗi vấn đề. Hai chủ đề đầu chiếm 46,3% số lượt và đều có nguyên nhân nằm ngoài bộ phận, ở giao vận, kho và kế toán. Đổi trả đứng thứ ba về số vấn đề nhưng thứ hai về số lượt vì khách phải liên hệ nhiều lần; chỉ nhìn số lượt hoặc chỉ nhìn số vấn đề đều bỏ sót điều này.

### Tham chiếu và bối cảnh Việt Nam

- Trung tâm chăm sóc khách hàng của Tổng công ty Điện lực miền Bắc tiếp nhận hơn 13,29 triệu yêu cầu năm 2025, tăng gần 20% so với năm trước.[13]
- Salesforce khuyến nghị theo dõi khối lượng yêu cầu theo kênh, loại vấn đề và sản phẩm.[31]
- Chưa có số liệu công khai về số lượt liên hệ trên 100 đơn của ngành bán lẻ Việt Nam.

### Bổ sung kỹ thuật 2027

Phân loại ý định của khách tự động từ nội dung hội thoại để có lý do liên hệ cho 100% tương tác, kể cả phiên với AI agent. Phân tích theo giờ, ngày, tháng để tách mùa vụ khỏi xu hướng trước khi đưa vào dự báo.

### Hành động cải thiện chỉ số

1. Gửi cập nhật trạng thái đơn chủ động để giảm nhóm câu hỏi "đơn của tôi đâu".
2. Chuyển báo cáo lý do liên hệ hằng tuần cho phòng ban gây ra nguyên nhân.
3. Đặt mục tiêu giảm lượt liên hệ trên 100 đơn cho cả công ty, không chỉ cho bộ phận chăm sóc khách hàng.
4. Rà soát lại danh mục chủ đề mỗi quý.

## PT 29. Giải quyết ngay lần đầu (First Contact Resolution)

**Câu hỏi kinh doanh:** Chủ đề nào khiến khách phải liên hệ lại nhiều nhất, và liên hệ lặp tốn bao nhiêu tiền?
**Ai dùng:** Giám đốc chăm sóc khách hàng, trưởng nhóm, tài chính.

### Mục tiêu phân tích

Đo tỷ lệ vấn đề được giải quyết trong một lần liên hệ, tìm chủ đề và nguyên nhân khiến khách phải liên hệ lại, và tính chi phí của việc liên hệ lặp.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Tương tác có mã khách, chủ đề, thời điểm, kết quả | Theo lượt, mọi kênh | CRM, tổng đài, chat |
| Lý do chưa giải quyết được | Theo mẫu 50 trường hợp mỗi chủ đề | Tổng đài, ghi âm |
| Câu hỏi "vấn đề đã được giải quyết chưa" | Theo phản hồi | Khảo sát sau tương tác |
| Chi phí mỗi lượt theo kênh | Theo kênh | Kế toán |

### Cách tính

```
FCR nội bộ (%) = Số vấn đề không có liên hệ lặp trong 7 ngày trên mọi kênh / Tổng số vấn đề × 100
FCR theo khảo sát (%) = Số khách xác nhận xong ngay lần đầu / Tổng số khách trả lời × 100
Chi phí liên hệ lặp = Số lượt liên hệ lại × Chi phí biến đổi mỗi lượt
```

Chốt định nghĩa và áp dụng thống nhất cho mọi kênh. Báo cáo song song hai con số: số nội bộ có đủ dữ liệu nhưng không thấy khách đã bỏ cuộc, số khảo sát phản ánh cảm nhận của khách nhưng chỉ có ở người trả lời. Xếp chủ đề theo số vấn đề không giải quyết lần đầu, không chỉ theo tỷ lệ.

### Lưu ý khi phân tích

- **Khách bỏ cuộc không liên hệ lại** được tính là đã giải quyết trong số nội bộ.
- **Cửa sổ thời gian** làm kết quả thay đổi: 3 ngày cho số cao hơn 7 ngày; chủ đề như hoàn tiền có thể cần cửa sổ dài hơn.
- **Nhân viên ngại mở yêu cầu mới** để giữ chỉ số nếu FCR bị dùng làm chỉ tiêu phạt cá nhân.

### Định dạng kết quả đầu ra

Biểu đồ phân tán đặt từng chủ đề theo số vấn đề và tỷ lệ giải quyết ngay lần đầu, kích thước điểm theo số vấn đề tồn, kèm Pareto nguyên nhân và bảng chi phí liên hệ lặp.

Tiêu đề biểu đồ mẫu (số giả định): "Đổi trả vừa nhiều vấn đề vừa có tỷ lệ giải quyết thấp".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định):

| Chủ đề | FCR | Vấn đề không giải quyết lần đầu | Tỷ trọng |
|---|---|---|---|
| Đổi trả, hoàn tiền | 44% | 71.680 | 28,0% |
| Tình trạng đơn, giao hàng | 80% | 48.000 | 18,8% |
| Hướng dẫn sử dụng, kỹ thuật | 68% | 46.080 | 18,0% |
| Thanh toán, hóa đơn | 70% | 33.600 | 13,1% |
| Khiếu nại chất lượng, thái độ | 35% | 31.200 | 12,2% |
| Tài khoản, tích điểm | 82% | 17.280 | 6,8% |
| Khác | 74,5% | 8.160 | 3,2% |
| **Tổng** | **68%** | **256.000** | **100%** |

Có 400.000 lượt liên hệ lại, chi phí biến đổi 9,6 tỷ đồng; tính theo chi phí đầy đủ là 18 tỷ đồng. Khiếu nại có tỷ lệ thấp nhất, nhưng đổi trả tạo ra nhiều vấn đề tồn nhất, nên ưu tiên theo số lượng tuyệt đối. Khi tính tiền tiết kiệm, dùng 9,6 tỷ đồng; con số 18 tỷ gồm cả chi phí cố định không giảm ngay.

### Tham chiếu và bối cảnh Việt Nam

- Salesforce tính chỉ số này bằng số yêu cầu được giải quyết mà không mở lại hay theo dõi thêm chia cho tổng số yêu cầu, và phân biệt "first call" (chỉ điện thoại) với "first contact" (mọi kênh).[31][48]
- SQM Group đo bằng khảo sát sau cuộc gọi: bình quân 71% năm 2022; theo loại cuộc gọi, khiếu nại chỉ đạt 47% và kỹ thuật 63%.[36] Đây là số Bắc Mỹ, đo khác cách với ví dụ minh họa.
- Chưa có số liệu công khai về tỷ lệ giải quyết ngay lần đầu tại Việt Nam.

### Bổ sung kỹ thuật 2027

Tách hai con số: tỷ lệ của nhân viên và tỷ lệ đầu cuối tính cả phiên AI agent trước đó. Dùng mô hình ngôn ngữ so ý định của hai lượt liên hệ liên tiếp để xác định có cùng vấn đề không, thay cho chỉ so mã chủ đề.

### Hành động cải thiện chỉ số

1. Lập nhóm chuyên xử lý đổi trả từ đầu tới cuối.
2. Nâng hạn mức tự quyết cho tuyến đầu theo PT 22.
3. Cho nhân viên xem trạng thái xử lý của kho và kế toán theo thời gian thực; gọi lại chủ động trước khi khách phải hỏi lần hai.
4. Đưa chỉ số này vào chỉ tiêu nhóm, không dùng làm chỉ tiêu phạt cá nhân.

## PT 30. Tốc độ phản hồi, cam kết dịch vụ và tồn đọng (Response Time, SLA and Backlog Analysis)

**Câu hỏi kinh doanh:** Cam kết thời gian trượt ở kênh nào, khung giờ nào, và tồn đọng đang tăng hay giảm?
**Ai dùng:** Quản lý vận hành tổng đài, hoạch định nhân lực.

### Mục tiêu phân tích

Đánh giá khả năng đáp ứng cam kết thời gian theo kênh và khung giờ, tỷ lệ khách bỏ cuộc và mức tồn đọng, để biết thiếu người hay xếp người sai giờ.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Thời điểm vào hàng chờ, được trả lời, kết thúc, bỏ cuộc | Theo lượt | Tổng đài, chat |
| Cam kết thời gian theo kênh, mốc đạt và vi phạm | Theo yêu cầu | CRM |
| Yêu cầu mở, đóng, quá hạn | Theo ngày | CRM |
| Số nhân viên trực theo khung 30 phút | Theo khung giờ | Xếp ca |

### Cách tính

```
Mức dịch vụ (%) = Số lượt được trả lời trong ngưỡng / Tổng số lượt vào × 100
Tỷ lệ bỏ cuộc (%) = Số lượt bỏ cuộc / Tổng số lượt vào × 100
Số ngày tồn đọng = Số yêu cầu đang mở / Số yêu cầu đóng bình quân mỗi ngày
```

Tính theo từng kênh và từng khung giờ, báo cáo cả trung vị và phân vị 90 của thời gian chờ. So lượng vào và lượng ra mỗi ngày để biết tồn đọng đang tăng hay giảm, rồi phân tích tuổi yêu cầu và nguyên nhân quá hạn: chờ nội bộ, chờ khách, chưa ai nhận.

### Lưu ý khi phân tích

- **Mức dịch vụ bình quân ngày** che lấp khung giờ rất xấu; ICMI khuyến nghị báo cáo theo từng khoảng thời gian.[38]
- **Tin trả lời tự động** có thể bị tính là phản hồi đầu tiên; cần tách phản hồi của người, của AI và tin tự động.
- **Lượt bỏ cuộc rất ngắn**, ví dụ dưới 5 giây, cần quy ước thống nhất có tính hay không.

### Định dạng kết quả đầu ra

Biểu đồ đường mức dịch vụ theo khung giờ trong ngày, có đường cam kết, kèm bảng cam kết theo kênh và biểu đồ yêu cầu vào, ra, tồn đọng theo ngày.

Tiêu đề biểu đồ mẫu (số giả định): "Mức dịch vụ hotline chỉ trượt ở hai khung giờ cao điểm".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định):

| Kênh | Cam kết | Thực tế |
|---|---|---|
| Hotline | 80% trong 20 giây | 71,4% |
| Chat | 80% trong 2 phút | 76,8% |
| Email | 90% trong 24 giờ | 84,0% |
| Mạng xã hội | 80% trong 1 giờ | 69,5% |

Với hotline, khung 9-11 giờ chiếm 24% số lượt và chỉ đạt 52,0%; khung 19-21 giờ chiếm 18% và đạt 48,0%; các giờ còn lại đạt 86,7%, vượt cam kết. Tỷ lệ bỏ cuộc hotline 8,6%. Trong các yêu cầu không xong ngay trong lượt liên hệ và phải xử lý tiếp, có 4.600 yêu cầu đang mở, 1.380 quá hạn (30%); mỗi ngày mở thêm 540, đóng được 525, tồn đọng tương đương 8,8 ngày.

Vấn đề là bố trí ca, chưa phải tổng số người. Tồn đọng tăng 15 yêu cầu mỗi ngày; nếu không can thiệp, sau 90 ngày sẽ thêm khoảng 1.350 yêu cầu.

### Tham chiếu và bối cảnh Việt Nam

- Salesforce đo thời gian phản hồi đầu tiên từ lúc tạo yêu cầu tới phản hồi đầu tiên của người hoặc AI, và khuyến nghị theo dõi tồn đọng theo tuổi (trên 24 giờ, trên 48 giờ).[31] Mức 80% trong 20 giây là ví dụ phổ biến, không phải chuẩn bắt buộc.
- Sáu tháng đầu năm 2026, tổng đài bảo vệ người tiêu dùng 1800.6838 tiếp nhận và xử lý 62,9% số cuộc gọi đến.[9]
- 15 trên 18 ngành trong khảo sát năm 2026 nêu thời gian chờ lâu là vấn đề ảnh hưởng đáng kể.[11]

### Bổ sung kỹ thuật 2027

Trong Salesforce, tuân thủ cam kết nên đo trên các mốc của yêu cầu (đạt hay vi phạm) thay vì tự tính từ thời điểm tạo và đóng. Cho khách chọn được gọi lại thay vì chờ máy, và đo riêng thời gian chờ của nhóm này.

### Hành động cải thiện chỉ số

1. Chuyển ca từ giờ thấp điểm sang 9-11 giờ và 19-21 giờ, dùng ca gãy hoặc bán thời gian.
2. Cho khách chọn được gọi lại thay vì chờ máy.
3. Dành một nhóm xử lý yêu cầu quá hạn trong 3 tuần, sau đó giữ lượng ra bằng hoặc cao hơn lượng vào.
4. Đặt cam kết thời gian nội bộ cho các phòng ban mà bộ phận chăm sóc khách hàng phải chờ.

## PT 31. Thời gian xử lý, năng suất và hoạch định nhân lực (AHT, Productivity and Workforce Planning)

**Câu hỏi kinh doanh:** Cần bao nhiêu người ở từng khung giờ, và ép thời gian xử lý có làm khách gọi lại không?
**Ai dùng:** Hoạch định nhân lực, quản lý vận hành, tài chính.

### Mục tiêu phân tích

Xác định khối lượng công việc thật, mức sử dụng nhân lực và số người cần theo từng khung giờ, đồng thời kiểm tra việc ép thời gian xử lý có làm giảm chất lượng không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Thời gian đàm thoại, giữ máy, xử lý sau cuộc gọi | Theo lượt | Tổng đài |
| Số cuộc chat đồng thời, thời gian hoạt động thực | Theo nhân viên | Chat, CRM |
| Giờ công trả lương, nghỉ, đào tạo, họp, vắng mặt | Theo nhân viên, ngày | Xếp ca, chấm công |
| Tỷ lệ giải quyết ngay lần đầu | Theo nhân viên | CRM |

### Cách tính

```
AHT = (Thời gian đàm thoại + Giữ máy + Xử lý sau cuộc gọi) / Số lượt
Giờ công cần = Số lượt × AHT / Số tương tác đồng thời
Tỷ lệ hao hụt (%) = Giờ trả lương không sẵn sàng phục vụ / Tổng giờ trả lương × 100
Tỷ lệ bận (%) = Thời gian xử lý / Thời gian đăng nhập sẵn sàng × 100
Số người cần xếp ca = Số người cần theo mô hình hàng chờ / (1 − Tỷ lệ hao hụt)
```

Tỷ lệ hao hụt là shrinkage, tỷ lệ bận là occupancy. Call Centre Helper phân biệt occupancy (thời gian xử lý trên thời gian đăng nhập) với utilisation (thời gian đăng nhập trên thời gian ca),[39] trong khi Salesforce gọi chỉ số gần với occupancy là "rep utilization",[31] nên cần ghi rõ công thức khi báo cáo. Tính nhu cầu theo khung 30 phút bằng mô hình Erlang C cho hotline; với kênh có tỷ lệ bỏ cuộc cao, cân nhắc Erlang A vì mô hình này tính cả việc khách bỏ cuộc.[45]

### Lưu ý khi phân tích

- **Tỷ lệ bận kéo dài trên 85%** gắn với nguy cơ kiệt sức theo Call Centre Helper; nguồn này cũng lưu ý không có một mốc chuẩn duy nhất.[39]
- **Thời gian xử lý lấy từ hệ thống định tuyến** (từ lúc nhận tới lúc đóng một mục việc) không đồng nhất với công thức thoại ở trên; kênh nhắn tin xử lý đồng thời nên dùng thời gian hoạt động thực.[35]
- **Thời gian xử lý thấp** có thể do cắt ngang khách hoặc chuyển máy.

### Định dạng kết quả đầu ra

Biểu đồ đường so số người cần và số người trực theo khung giờ, kèm bảng khối lượng công việc theo kênh và bảng thời gian xử lý đặt cạnh tỷ lệ giải quyết theo nhóm nhân viên.

Tiêu đề biểu đồ mẫu (số giả định): "Thiếu người lúc 9-11 giờ và 19-21 giờ, thừa người giữa buổi chiều".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định, một tháng):

| Kênh | Lượt mỗi tháng | AHT (phút) | Đồng thời | Giờ công |
|---|---|---|---|---|
| Hotline | 45.000 | 6,8 | 1 | 5.100 |
| Chat | 35.000 | 9,5 | 2 | 2.771 |
| Email | 8.000 | 9,0 | 1 | 1.200 |
| Mạng xã hội | 7.000 | 7,5 | 1 | 875 |
| Tại quầy | 5.000 | 12,0 | 1 | 1.000 |
| **Tổng** | **100.000** | | | **10.946** |

150 nhân viên nhân 160 giờ là 24.000 giờ trả lương; hao hụt 30% còn 16.800 giờ sẵn sàng. Tỷ lệ bận bình quân 65,2%, cao điểm 91%, thấp điểm 44%. Tỷ lệ bận bình quân thấp nhưng cam kết vẫn trượt: kết hợp với PT 30, đây là bài toán xếp ca. Nếu chỉ tính theo bình quân ở tỷ lệ bận 80%, nhu cầu là khoảng 122 người; không dùng con số này để cắt 28 người vì nó bỏ qua cao điểm và hàng chờ.

Chia nhân viên hotline thành bốn nhóm theo thời gian xử lý: nhóm nhanh nhất (5,1 phút) có tỷ lệ giải quyết ngay lần đầu 61%, ba nhóm còn lại (6,2; 7,2; 8,7 phút) đạt 69%, 72% và 70%. Ép thời gian xử lý xuống 5 phút sẽ tạo thêm lượt liên hệ lại.

### Tham chiếu và bối cảnh Việt Nam

- Trong đối chuẩn của SQM Group năm 2022, thời gian xử lý bình quân là 589 giây, và cuộc gọi càng dài thì tỷ lệ giải quyết ngay lần đầu càng thấp: 76% với cuộc 1-3 phút, 62% với cuộc 15 phút.[36] Quan hệ này phản ánh độ khó của vấn đề, không có nghĩa là nói nhanh hơn sẽ giải quyết tốt hơn.
- ICMI coi tỷ lệ bận là hệ quả của mức dịch vụ và cách xếp ca, không nên đặt làm mục tiêu cá nhân.[38]
- Chưa có số liệu công khai về thời gian xử lý và tỷ lệ hao hụt của tổng đài Việt Nam.

### Bổ sung kỹ thuật 2027

Dự báo khối lượng theo khung 30 phút bằng mô hình chuỗi thời gian có biến khuyến mãi, và theo dõi sai số dự báo hằng tuần. Khi AI agent xử lý phần việc dễ, thời gian xử lý của nhân viên sẽ tăng vì phần còn lại khó hơn; cần điều chỉnh mục tiêu thay vì coi là năng suất giảm.

### Hành động cải thiện chỉ số

1. Xếp ca theo dự báo khung 30 phút.
2. Bỏ chỉ tiêu thời gian xử lý cá nhân, dùng khoảng chấp nhận được kết hợp tỷ lệ giải quyết.
3. Giảm thời gian tra cứu bằng màn hình hợp nhất, thay vì yêu cầu nói nhanh hơn.
4. Đào tạo đa kênh để điều người linh hoạt giữa email và hotline.

## PT 32. Chất lượng tương tác và mức hài lòng (Quality Assurance and CSAT Analysis)

**Câu hỏi kinh doanh:** Điểm chất lượng nội bộ có đo đúng điều khách quan tâm, và người chấm có chấm giống nhau không?
**Ai dùng:** Nhóm chất lượng, trưởng nhóm, đào tạo.

### Mục tiêu phân tích

Kiểm tra điểm chất lượng nội bộ có phản ánh điều khách quan tâm không, chấm điểm có nhất quán không, và yếu tố nào quyết định mức hài lòng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Phiếu chấm: tiêu chí, trọng số, điểm, người chấm | Theo tương tác | Chấm chất lượng |
| Mức hài lòng của cùng tương tác hoặc cùng nhân viên | Theo phản hồi | Khảo sát sau tương tác |
| Kết quả giải quyết, thời gian chờ, số lần chuyển máy | Theo lượt | CRM, tổng đài |
| Kết quả hai người chấm cùng một mẫu | Theo mẫu 50 tương tác | Chấm chất lượng |

### Cách tính

```
Tỷ lệ lấy mẫu (%) = Số tương tác được chấm / Tổng số tương tác × 100
Chênh lệch giữa người chấm = Trung bình trị tuyệt đối (Điểm người chấm A − Điểm người chấm B) trên cùng mẫu
Mức ảnh hưởng của yếu tố = Chênh lệch mức hài lòng giữa nhóm có và không có yếu tố đó
```

Kiểm tra cách chọn mẫu có ngẫu nhiên theo kênh, ca và chủ đề không. Tính tương quan giữa điểm chất lượng nội bộ và mức hài lòng, rồi so trọng số trong phiếu chấm với mức ảnh hưởng thật của từng yếu tố. Mức ảnh hưởng được quy đổi để tổng các tiêu chí bằng 100%, cùng thước đo với trọng số.

### Lưu ý khi phân tích

- **Chọn mẫu tương tác "đẹp"** làm điểm chất lượng cao giả tạo.
- **Mức hài lòng theo cá nhân** có ít phản hồi nên biến động lớn; không dùng để xếp hạng hằng tuần.
- **AI chấm tự động toàn bộ tương tác** vẫn cần hiệu chuẩn với người chấm.

### Định dạng kết quả đầu ra

Biểu đồ quả tạ đặt trọng số của từng tiêu chí trong phiếu chấm cạnh mức ảnh hưởng của nó tới mức hài lòng, kèm bảng chênh lệch giữa người chấm.

Tiêu đề biểu đồ mẫu (số giả định): "Phiếu chấm dành 60% cho kịch bản, trong khi khách quan tâm việc giải quyết".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 18.000 tương tác được chấm, bằng 1,5%, trung bình 10 tương tác mỗi nhân viên mỗi tháng. Điểm chất lượng nội bộ 84,5; mức hài lòng 76%; tương quan ở mức nhân viên r = 0,21. Chênh lệch trung bình giữa hai người chấm là 14 điểm. Mức hài lòng khi vấn đề được giải quyết ngay lần đầu là 86%, khi chưa giải quyết là 47,5%. 60% trọng số phiếu chấm dành cho tuân thủ kịch bản, trong khi yếu tố này chỉ giải thích khoảng 8% chênh lệch mức hài lòng; việc giải quyết vấn đề chiếm 15% trọng số nhưng giải thích khoảng 52%.

Tương quan 0,21 là yếu: phiếu chấm đang đo tuân thủ kịch bản, trong khi khách quan tâm vấn đề đã xong chưa. Chênh lệch 14 điểm giữa hai người chấm khiến việc xếp hạng nhân viên theo điểm chất lượng thiếu công bằng. Khoảng cách 38,5 điểm phần trăm theo kết quả giải quyết là yếu tố lớn nhất trong dữ liệu này.

### Tham chiếu và bối cảnh Việt Nam

- Theo SQM Group, với các cuộc gọi không được giải quyết ngay lần đầu, nguồn gốc lỗi thuộc về tổ chức ở 49% trường hợp, nhân viên 38% và khách hàng 13%.[36] Số Bắc Mỹ năm 2022.
- Một đơn vị vận hành tổng đài lớn tại Việt Nam nêu ví dụ: sự cố được kỹ thuật xác nhận đã xử lý xong, nhưng nếu khách chưa tiếp tục được công việc thì với khách vấn đề vẫn chưa kết thúc.[14]
- Chưa có số liệu công khai về tỷ lệ lấy mẫu chấm chất lượng tại tổng đài Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng AI chấm sơ bộ toàn bộ tương tác để mở rộng mẫu từ 1,5% lên 100%, người chấm tập trung vào các trường hợp bất thường và hiệu chuẩn mô hình hằng tháng. Phiên của AI agent cũng cần phiếu chấm riêng (PT 36).

### Hành động cải thiện chỉ số

1. Tăng trọng số cho "vấn đề được giải quyết" và "thông tin chính xác", giảm phần kịch bản.
2. Tổ chức hiệu chuẩn người chấm hằng tháng, mục tiêu chênh lệch dưới 5 điểm.
3. Dùng điểm chất lượng để huấn luyện, chưa dùng để thưởng phạt cho tới khi độ nhất quán đạt.
4. Thử AI chấm sơ bộ để mở rộng mẫu.

## PT 33. Khiếu nại, leo thang và khôi phục dịch vụ (Complaint, Escalation and Service Recovery)

**Câu hỏi kinh doanh:** Khiếu nại đến từ nguyên nhân nào, xử lý mất bao lâu, và có giữ được khách sau sự cố không?
**Ai dùng:** Giám đốc chăm sóc khách hàng, pháp chế, vận hành.

### Mục tiêu phân tích

Phân tích nguyên nhân khiếu nại, tốc độ xử lý, mức leo thang và khả năng giữ lại khách sau sự cố.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Hồ sơ khiếu nại: nguyên nhân, kênh, thời gian mở, đóng, cấp xử lý | Theo vụ việc | CRM |
| Giá trị và hình thức bồi thường | Theo vụ việc | Kế toán |
| Hành vi mua lại sau khiếu nại | Theo khách | Đơn hàng |
| Bài đăng công khai, khiếu nại gửi cơ quan bảo vệ người tiêu dùng | Theo vụ việc | Đánh giá công khai, hồ sơ pháp chế |

### Cách tính

```
Khiếu nại trên 100 đơn = Số khiếu nại / Số đơn hàng × 100
Tỷ lệ leo thang cấp xử lý (%) = Số khiếu nại chuyển lên cấp cao hơn / Tổng số khiếu nại × 100
Tỷ lệ mua lại sau khiếu nại (%) = Số khách mua lại trong 90 ngày / Số khách khiếu nại × 100
```

Tách ba khái niệm hay bị gộp dưới chữ "leo thang": chuyển lên cấp xử lý cao hơn, chuyển từ AI sang nhân viên (PT 36), và khiếu nại gửi ra ngoài doanh nghiệp. Lập Pareto nguyên nhân, gán phòng ban sở hữu, rồi phân nhóm theo thời gian xử lý và tính tỷ lệ mua lại của từng nhóm.

### Lưu ý khi phân tích

- **Nhiều khách không hài lòng rời đi** mà không khiếu nại.
- **Khiếu nại phức tạp** vừa xử lý lâu vừa khó giữ khách, nên thời gian không phải nguyên nhân duy nhất.
- **Số khiếu nại giảm** có thể do kênh khiếu nại khó dùng hơn.

### Định dạng kết quả đầu ra

Cột so sánh tỷ lệ mua lại theo ba nhóm thời gian xử lý, kèm Pareto nguyên nhân và danh sách khiếu nại rủi ro cao (an toàn sản phẩm, pháp lý, lan truyền công khai).

Tiêu đề biểu đồ mẫu (số giả định): "Xử lý khiếu nại trong 2 ngày giữ được khách nhiều hơn gấp đôi so với để quá 7 ngày".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 48.000 khiếu nại, 2,3 trên 100 đơn, thời gian xử lý trung vị 6,4 ngày; 10.080 khiếu nại leo thang cấp xử lý (21%). Nguyên nhân: giao trễ hoặc sai 34%, hoàn tiền chậm 27%, chất lượng sản phẩm 21%, thái độ 10%, khác 8%. Bồi thường 3,6 tỷ đồng, bình quân 75.000 đồng mỗi khiếu nại. Tỷ lệ mua lại trong 90 ngày: 58% khi xử lý trong 2 ngày (22% số khiếu nại), 44% khi mất 3-7 ngày (36%), 27% khi trên 7 ngày (42%); chung 39,9%.

Khách được xử lý trong 2 ngày mua lại nhiều hơn gấp đôi nhóm chờ trên 7 ngày; cần so trong cùng loại khiếu nại trước khi quy hết cho tốc độ. 61% nguyên nhân đến từ giao hàng và hoàn tiền, trùng với PT 02, 09 và 28. Thái độ nhân viên chỉ chiếm 10%, nên đào tạo giao tiếp không phải ưu tiên đầu tiên.

### Tham chiếu và bối cảnh Việt Nam

- Năm 2025, Ủy ban Cạnh tranh Quốc gia nhận 896 đơn, thư phản ánh của người tiêu dùng và xử phạt 17 tổ chức, cá nhân với tổng số tiền 2,71 tỷ đồng.[8]
- Từ 1/7/2026, quyết định giải quyết khiếu nại trên nền tảng thương mại điện tử không được phụ thuộc hoàn toàn vào hệ thống tự động hoặc AI mà phải có con người giám sát, xem xét.[23]
- ISO 10002:2018 là hướng dẫn quốc tế về xử lý khiếu nại trong tổ chức, có thể dùng làm khung rà soát quy trình.

### Bổ sung kỹ thuật 2027

Phát hiện sớm khiếu nại có nguy cơ lan truyền bằng phân tích cảm xúc trên hội thoại và bài đăng công khai. Quan điểm cho rằng khách được khôi phục tốt sẽ trung thành hơn cả khách chưa từng gặp sự cố nên được coi là giả thuyết cần kiểm chứng trên dữ liệu của chính doanh nghiệp.

### Hành động cải thiện chỉ số

1. Phân loại khiếu nại ngay khi nhận, xử lý trong 48 giờ với khách giá trị cao và khiếu nại rủi ro cao.
2. Giao một người theo khiếu nại từ đầu tới cuối và lập gói khắc phục chuẩn theo mức độ sự cố.
3. Gọi lại khách 7 ngày sau khi đóng khiếu nại.
4. Họp nguyên nhân gốc hằng tháng với giao vận và kế toán.

## PT 34. Tự phục vụ và tự động hóa (Self-Service and Automation Analysis)

**Câu hỏi kinh doanh:** Bao nhiêu phiên tự phục vụ thật sự giải quyết xong, và tự động hóa lời hay lỗ sau khi trừ liên hệ lại?
**Ai dùng:** Sản phẩm số, giám đốc chăm sóc khách hàng, tài chính.

### Mục tiêu phân tích

Đo tỷ lệ khách thật sự tự giải quyết được vấn đề qua web, ứng dụng, chatbot, và tính lợi ích ròng của tự động hóa sau khi trừ trường hợp khách phải quay lại gặp nhân viên.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Phiên tự phục vụ theo tác vụ và kết quả | Theo phiên | Web, ứng dụng, chatbot |
| Lượt liên hệ với nhân viên trong 7 ngày sau phiên | Theo khách, chủ đề | CRM, tổng đài |
| Chi phí vận hành công cụ | Theo công cụ | Kế toán |
| Mẫu hội thoại chatbot thất bại | Theo phiên | Chatbot |

### Cách tính

```
Tỷ lệ danh nghĩa (%) = Số phiên hoàn thành và không chuyển nhân viên / Tổng số phiên × 100
Tỷ lệ thực (%) = (Số phiên hoàn thành − Số phiên có liên hệ lại cùng vấn đề trong 7 ngày) / Tổng số phiên × 100
Lợi ích ròng = Số phiên giải quyết thực × Tỷ lệ thay thế × Chi phí biến đổi mỗi lượt − Chi phí công cụ
```

Tỷ lệ thay thế là phần phiên thật sự thay cho một lượt liên hệ, vì một số khách sẽ không gọi dù không có công cụ. Tài liệu dùng cùng cửa sổ 7 ngày với PT 29 để hai chỉ số so được với nhau.

### Lưu ý khi phân tích

- **Khách bỏ cuộc với chatbot** được tính là "tự giải quyết" nếu chỉ nhìn tỷ lệ danh nghĩa.
- **Chatbot dùng mô hình ngôn ngữ** có thể trả lời sai chính sách; cần giới hạn nguồn tri thức và kiểm tra mẫu.
- **Khi việc dễ được tự động hóa**, việc còn lại khó hơn nên thời gian xử lý và tỷ lệ giải quyết của nhân viên có thể xấu đi.

### Định dạng kết quả đầu ra

Cột nhóm so tỷ lệ danh nghĩa và tỷ lệ thực theo từng tác vụ, kèm mô hình lợi ích ròng và ma trận tác vụ nên và không nên tự động hóa.

Tiêu đề biểu đồ mẫu (số giả định): "Tỷ lệ thực thấp hơn danh nghĩa ở cả ba tác vụ, nhiều nhất ở chatbot".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định):

| Tác vụ | Phiên | Danh nghĩa | Liên hệ lại 7 ngày | Giải quyết thực | Tỷ lệ thực |
|---|---|---|---|---|---|
| Theo dõi đơn hàng | 300.000 | 252.000 (84%) | 52.000 | 200.000 | 66,7% |
| Yêu cầu đổi trả | 96.000 | 39.360 (41%) | 14.000 | 25.360 | 26,4% |
| Chatbot hỏi đáp khác | 204.000 | 80.640 (39,5%) | 52.000 | 28.640 | 14,0% |
| **Tổng** | **600.000** | **372.000 (62%)** | **118.000** | **254.000** | **42,3%** |

Tỷ lệ 62% giảm còn 42,3% khi tính liên hệ lại; báo cáo của nhà cung cấp thường dừng ở con số đầu. Với tỷ lệ thay thế giả định 60%, có 152.400 lượt tránh được, nhân 24.000 đồng là 3,66 tỷ đồng; trừ chi phí công cụ 2,40 tỷ, lợi ích ròng 1,26 tỷ đồng mỗi năm. Kết quả phụ thuộc mạnh vào giả định 60%: điểm hòa vốn là khoảng 39%.

### Tham chiếu và bối cảnh Việt Nam

- KCS v6 định nghĩa thành công của tự phục vụ theo việc khách tìm được lời giải mà không cần mở yêu cầu hỗ trợ.[37]
- Trong khảo sát của Gartner đầu năm 2026, chỉ 7% khách đã dùng chatbot hoặc trợ lý số trong lần tương tác dịch vụ gần nhất, và 27% sẵn sàng thử lại sau một trải nghiệm tiêu cực.[12]
- Một ngân hàng Việt Nam công bố trợ lý AI tự xử lý 60% tổng yêu cầu;[15] thông tin công bố không nêu cách xác minh khách có liên hệ lại hay không.

### Bổ sung kỹ thuật 2027

Nối mã phiên tự phục vụ với mã yêu cầu để tính tỷ lệ thực tự động. Ước tính tỷ lệ thay thế bằng thử nghiệm: tắt công cụ với một nhóm nhỏ khách ngẫu nhiên trong thời gian ngắn và so số lượt liên hệ.

### Hành động cải thiện chỉ số

1. Thu hẹp chatbot về các chủ đề trả lời chắc chắn đúng.
2. Luôn có đường chuyển sang nhân viên, kèm nội dung đã trao đổi.
3. Sửa luồng đổi trả trên điện thoại trước khi thêm tính năng mới.
4. Dùng tỷ lệ thực trong hợp đồng và báo cáo với nhà cung cấp.

## PT 35. Chi phí phục vụ (Cost-to-Serve Analysis)

**Câu hỏi kinh doanh:** Tiền phục vụ khách đang đi vào kênh nào, phân khúc nào, và nên đo chi phí theo lượt hay theo vấn đề?
**Ai dùng:** Giám đốc tài chính, giám đốc chăm sóc khách hàng.

### Mục tiêu phân tích

Tính chi phí chăm sóc khách hàng theo lượt, theo vấn đề, theo kênh và theo phân khúc, để biết tiền đang đi đâu và nơi nào nên đầu tư hoặc cắt giảm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Chi phí bộ phận theo khoản mục | Theo tháng | Kế toán |
| Số lượt theo kênh, chủ đề, phân khúc | Theo lượt | CRM, tổng đài, chat |
| Giờ công theo kênh | Theo kênh, tháng | Xếp ca |
| Doanh thu theo phân khúc | Theo phân khúc | Đơn hàng |

### Cách tính

```
Chi phí mỗi lượt = Tổng chi phí bộ phận / Tổng số lượt
Chi phí mỗi vấn đề = Tổng chi phí bộ phận / Tổng số vấn đề
Chi phí phục vụ trên doanh thu (%) = Chi phí phục vụ của phân khúc / Doanh thu của phân khúc × 100
```

Lập cơ cấu chi phí và tách phần biến đổi, phần cố định. Phân bổ chi phí theo kênh dựa trên giờ công và công nghệ sử dụng, rồi đọc chi phí cùng tỷ lệ giải quyết và mức hài lòng để tránh tối ưu một chiều.

### Lưu ý khi phân tích

- **Chi phí mỗi lượt giảm** có thể do lượt liên hệ lặp tăng, tức hiệu quả giả.
- **Kênh rẻ mỗi lượt** có thể đắt mỗi vấn đề nếu khách phải liên hệ nhiều lần.
- **Phân bổ chi phí chung theo doanh thu** làm sai lệch so sánh phân khúc.

### Định dạng kết quả đầu ra

Thanh ngang chi phí phục vụ trên doanh thu theo phân khúc, có đường bình quân, kèm bảng cơ cấu chi phí và bảng chi phí theo kênh.

Tiêu đề biểu đồ mẫu (số giả định): "Phục vụ khách mới tốn 13,5% doanh thu của chính nhóm này".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): chi phí 54 tỷ đồng gồm nhân sự tuyến đầu 28,8 tỷ (53,3%, phần biến đổi), công nghệ và viễn thông 9,6 tỷ, quản lý và chất lượng 8,1 tỷ, mặt bằng và khác 4,5 tỷ, tuyển dụng và đào tạo 3,0 tỷ.

| Kênh | Lượt mỗi năm | Chi phí mỗi lượt (đồng) | Tổng (tỷ đồng) |
|---|---|---|---|
| Hotline | 540.000 | 62.000 | 33,48 |
| Chat | 420.000 | 28.000 | 11,76 |
| Email | 96.000 | 38.000 | 3,65 |
| Mạng xã hội | 84.000 | 32.000 | 2,69 |
| Tại quầy | 60.000 | 40.400 | 2,42 |

Chi phí bình quân 45.000 đồng mỗi lượt và 67.500 đồng mỗi vấn đề; tổng chi phí bằng 4,3% doanh thu. Theo phân khúc, chi phí phục vụ trên doanh thu là 2,1% với khách trung thành giá trị cao, 3,8% với khách mua thường xuyên, 7,6% với khách mua thỉnh thoảng và 13,5% với khách mới. Chi phí mỗi vấn đề cao hơn mỗi lượt 50% do liên hệ lại, và là chỉ số nên dùng để quản lý. Hotline chiếm 45% số lượt nhưng 62% chi phí; chuyển kênh chỉ có lợi nếu tỷ lệ giải quyết của chat không kém hơn.

### Tham chiếu và bối cảnh Việt Nam

- Salesforce tính chi phí mỗi yêu cầu bằng tổng chi phí hỗ trợ (lương, công cụ, chi phí chung) chia cho số yêu cầu đã xử lý.[31]
- Lương tối thiểu vùng tăng bình quân 7,2% từ 1/1/2026,[19] nên chi phí giờ công của tổng đài có xu hướng tăng đều hằng năm.
- Chưa có số liệu công khai về chi phí mỗi lượt liên hệ tại Việt Nam.

### Bổ sung kỹ thuật 2027

Bổ sung hai dòng chi phí mới: chi phí mỗi phiên AI và chi phí mỗi vấn đề AI giải quyết đã xác minh (PT 36), để so được với chi phí mỗi vấn đề của nhân viên. Mô phỏng kịch bản: giảm lượt liên hệ lại, đổi cơ cấu kênh, đổi giờ trực.

### Hành động cải thiện chỉ số

1. Đổi chỉ tiêu từ chi phí mỗi lượt sang chi phí mỗi vấn đề được giải quyết.
2. Ưu tiên giảm 400.000 lượt liên hệ lại trước khi cắt nhân sự.
3. Chuyển câu hỏi đơn giản từ hotline sang chat và tự phục vụ.
4. Tính lại chi phí theo kênh và phân khúc mỗi quý.
