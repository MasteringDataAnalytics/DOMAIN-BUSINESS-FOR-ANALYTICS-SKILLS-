Số trong mục "Ví dụ minh họa" là **số giả định**, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Kênh, dự báo và năng lực phục vụ: dòng 16-19
- Cây chỉ số nhóm I: Kênh, dự báo và năng lực phục vụ: dòng 20-40
- PT 39. Cơ cấu kênh và chuyển kênh (Channel Mix and Channel Switching): dòng 41-112
- PT 40. Dự báo khối lượng và độ chính xác dự báo (Contact Forecasting and Forecast Accuracy): dòng 113-174
- PT 41. Hiệu suất nhân viên và đội nhóm (Agent and Team Performance): dòng 175-238
- PT 42. Sự cố hàng loạt và phục vụ chủ động (Incident Surge and Proactive Service): dòng 239-301
- PT 43. Đối tác thuê ngoài (Outsourcing Partner Performance): dòng 302-371

# Phần 10. Nhóm I: Kênh, dự báo và năng lực phục vụ

**Câu hỏi của nhóm:** Khối lượng sẽ đến bao nhiêu, vào kênh nào, và doanh nghiệp có đủ người đúng việc để đón không?

## Tổng quan nhóm Kênh, dự báo và năng lực phục vụ

Năm phân tích trong nhóm này trả lời câu hỏi của người điều phối: khách bắt đầu ở kênh nào và có phải đổi kênh không, khối lượng tuần tới là bao nhiêu, nhân viên nào thật sự cần hỗ trợ, một sự cố hàng loạt tạo thêm bao nhiêu lượt, và đối tác thuê ngoài rẻ hay đắt khi tính tới lúc vấn đề xong. Nhóm này do MDA bổ sung.

## Cây chỉ số nhóm I: Kênh, dự báo và năng lực phục vụ

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Lượt vượt năng lực [trong ngày]
  - Khối lượng thực tế
    - Phần đã dự báo [PT 40]
    - (+) Phát sinh từ sự cố [PT 42]
    - (+) Phát sinh do đổi kênh [PT 39]
  - (−) Năng lực phục vụ
    - Số người trực [PT 31, 43]
    - (×) Lượt mỗi người [PT 41]

Yếu tố bao quanh: Chất lượng đối tác [PT 43]; Đánh giá công bằng [PT 41].

### Đọc cây chỉ số này thế nào

Gốc của cây là **số lượt vượt năng lực trong ngày**, tức phần khách phải chờ lâu, bỏ cuộc hoặc dồn sang ngày sau. Nó bằng **khối lượng thực tế trừ năng lực phục vụ**. Khối lượng thực tế gồm ba phần cộng lại: phần đã dự báo (PT 40), phần phát sinh từ sự cố (PT 42) và phần khách phải đổi kênh rồi liên hệ lại (PT 39). Năng lực phục vụ bằng số người trực, gồm nhân viên nội bộ và đối tác (PT 43), nhân với số lượt mỗi người xử lý được (PT 41). Hai yếu tố bao quanh là chất lượng của đối tác và độ công bằng khi đánh giá nhân viên: chúng không đổi con số của một ngày, nhưng quyết định năng lực của những tháng sau.

**Ví dụ truy vết (minh họa).** Ngày cao điểm khuyến mãi, Công ty Bán lẻ Minh Họa nhận 6.300 lượt trong khi năng lực khoảng 4.090 lượt, tức vượt khoảng 2.210 lượt. Đi xuống cây, dự báo là 4.400 lượt, nên riêng phần dự báo đã vượt năng lực 310 lượt. 1.900 lượt còn lại nằm ngoài dự báo: 1.150 lượt do lỗi thanh toán kéo dài ba giờ và 750 lượt do khách chờ chat quá lâu rồi gọi hotline. Kết luận: tuyển thêm người cho ngày cao điểm chỉ giải quyết phần nhỏ; phần lớn cần xử lý bằng thông báo sự cố sớm và giữ khách ở lại kênh chat.

## PT 39. Cơ cấu kênh và chuyển kênh (Channel Mix and Channel Switching)

**Câu hỏi kinh doanh:** Khách bắt đầu ở kênh nào, và bao nhiêu vấn đề phải đổi kênh mới xong?
**Ai dùng:** Giám đốc chăm sóc khách hàng, quản lý kênh, sản phẩm số.

### Mục tiêu phân tích

Xác định khách bắt đầu ở kênh nào, bao nhiêu vấn đề phải đổi kênh mới xong, và khách có phải kể lại từ đầu khi đổi kênh hay không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Mọi lượt liên hệ có mã vấn đề, kênh, thời điểm | Theo lượt | CRM, tổng đài, chat |
| Phiên web, ứng dụng, AI agent trước lượt liên hệ | Theo phiên | Web, ứng dụng, AI agent |
| Câu hỏi "có phải kể lại vấn đề không" | Theo phản hồi | Khảo sát sau tương tác |
| Giờ mở và năng lực của từng kênh | Theo kênh, khung giờ | Xếp ca |

### Cách tính

```
Tỷ trọng kênh khởi đầu (%) = Số vấn đề bắt đầu ở kênh / Tổng số vấn đề × 100
Tỷ lệ đổi kênh (%) = Số vấn đề có từ hai kênh trở lên / Tổng số vấn đề × 100
Tỷ lệ phải kể lại (%) = Số khách trả lời phải kể lại / Số khách đổi kênh có trả lời × 100
```

Gộp các lượt liên hệ theo vấn đề (PT 28), xếp theo thời gian rồi ghi lại kênh đầu và kênh kết thúc. Dựng bảng kênh đầu, kênh cuối để thấy luồng chuyển lớn nhất, và tách đổi kênh do khách tự chọn với đổi kênh do kênh đầu không xử lý được.

### Lưu ý khi phân tích

- **Tương tác không gắn được mã khách** (PT 15) làm tỷ lệ đổi kênh thấp hơn thực tế, nhất là ở mạng xã hội.
- **Không phải lần đổi kênh nào cũng xấu**: gửi ảnh qua chat khi đang gọi điện có thể giúp xử lý nhanh hơn.
- **Tỷ trọng kênh phản ánh cả cách doanh nghiệp đặt nút liên hệ**, chưa chắc là kênh khách thích.

### Định dạng kết quả đầu ra

Thanh ngang tỷ lệ đổi kênh theo kênh khởi đầu, có đường bình quân, kèm bảng luồng chuyển từ kênh đầu tới kênh cuối và tỷ lệ phải kể lại.

Tiêu đề biểu đồ mẫu (số giả định): "Gần một nửa vấn đề bắt đầu ở mạng xã hội phải đổi sang kênh khác".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định):

| Kênh khởi đầu | Số vấn đề | Tỷ trọng | Tỷ lệ đổi kênh | Vấn đề đổi kênh |
|---|---|---|---|---|
| Hotline | 352.000 | 44,0% | 12% | 42.240 |
| Chat | 276.000 | 34,5% | 24% | 66.240 |
| Email | 64.000 | 8,0% | 31% | 19.840 |
| Mạng xã hội | 60.000 | 7,5% | 46% | 27.600 |
| Tại quầy | 48.000 | 6,0% | 6% | 2.880 |
| **Tổng** | **800.000** | **100%** | **19,9%** | **158.800** |

Mạng xã hội có tỷ lệ đổi kênh cao nhất, nhưng chat tạo ra nhiều vấn đề đổi kênh nhất. 158.800 vấn đề này chiếm 62% của 256.000 vấn đề không xong ngay lần đầu (PT 29), nên đổi kênh là dấu hiệu dễ quan sát nhất của liên hệ lặp. Mỗi vấn đề đổi kênh tốn thêm ít nhất một lượt, tương đương 3,81 tỷ đồng chi phí biến đổi mỗi năm. 71% khách đổi kênh nói phải kể lại từ đầu, nghĩa là nội dung đã trao đổi không đi theo khách.

### Tham chiếu và bối cảnh Việt Nam

- Zalo có 81,3 triệu người dùng hằng tháng vào tháng 6/2026,[5] nên nhắn tin thường là kênh đầu tiên khách tìm tới.
- LPBank cho biết trợ lý AI của ngân hàng hoạt động trên 5 kênh gồm hotline, website, fanpage, Zalo và email.[15]
- Trong khảo sát người tiêu dùng châu Á của Genesys và Twimbit, 59% khó chịu khi phải lặp lại thông tin;[46] khảo sát này không gồm Việt Nam. Chưa có số liệu công khai về tỷ lệ đổi kênh tại Việt Nam.

### Bổ sung kỹ thuật 2027

Coi phiên web, ứng dụng và AI agent là một kênh trong chuỗi, để thấy cả khách đã thử tự làm trước khi gọi. Dùng phân tích chuỗi sự kiện để tìm các đường đi dài nhất, rồi đọc tay 50 trường hợp của mỗi đường đi.

### Hành động cải thiện chỉ số

1. Chuyển kèm toàn bộ nội dung đã trao đổi khi khách đổi kênh, kể cả từ AI agent.
2. Cho nhân viên chat quyền xử lý ngang nhân viên hotline với năm chủ đề nhiều lượt nhất.
3. Ghi rõ ở mỗi kênh việc nào xử lý được và mất bao lâu.
4. Báo cáo tỷ lệ đổi kênh cùng tỷ lệ giải quyết ngay lần đầu mỗi tháng.

## PT 40. Dự báo khối lượng và độ chính xác dự báo (Contact Forecasting and Forecast Accuracy)

**Câu hỏi kinh doanh:** Khối lượng tuần tới là bao nhiêu, và dự báo đang sai ở loại ngày nào?
**Ai dùng:** Hoạch định nhân lực, quản lý vận hành, marketing.

### Mục tiêu phân tích

Dự báo số lượt liên hệ theo ngày và khung giờ, đo dự báo sai bao nhiêu và sai về phía nào, để xếp ca và chuẩn bị cho ngày cao điểm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lượt liên hệ đến, gồm cả lượt bỏ cuộc | Theo khung 30 phút, kênh | Tổng đài, chat |
| Số đơn hàng thực tế và kế hoạch | Theo ngày | Đơn hàng |
| Lịch khuyến mãi, lễ Tết, sự cố, thay đổi chính sách | Theo ngày | Marketing, tài liệu chính sách |
| Bản dự báo đã chốt tại thời điểm xếp ca | Theo phiên bản | Xếp ca |

### Cách tính

```
Sai số tuyệt đối có trọng số WAPE (%) = Tổng |Thực tế − Dự báo| / Tổng thực tế × 100
Độ lệch (%) = Tổng (Thực tế − Dự báo) / Tổng thực tế × 100
```

WAPE (Weighted Absolute Percentage Error) cho biết dự báo sai bao nhiêu, còn độ lệch cho biết sai về phía nào: số dương nghĩa là dự báo thấp hơn thực tế. Bắt đầu bằng mô hình đơn giản lấy số đơn hàng nhân số lượt liên hệ trên mỗi đơn (PT 28), cộng hệ số theo thứ trong tuần. Mô hình phức tạp hơn chỉ đáng dùng khi sai số thấp hơn rõ rệt so với mô hình này.

### Lưu ý khi phân tích

- **Đo sai số theo cả ngày** che lấp khung giờ sai nhiều, vì giờ dự báo cao và giờ dự báo thấp bù trừ nhau; nên đo theo khung 15 hoặc 30 phút.[49]
- **Dùng lượt đến thay cho lượt được trả lời**: khi quá tải, lượt được trả lời thấp hơn nhu cầu thật.[49]
- **So với bản dự báo đã chốt lúc xếp ca**, không so với bản được sửa sau khi biết kết quả.

### Định dạng kết quả đầu ra

Biểu đồ đường so lượt thực tế với lượt dự báo theo ngày, tô vùng khuyến mãi, kèm bảng sai số theo kênh, theo ngày thường và ngày cao điểm.

Tiêu đề biểu đồ mẫu (số giả định): "Dự báo sát ngày thường nhưng thấp hơn thực tế ở cả bốn ngày khuyến mãi".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định, 14 ngày quanh một đợt khuyến mãi): dự báo 49.950 lượt, thực tế 55.970 lượt. WAPE cả kỳ là 11,1%, độ lệch +10,8%. Tách ra, 10 ngày thường chỉ sai 2,6%, còn 4 ngày khuyến mãi sai 24,8% và cả 4 ngày đều dự báo thấp hơn thực tế, thiếu tổng cộng 5.300 lượt.

Con số chung 11,1% không mô tả đúng ngày nào. Mô hình đã đủ tốt cho ngày thường, nên phần cần sửa là ngày khuyến mãi: dự báo đang tính theo số đơn nhưng chưa tính phần câu hỏi tăng thêm về mã giảm giá và giao chậm. Vì cả bốn ngày đều lệch cùng một phía, có thể sửa bằng một hệ số cho loại ngày này, không cần đổi mô hình.

### Tham chiếu và bối cảnh Việt Nam

- Call Centre Helper lưu ý khung đo không nên ngắn hơn hai lần thời gian xử lý bình quân.[49] Với thời gian xử lý hotline 6,8 phút trong ví dụ minh họa, khung 15 phút vẫn dùng được.
- Trung tâm chăm sóc khách hàng của Tổng công ty Điện lực miền Bắc tiếp nhận số yêu cầu tăng gần 20% trong năm 2025,[13] một mức tăng mà dự báo chỉ dựa trên năm trước sẽ bỏ lỡ.
- Chưa có số liệu công khai về độ chính xác dự báo của tổng đài Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng mô hình chuỗi thời gian có biến ngoại sinh (số đơn, lịch khuyến mãi, lịch nghỉ Tết âm lịch) và trả về khoảng dự báo thay vì một con số. Lịch âm làm Tết rơi vào ngày dương khác nhau mỗi năm, nên cần căn dữ liệu theo số ngày trước và sau Tết.

### Hành động cải thiện chỉ số

1. Đưa lịch khuyến mãi và số đơn kế hoạch vào dự báo, chốt với marketing trước 14 ngày.
2. Tạo hệ số riêng cho ngày khuyến mãi, ngày lễ và ngày có thay đổi chính sách.
3. Chuẩn bị phương án cho mức cao của khoảng dự báo: ca dự phòng, đối tác, tin nhắn tự phục vụ.
4. Rà soát sai số hằng tuần cùng người xếp ca và ghi lại lý do lệch.

## PT 41. Hiệu suất nhân viên và đội nhóm (Agent and Team Performance)

**Câu hỏi kinh doanh:** Nhân viên nào thật sự khác bình quân, sau khi tính tới may rủi và độ khó của việc được giao?
**Ai dùng:** Trưởng nhóm, đào tạo, nhân sự.

### Mục tiêu phân tích

Phân biệt chênh lệch hiệu suất thật giữa các nhân viên với biến động ngẫu nhiên và với độ khó của việc được giao, để hỗ trợ đúng người và đánh giá công bằng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Vấn đề đã xử lý, chủ đề, kết quả giải quyết | Theo nhân viên | CRM |
| Mức hài lòng và số phản hồi | Theo nhân viên, tháng | Khảo sát sau tương tác |
| Lịch ca và thời gian trực thực tế, giờ làm thêm | Theo nhân viên, ngày | Xếp ca, chấm công |
| Điểm chất lượng, thâm niên | Theo nhân viên | Chấm chất lượng, nhân sự |

### Cách tính

```
Tỷ lệ giải quyết kỳ vọng (%) = Tổng (Tỷ trọng chủ đề nhân viên nhận × Tỷ lệ giải quyết chung của chủ đề đó)
Điểm hiệu chỉnh = Tỷ lệ giải quyết thực tế − Tỷ lệ giải quyết kỳ vọng
Khoảng tin cậy 95% = p ± 1,96 × √(p × (1 − p) / n)
Tỷ lệ tuân thủ lịch (%) = Thời gian trực đúng lịch / Thời gian theo lịch × 100
```

Trong công thức khoảng tin cậy, p là tỷ lệ đo được và n là số phản hồi. Tính điểm hiệu chỉnh trước khi so sánh, vì người nhận nhiều việc đổi trả luôn có tỷ lệ giải quyết thấp hơn người nhận câu hỏi về đơn hàng. Chỉ kết luận một nhân viên khác bình quân khi khoảng tin cậy không chứa mức bình quân.

### Lưu ý khi phân tích

- **Số phản hồi mỗi tháng của một người rất ít**, nên bảng xếp hạng tháng chủ yếu phản ánh may rủi.
- **Gộp nhiều chỉ số thành một điểm** che mất việc cần huấn luyện; nên giữ từng chỉ số riêng.
- **Dữ liệu cá nhân của nhân viên** cần được thông báo mục đích và giới hạn người xem.

### Định dạng kết quả đầu ra

Biểu đồ khoảng tin cậy của mức hài lòng theo từng nhân viên trong một nhóm, có đường bình quân, kèm bảng tỷ lệ giải quyết thực tế, kỳ vọng và điểm hiệu chỉnh.

Tiêu đề biểu đồ mẫu (số giả định): "Chỉ 2 trên 10 nhân viên thật sự khác mức bình quân".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): một nhóm 10 nhân viên, mỗi người có 50 phản hồi trong tháng. Mức hài lòng trải từ 58% tới 88%, bình quân toàn bộ phận 76%. Khoảng tin cậy của người cao nhất là 79,0-97,0% và của người thấp nhất là 44,3-71,7%, nên chỉ hai người này khác bình quân; tám người còn lại chưa đủ dữ liệu để phân biệt.

Chênh lệch 30 điểm trông rất lớn nhưng phần nhiều nằm trong biên độ ngẫu nhiên. Về độ khó của việc: một nhân viên nhận nửa số vấn đề là đổi trả (tỷ lệ giải quyết chung 44%) và nửa còn lại là tình trạng đơn (80%) có mức kỳ vọng 62%. Người này đạt 64%, thấp hơn bình quân 68% của bộ phận nhưng vượt kỳ vọng 2 điểm. Nếu xếp hạng theo số thô, người làm việc khó sẽ bị phạt. Tỷ lệ tuân thủ lịch của nhóm là 88%.

### Tham chiếu và bối cảnh Việt Nam

- Theo thông cáo về một khảo sát của Gartner, 85% lãnh đạo dịch vụ và hỗ trợ đang mở rộng trách nhiệm của nhân viên,[43] nên công việc giữa các nhân viên ngày càng khác nhau và cần hiệu chỉnh trước khi so sánh.
- Trong đối chuẩn của SQM Group, nhân viên chỉ là nguồn gốc lỗi ở 38% số cuộc gọi không giải quyết được ngay lần đầu, còn tổ chức chiếm 49%.[36] Số Bắc Mỹ năm 2022.
- Chưa có số liệu công khai về phân bố hiệu suất của nhân viên tổng đài Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng mô hình phân cấp để kéo các ước tính có ít phản hồi về gần mức chung, giúp bảng so sánh ổn định hơn. Khi AI gợi ý câu trả lời, ghi lại nhân viên có dùng gợi ý hay không, để không nhầm chất lượng của công cụ với năng lực của người.

### Hành động cải thiện chỉ số

1. Bỏ xếp hạng cá nhân theo tháng, chuyển sang xem xu hướng ba tháng kèm khoảng tin cậy.
2. Hiệu chỉnh theo cơ cấu chủ đề trước khi dùng số liệu để thưởng.
3. Mời người có kết quả vượt kỳ vọng rõ rệt chia sẻ cách làm, và kèm cặp riêng người thấp hơn rõ rệt.
4. Dùng số liệu để chọn nội dung huấn luyện trước, đánh giá sau.

## PT 42. Sự cố hàng loạt và phục vụ chủ động (Incident Surge and Proactive Service)

**Câu hỏi kinh doanh:** Một sự cố hàng loạt tạo thêm bao nhiêu lượt liên hệ, và báo khách sớm giảm được bao nhiêu?
**Ai dùng:** Vận hành, công nghệ thông tin, truyền thông.

### Mục tiêu phân tích

Đo một sự cố ảnh hưởng nhiều khách tạo thêm bao nhiêu lượt liên hệ, báo sớm giảm được bao nhiêu, và sự cố nào đang lặp lại vì chưa sửa nguyên nhân gốc.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Nhật ký sự cố: bắt đầu, phát hiện, kết thúc, nguyên nhân | Theo sự cố | Hệ thống theo dõi công việc |
| Khách và đơn hàng bị ảnh hưởng | Theo đơn | Đơn hàng |
| Thời điểm gửi thông báo và nội dung | Theo sự cố, kênh | Marketing |
| Lượt liên hệ quanh thời điểm sự cố | Theo giờ, chủ đề | Tổng đài, chat |

### Cách tính

```
Lượt phát sinh do sự cố = Lượt thực tế trong thời gian ảnh hưởng − Lượt nền cùng khung giờ
Lượt phát sinh trên 100 đơn bị ảnh hưởng = Lượt phát sinh / Số đơn bị ảnh hưởng × 100
Tỷ lệ sự cố lặp nguyên nhân (%) = Số sự cố trùng nguyên nhân gốc đã biết / Tổng số sự cố × 100
```

Đo ba khoảng thời gian: từ lúc xảy ra tới lúc phát hiện, từ lúc phát hiện tới lúc báo khách, và từ lúc báo khách tới lúc khắc phục. So các sự cố có quy mô tương đương theo số lượt phát sinh trên 100 đơn bị ảnh hưởng, không so theo số lượt tuyệt đối.

### Lưu ý khi phân tích

- **Mỗi sự cố một khác**; so hai sự cố chỉ là gợi ý, cần nhiều sự cố mới kết luận được.
- **Thông báo thiếu thông tin tạo thêm lượt liên hệ**: cần nói rõ ai bị ảnh hưởng, khi nào xong và khách phải làm gì.
- **Lượt nền** phải lấy theo cùng thứ trong tuần và cùng giờ.

### Định dạng kết quả đầu ra

Biểu đồ đường số lượt liên hệ theo giờ kể từ lúc sự cố bắt đầu, so sự cố báo muộn với sự cố báo sớm, kèm bảng sự cố trong năm theo nguyên nhân gốc.

Tiêu đề biểu đồ mẫu (số giả định): "Sự cố được báo sớm có đỉnh liên hệ bằng một nửa sự cố báo muộn".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): hai lần lỗi thanh toán có quy mô gần nhau. Lần thứ nhất ảnh hưởng 9.200 đơn, khách được báo sau 4 giờ, phát sinh 3.510 lượt, tức 38,2 lượt trên 100 đơn. Lần thứ hai ảnh hưởng 8.900 đơn, khách được báo trong 30 phút, phát sinh 950 lượt, tức 10,7 lượt trên 100 đơn. Cả năm có 11 sự cố, tạo ra 38.600 lượt (3,2% tổng số lượt) và khoảng 926 triệu đồng chi phí biến đổi; 5 sự cố lặp lại nguyên nhân đã biết.

Lần báo sớm có số lượt phát sinh trên mỗi đơn thấp hơn khoảng 72%. Hai sự cố chưa đủ để khẳng định quan hệ nhân quả, nhưng chi phí của một tin nhắn rất nhỏ so với hàng nghìn lượt liên hệ, nên đáng áp dụng ngay và tiếp tục đo. 5 trên 11 sự cố lặp nguyên nhân cho thấy doanh nghiệp đang xử lý hậu quả nhiều hơn sửa gốc.

### Tham chiếu và bối cảnh Việt Nam

- Trong một khảo sát của Gartner với hơn 6.000 khách hàng, công bố năm 2020, chỉ 13% cho biết từng được doanh nghiệp chủ động phục vụ.[50]
- Một khảo sát khác của Gartner với hơn 4.800 khách hàng cuối năm 2021 cho thấy khoảng hai phần ba vẫn liên hệ lại sau khi nhận thông báo chủ động.[51] Cả hai khảo sát không đại diện cho Việt Nam.
- Chưa có số liệu công khai về lượt liên hệ phát sinh do sự cố của doanh nghiệp Việt Nam.

### Bổ sung kỹ thuật 2027

Phát hiện bất thường trên số lượt liên hệ theo chủ đề mỗi 15 phút, vì khách thường báo lỗi trước hệ thống giám sát. Cho AI agent đọc bảng trạng thái sự cố để trả lời đồng nhất trên mọi kênh trong lúc sự cố đang diễn ra.

### Hành động cải thiện chỉ số

1. Đặt mục tiêu báo khách trong 30 phút kể từ khi phát hiện, dùng mẫu tin soạn sẵn.
2. Đưa lời nhắn sự cố vào lời chào hotline, chatbot và trang trợ giúp cùng lúc.
3. Họp nguyên nhân gốc trong 5 ngày sau mỗi sự cố, giao người sửa và hạn hoàn thành.
4. Theo dõi riêng nhóm nguyên nhân lặp lại và báo cáo số lượt liên hệ mà mỗi nguyên nhân gây ra.

## PT 43. Đối tác thuê ngoài (Outsourcing Partner Performance)

**Câu hỏi kinh doanh:** Đối tác thuê ngoài rẻ hay đắt khi tính tới lúc vấn đề được giải quyết xong?
**Ai dùng:** Giám đốc chăm sóc khách hàng, tài chính, mua sắm.

### Mục tiêu phân tích

So sánh đội nội bộ với đối tác thuê ngoài trên cùng định nghĩa chỉ số, tính chi phí thật cho mỗi vấn đề được xử lý, và quyết định nên giao việc gì cho ai.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lượt và vấn đề theo đơn vị xử lý, chủ đề | Theo lượt | CRM, tổng đài |
| Hóa đơn, đơn giá, khoản phạt và thưởng | Theo tháng, đối tác | Kế toán |
| Mức hài lòng, điểm chất lượng do doanh nghiệp tự chấm | Theo lượt | Khảo sát, chấm chất lượng |
| Hợp đồng, cam kết mức dịch vụ, điều khoản dữ liệu | Theo đối tác | Tài liệu, hồ sơ pháp chế |

### Cách tính

```
Chi phí đầy đủ mỗi lượt = (Phí trả đối tác + Chi phí quản lý, đào tạo, công cụ) / Số lượt đối tác xử lý
Chi phí mỗi vấn đề = Tổng chi phí của đơn vị / Số vấn đề của đơn vị
Lượt trên mỗi vấn đề = Số lượt của đơn vị / Số vấn đề của đơn vị
```

Lấy dữ liệu từ hệ thống của doanh nghiệp, không dùng báo cáo do đối tác tự tính. So theo cùng chủ đề, hoặc hiệu chỉnh theo cơ cấu chủ đề như PT 41, vì đối tác thường nhận nhóm việc khác đội nội bộ.

### Lưu ý khi phân tích

- **Đơn giá theo lượt** khiến đối tác không có lý do để giảm liên hệ lại.
- **Chi phí quản lý đối tác** hay bị bỏ khỏi phép so sánh, làm thuê ngoài trông rẻ hơn thực tế.
- **Đối tác tự chấm chất lượng** thường cho điểm cao hơn; cần mẫu chấm chéo.

### Định dạng kết quả đầu ra

Bản đồ nhiệt so ba đơn vị trên năm chỉ số, kèm bảng chi phí đầy đủ và danh sách chủ đề nên giữ lại, nên giao ra ngoài.

Tiêu đề biểu đồ mẫu (số giả định): "Đối tác 2 rẻ nhất theo lượt nhưng không rẻ nhất theo vấn đề".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định; 150 nhân viên tuyến đầu gồm cả người của hai đối tác):

| Đơn vị | Số lượt | Số vấn đề | Giải quyết ngay lần đầu | Chi phí mỗi lượt (đồng) | Chi phí mỗi vấn đề (đồng) |
|---|---|---|---|---|---|
| Đội nội bộ | 720.000 | 500.000 | 71,8% | 48.000 | 69.120 |
| Đối tác 1 | 300.000 | 195.000 | 65,5% | 42.000 | 64.600 |
| Đối tác 2 | 180.000 | 105.000 | 54,3% | 38.000 | 65.100 |
| **Tổng** | **1.200.000** | **800.000** | **68,0%** | **45.000** | **67.500** |

Nhìn theo lượt, đối tác 2 rẻ hơn đội nội bộ 21%. Nhìn theo vấn đề, khoảng cách chỉ còn 6% vì khách của đối tác 2 phải liên hệ 1,71 lượt mỗi vấn đề, so với 1,44 lượt của đội nội bộ. Đối tác 1 mới có chi phí mỗi vấn đề thấp nhất. Tính thêm khách rời bỏ (PT 26), lợi thế giá của đối tác 2 có thể không còn.

### Tham chiếu và bối cảnh Việt Nam

- Luật Bảo vệ dữ liệu cá nhân và Nghị định 356/2025/NĐ-CP áp dụng từ 1/1/2026,[25] nên hợp đồng với đối tác xử lý dữ liệu khách cần quy định rõ mục đích, phạm vi và trách nhiệm.
- COPC công bố bộ chuẩn COPC CX Standard Release 8.0 trong năm 2026,[44] có thể tham khảo khi đặt yêu cầu quản trị cho đơn vị vận hành.
- Chưa có số liệu công khai về đơn giá và chất lượng dịch vụ tổng đài thuê ngoài tại Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng một mô hình AI chấm chất lượng chung cho cả đội nội bộ và đối tác, có hiệu chuẩn định kỳ, để loại khác biệt giữa người chấm.

### Hành động cải thiện chỉ số

1. Trả tiền theo vấn đề được giải quyết, hoặc thưởng phạt theo tỷ lệ liên hệ lại.
2. Giữ khiếu nại, đổi trả phức tạp ở đội nội bộ tới khi đối tác đạt cùng mức giải quyết.
3. Cho đối tác dùng chung kho tri thức và nhận thông báo thay đổi cùng lúc.
4. Rà soát quyền truy cập dữ liệu khách của đối tác mỗi quý.
