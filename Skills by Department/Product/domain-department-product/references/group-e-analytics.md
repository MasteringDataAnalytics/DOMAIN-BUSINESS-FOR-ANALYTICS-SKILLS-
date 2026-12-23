# Nhóm E. Phân tích sản phẩm

**Câu hỏi cốt lõi:** Phản hồi, dữ liệu và thử nghiệm có thật sự thay đổi quyết định không?

Ba phân tích trong nhóm này trả lời câu hỏi: ý kiến khách hàng có được thu thập, phân tích và phản hồi lại không, dữ liệu hành vi có đủ tin cậy và có tham gia vào quyết định không, và thử nghiệm có được thiết kế, đọc và dùng đúng cách không. Đây là nhóm khép vòng: những gì học được ở đây quay lại thành đầu vào cho khâu khám phá ở nhóm A.

**Trong file này** (đọc riêng một mục: `awk '/^## PT 20\./{f=1;print;next} /^## /{f=0} f' FILE`)

- PT 20. Phản hồi khách hàng (Customer Feedback Analysis)
- PT 21. Năng lực dữ liệu sản phẩm (Product Data Analytics Analysis)
- PT 22. Thử nghiệm và lặp cải tiến (Testing and Iteration Analysis)

## Cây chỉ số nhóm E

```
Người dùng hoạt động (cuối kỳ, PT 21)
├─ [ ] Giữ lại từ kỳ trước
│  ├─ [ ] Người dùng đầu kỳ
│  └─ [×] Tỷ lệ giữ chân (PT 20, 21)
├─ [+] Người dùng mới được kích hoạt
│  ├─ [ ] Người dùng mới
│  └─ [×] Tỷ lệ kích hoạt (PT 21, 22)
└─ [+] Người dùng quay lại (PT 21)
```

Yếu tố bao quanh, không nằm trong công thức: Phản hồi khách hàng (PT 20); Chất lượng dữ liệu (PT 21); Tốc độ thử nghiệm (PT 22).

Gốc của cây là **số người dùng hoạt động cuối kỳ**, bằng tổng của ba nhánh: người dùng **giữ lại từ kỳ trước**, người dùng **mới được kích hoạt** và người dùng cũ **quay lại**. Nhánh thứ nhất bằng số người dùng đầu kỳ × tỷ lệ giữ chân, chịu tác động của việc xử lý phản hồi (PT 20) và chất lượng sản phẩm. Nhánh thứ hai bằng số người dùng mới × tỷ lệ kích hoạt, là nơi các thử nghiệm ở luồng đầu vào tác động (PT 22, 26). Cách tách này cho thấy một con số tổng đứng yên có thể che hai dòng chảy ngược chiều. Mọi nhánh chỉ đáng tin khi dữ liệu sự kiện được ghi đúng (PT 21).

**Ví dụ truy vết (minh họa).** Ứng dụng của Minh Họa có 1.000.000 người dùng hoạt động đầu tháng và 950.000 cuối tháng, giảm 50.000 dù số người dùng mới vẫn là 300.000. Tháng trước, tỷ lệ giữ chân là 82% (820.000 người), tỷ lệ kích hoạt 45% (135.000 người) và 45.000 người quay lại, cộng đúng 1.000.000. Tháng này, giữ chân còn 78% (780.000), kích hoạt còn 40% (120.000), quay lại 50.000. Phần giảm đến từ giữ chân (âm 40.000) và kích hoạt (âm 15.000), bù một phần bởi người quay lại (cộng 5.000). Kết luận: tăng ngân sách quảng cáo sẽ không giải quyết được vấn đề; cần xem cohort nào đang rời đi (PT 21) và họ đã phản hồi điều gì (PT 20).

## PT 20. Phản hồi khách hàng (Customer Feedback Analysis)

### Mục tiêu phân tích

Đánh giá doanh nghiệp thu thập, phân tích, sử dụng và phản hồi lại ý kiến khách hàng hiệu quả tới đâu, và ý kiến đó có thật sự làm sản phẩm thay đổi hay không. Kết quả xếp hạng các chủ đề phản hồi theo cả tần suất lẫn doanh thu bị ảnh hưởng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Phản hồi từ mọi kênh trong 6-12 tháng | Theo phản hồi, kênh | Hỗ trợ khách hàng, khảo sát |
| Đánh giá công khai, mạng xã hội | Theo bài | Nguồn bên ngoài |
| Phân khúc và doanh thu của khách hàng gửi phản hồi | Theo khách hàng | CRM, tính cước |
| Thay đổi sản phẩm có nguồn gốc từ phản hồi | Theo hạng mục | Backlog, roadmap |
| Hồ sơ trả lời khách hàng | Theo phản hồi | Hỗ trợ khách hàng |

### Cách tính

- `Tỷ lệ phản hồi khảo sát (%) = Số khảo sát hoàn thành / Số khảo sát đã gửi × 100`
- `Doanh thu bị ảnh hưởng = Tổng doanh thu của các khách hàng nêu chủ đề đó`
- `Tỷ lệ chủ đề được xử lý (%) = Số chủ đề ưu tiên cao đã có thay đổi sản phẩm / Tổng số chủ đề ưu tiên cao × 100`
- `Tỷ lệ khép vòng (%) = Số phản hồi được trả lời kèm kết quả xử lý / Tổng số phản hồi cần trả lời × 100`

Lập bản đồ kênh phản hồi với khối lượng, chủ sở hữu và phân khúc mà kênh đó đại diện. Lấy mẫu ngẫu nhiên từ các kênh, mã hóa thành chủ đề, cho hai người mã hóa độc lập một phần mẫu để kiểm tra độ nhất quán. Xếp hạng chủ đề theo tần suất và theo doanh thu bị ảnh hưởng, rồi theo dấu năm phản hồi cụ thể từ đầu tới cuối.

### Lưu ý khi phân tích

- **Người trả lời lệch so với cơ cấu khách hàng** làm kết quả mất giá trị, kể cả khi tỷ lệ phản hồi cao.
- **Khách hàng đã rời đi** hiếm khi có mặt trong dữ liệu phản hồi; cần nguồn riêng.
- **Khách hàng mô tả tốt vấn đề**, chưa chắc mô tả đúng giải pháp; truy về nhu cầu đằng sau yêu cầu tính năng.
- **Khảo sát cỡ mẫu nhỏ có biên sai số lớn**: với 50 người trả lời và kết quả 40%, biên sai số khoảng 13 điểm phần trăm.[34]

### Định dạng kết quả đầu ra

Hai khung đặt cạnh nhau: xếp hạng chủ đề theo số lượt nhắc và theo doanh thu bị ảnh hưởng. Kèm bản đồ kênh phản hồi, bảng chủ đề (mức ưu tiên, trạng thái, chủ trì) và trích dẫn ngắn đã ẩn danh.

### Cách diễn giải kết quả

**Ví dụ minh họa** (phần mềm bán hàng của Minh Họa, số giả định): trong sáu tháng, "giao diện báo cáo" được nhắc 210 lượt nhưng chỉ gắn với 0,9 tỷ đồng doanh thu thuê bao; "hóa đơn điện tử" được nhắc 45 lượt nhưng gắn với 6,8 tỷ đồng, vì người nêu là các chuỗi cửa hàng lớn. Khảo sát gửi 6.000 khách hàng, 420 người trả lời, tức 7%. Trong 8 chủ đề ưu tiên cao, 3 chủ đề đã có thay đổi sản phẩm (37,5%). Tỷ lệ khép vòng là 25%.

Xếp theo tần suất và theo doanh thu cho hai thứ tự ngược nhau; cần trình bày cả hai để lãnh đạo chọn có ý thức. Nếu chỉ nhìn số lượt nhắc, đội sẽ làm lại giao diện báo cáo trong khi rủi ro mất khách hàng lớn nằm ở hóa đơn điện tử. Tỷ lệ khép vòng 25% giải thích vì sao số ý tưởng từ chăm sóc khách hàng ở PT 03 hầu như không được chọn: vòng phản hồi đứt ở cả hai chiều.

### Tham chiếu và bối cảnh Việt Nam

- Chưa tìm thấy số liệu công khai về tỷ lệ khép vòng phản hồi hay tỷ lệ phản hồi khảo sát của doanh nghiệp tại Việt Nam.
- Kênh phản hồi tại Việt Nam trải rộng trên các nền tảng nhắn tin và mạng xã hội: Zalo có 82,6 triệu người dùng thường xuyên hằng tháng,[17] nên phần lớn ý kiến khách hàng không đi qua biểu mẫu chính thức.
- Câu hỏi về mức thất vọng nếu không còn sản phẩm, thường gọi là phép thử Sean Ellis với ngưỡng 40%, chưa có nghiên cứu bình duyệt nào kiểm chứng theo rà soát của MeasuringU;[34] nên dùng như một tín hiệu, không dùng làm tiêu chí đạt hoặc trượt.

### Bổ sung kỹ thuật 2027

Dùng mô hình ngôn ngữ lớn để phân loại sơ bộ phản hồi từ mọi kênh theo một bộ chủ đề thống nhất, và đo độ chính xác bằng mẫu ngẫu nhiên do người kiểm tra hằng tháng. Bổ sung điểm nỗ lực của khách hàng sau mỗi lần hỗ trợ và phân tích thắng, thua đơn hàng để nghe được cả người chưa mua lẫn người đã rời đi.

### Hành động cải thiện chỉ số

1. Gom mọi kênh về một nơi với một bộ phân loại chủ đề thống nhất.
2. Đưa các chủ đề đứng đầu vào buổi ưu tiên hằng tháng cùng số doanh thu bị ảnh hưởng.
3. Cam kết thời hạn trả lời và thông báo cho người góp ý khi vấn đề được xử lý.
4. Phỏng vấn khách hàng đã rời đi theo lịch cố định.
5. Lập nhóm khách hàng đồng hành theo từng phân khúc để thử sớm ý tưởng mới.

### Mức trưởng thành

- Mức 1, sơ khai: Phản hồi nằm ở từng kênh.
- Mức 4, tối ưu: Một bộ chủ đề chung, gắn doanh thu, trả lời lại người góp ý.

## PT 21. Năng lực dữ liệu sản phẩm (Product Data Analytics Analysis)

### Mục tiêu phân tích

Đánh giá năng lực thu thập, quản lý, phân tích và sử dụng dữ liệu của tổ chức sản phẩm, cùng mức độ dữ liệu thật sự tham gia vào quyết định. Kết quả cho biết người dùng mới có ở lại không và các cohort gần đây tốt lên hay xấu đi.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Sự kiện sử dụng | Theo người dùng, sự kiện, thời điểm | Phân tích sản phẩm |
| Kế hoạch đo lường sự kiện, từ điển dữ liệu | Theo sự kiện | Tài liệu, kho dữ liệu |
| Người dùng mới, ngày bắt đầu, kênh | Theo người dùng | Phân tích sản phẩm, CRM |
| Khách hàng trả tiền, hủy | Theo khách hàng, tháng | Tính cước thuê bao |
| Nhật ký quyết định sản phẩm | Theo quyết định | Biên bản |
| Quyền truy cập, sự đồng ý của người dùng | Theo bảng dữ liệu | Pháp chế, tuân thủ |

### Cách tính

- `Tỷ lệ kích hoạt (%) = Số người dùng mới đạt mốc giá trị đầu tiên / Tổng số người dùng mới × 100`
- `Tỷ lệ giữ chân ngày N (%) = Số người dùng của cohort còn hoạt động ở ngày N / Tổng số người dùng của cohort × 100`
- `Độ gắn bó (%) = Người dùng hoạt động hằng ngày, DAU (Daily Active Users) / Người dùng hoạt động hằng tháng, MAU × 100`
- `Người dùng cuối kỳ = Giữ lại + Mới được kích hoạt + Quay lại`
- `Độ phủ đo lường (%) = Số hành vi quan trọng đang được ghi nhận đúng / Tổng số hành vi quan trọng cần đo × 100`

Kiểm tra độ phủ và chất lượng dữ liệu sự kiện trước, rồi tính lại các chỉ số cốt lõi từ dữ liệu gốc. Dựng đường giữ chân theo cohort tháng bắt đầu, và tách thay đổi số người dùng thành ba dòng giữ lại, mới, quay lại. Xếp các phân tích gần đây vào bốn cấp: mô tả, chẩn đoán, dự báo, đề xuất.

### Lưu ý khi phân tích

- **Ghi rõ loại giữ chân**: quay lại đúng ngày N, quay lại vào ngày N hoặc sau đó, hay quay lại trong một khoảng ngày; ba cách cho ba con số.
- **Định nghĩa kích hoạt khác nhau giữa các nguồn**: Amplitude đo bằng việc quay lại vào một ngày cụ thể,[32] khác với đạt mốc giá trị đầu tiên.
- **Đường giữ chân đi ngang là điều kiện cần, chưa đủ**: mức đi ngang phải đủ cao so với mô hình kinh doanh và đủ để kinh tế đơn vị dương (PT 06).
- **DAU/MAU chỉ có ý nghĩa với sản phẩm dùng hằng ngày**; sản phẩm dùng theo tuần hoặc theo mùa cần nhịp đo khác.

### Định dạng kết quả đầu ra

Biểu đồ đường giữ chân của các cohort theo tuần. Kèm bản đồ nhiệt giữ chân theo cohort, bảng tách thay đổi người dùng theo ba dòng và bảng chất lượng dữ liệu theo nguồn.

### Cách diễn giải kết quả

**Ví dụ minh họa** (ứng dụng của Minh Họa, số giả định): cohort tháng 3 đi ngang ở 21% từ tuần 6, cohort tháng 6 đi ngang ở 26%, nhưng cohort tháng 9 vẫn giảm và chỉ còn 10% ở tuần 8. Độ gắn bó DAU/MAU là 22%. Kế hoạch đo lường ghi nhận đúng 34 trên 45 hành vi quan trọng, độ phủ 76%. Trong 20 quyết định lớn của năm, 9 quyết định có dẫn chiếu dữ liệu trước khi chốt, tức 45%.

Hai cohort đầu cho thấy sản phẩm đã có một nhóm người dùng tìm được giá trị, và đang tốt lên. Cohort tháng 9 trùng với chiến dịch quảng cáo lớn: số người dùng tổng tăng trong khi cohort mới giữ chân kém hơn cohort cũ, tức tăng trưởng đang che vấn đề. Trước khi kết luận, cần kiểm tra độ phủ đo lường, vì 11 hành vi chưa được ghi đúng có thể làm lệch định nghĩa "hoạt động".

### Tham chiếu và bối cảnh Việt Nam

- Dữ liệu của Amplitude trên hơn 2.600 công ty: giữ chân tháng 1 có trung vị 6,5% và nhóm 10% dẫn đầu trên 26%; tháng 3 là 3,8% và 18,5%; sản phẩm có ít nhất 7% cohort quay lại ở ngày 7 thuộc nhóm 25% dẫn đầu.[32]
- Dữ liệu của Mixpanel tại khu vực châu Á - Thái Bình Dương: độ gắn bó DAU/MAU khoảng 33% với phần mềm cho doanh nghiệp, 23% với thương mại điện tử, 22% với sản phẩm AI.[33]
- Ý kiến của 20 chuyên gia tăng trưởng do Lenny Rachitsky và Casey Winters tổng hợp năm 2020: giữ chân người dùng sau sáu tháng ở mức tốt là khoảng 25% với mạng xã hội, 30% với sản phẩm giao dịch cho người tiêu dùng, 60% với phần mềm thuê bao cho doanh nghiệp nhỏ và vừa.[37]
- Cả ba nguồn đều không phải số liệu của Việt Nam; hai nguồn đầu là của nhà cung cấp công cụ. Luật Bảo vệ dữ liệu cá nhân có hiệu lực từ 1/1/2026[25] áp dụng cho việc ghi nhận hành vi người dùng.

### Bổ sung kỹ thuật 2027

Xây lớp định nghĩa chỉ số dùng chung trong kho dữ liệu để mọi báo cáo và mọi trợ lý AI tính cùng một cách. Đặt kiểm tra chất lượng dữ liệu tự động ở các nguồn chính và thỏa thuận rõ về cấu trúc dữ liệu giữa đội tạo ra và đội sử dụng. Chỉ đầu tư vào dự báo sau khi nền dữ liệu và định nghĩa đã ổn định.

### Hành động cải thiện chỉ số

1. Lập kế hoạch đo lường cho hành vi quan trọng và kiểm tra trước mỗi lần phát hành.
2. Thống nhất định nghĩa người dùng hoạt động, kích hoạt và giữ chân, ghi vào từ điển chỉ số.
3. Báo cáo giữ chân theo cohort cạnh số người dùng tổng trong mọi báo cáo tháng.
4. Đào tạo Product Manager tự khai thác dữ liệu ở mức cơ bản, dành chuyên viên phân tích cho câu hỏi khó.
5. Rà soát quyền truy cập và việc dùng dữ liệu cá nhân theo quy định hiện hành.

### Mức trưởng thành

- Mức 1, sơ khai: Chỉ báo cáo người dùng tổng.
- Mức 4, tối ưu: Giữ chân theo cohort, định nghĩa dùng chung, dữ liệu được kiểm tra tự động.

## PT 22. Thử nghiệm và lặp cải tiến (Testing and Iteration Analysis)

### Mục tiêu phân tích

Đánh giá doanh nghiệp có thử nghiệm một cách có cấu trúc, đọc kết quả đúng và thật sự dùng kết quả để cải tiến sản phẩm hay không. Kết quả cho biết kết luận của các thử nghiệm có đủ tin cậy để quyết định triển khai không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Nhật ký thử nghiệm: giả thuyết, chỉ số, cỡ mẫu, kết quả | Theo thử nghiệm | Công cụ thử nghiệm, tài liệu |
| Dữ liệu gốc của thử nghiệm | Theo người dùng, nhóm | Thử nghiệm, phân tích sản phẩm |
| Quyết định sau thử nghiệm | Theo thử nghiệm | Biên bản, roadmap |
| Lưu lượng người dùng đủ điều kiện | Theo luồng, tuần | Phân tích sản phẩm |
| Lịch sử thay đổi sản phẩm và lý do | Theo thay đổi | Quản lý công việc |

### Cách tính

- `Cỡ mẫu mỗi nhóm ≈ 16 × p × (1 − p) / δ²`
- `Mức cải thiện tương đối (%) = (Tỷ lệ nhóm thử − Tỷ lệ nhóm đối chứng) / Tỷ lệ nhóm đối chứng × 100`
- `Tỷ lệ thử nghiệm dẫn tới quyết định (%) = Số thử nghiệm có quyết định triển khai, bỏ hoặc sửa / Tổng số thử nghiệm hoàn thành × 100`

Trong công thức cỡ mẫu, p là tỷ lệ chuyển đổi nền và δ là mức thay đổi tuyệt đối nhỏ nhất cần phát hiện, với mức ý nghĩa 5% hai phía và lực kiểm định 80%.[41] Kiểm kê thử nghiệm trong 12 tháng, kiểm tra từng thử nghiệm có giả thuyết, chỉ số chính, chỉ số bảo vệ và cỡ mẫu được xác định trước không, rồi tính lại một số thử nghiệm quan trọng kèm khoảng tin cậy.

### Lưu ý khi phân tích

- **δ là chênh lệch tuyệt đối**, không phải tương đối; nhầm hai cách làm cỡ mẫu sai hàng chục lần.
- **Dừng sớm khi thấy kết quả đẹp** và đổi chỉ số sau khi xem dữ liệu là hai lỗi phổ biến nhất.
- **Tỷ lệ chia nhóm lệch so với thiết kế** là dấu hiệu lỗi kỹ thuật; kiểm tra trước khi đọc kết quả.
- **Ý nghĩa thống kê không đồng nghĩa với ý nghĩa kinh doanh**; luôn quy mức cải thiện về giá trị tuyệt đối.

### Định dạng kết quả đầu ra

Biểu đồ quả tạ thể hiện cận dưới và cận trên khoảng tin cậy 95% của từng thử nghiệm, có đường "không khác biệt". Kèm bảng thử nghiệm (giả thuyết, cỡ mẫu, kết quả, quyết định) và thư viện bài học.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): với tỷ lệ chuyển đổi nền 5% và mong muốn phát hiện mức tăng 0,5 điểm phần trăm, cỡ mẫu cần khoảng 30.400 người mỗi nhóm. Trong sáu thử nghiệm gần nhất, hai thử nghiệm có khoảng tin cậy nằm hẳn về phía dương (thanh toán một chạm, gợi ý cá nhân hóa), một nằm hẳn về phía âm (rút gọn đăng ký), ba còn lại cắt qua đường không. Trong 24 thử nghiệm của năm, 9 thử nghiệm xác định cỡ mẫu trước, tức 37,5%, và 15 thử nghiệm dẫn tới quyết định, tức 62,5%.

Thử nghiệm "miễn phí giao hàng" có khoảng tin cậy rộng nhất, từ âm 1,5 tới cộng 2,3 điểm: chưa kết luận được gì vì cỡ mẫu không đủ, khác với "đổi màu nút mua" có khoảng hẹp quanh không. "Rút gọn đăng ký" làm giảm chuyển đổi, trái với kỳ vọng của cả đội, và chính những kết quả bất ngờ như vậy cần được chạy lại trước khi tin.

### Tham chiếu và bối cảnh Việt Nam

- Tại các công ty công bố số liệu, tỷ lệ thử nghiệm thành công dao động khoảng 8% tới 33%; riêng Microsoft là 33%.[42] Tỷ lệ thắng cao bất thường nên được xem là tín hiệu cần kiểm tra, không phải thành tích.
- Cũng theo nghiên cứu này, khi tỷ lệ thành công nền chỉ khoảng 10%, hơn một phần năm số kết quả có ý nghĩa thống kê là dương tính giả.[42]
- Chưa tìm thấy số liệu công khai về số lượng hay tỷ lệ thành công của thử nghiệm tại doanh nghiệp Việt Nam.

### Bổ sung kỹ thuật 2027

Kiểm tra tỷ lệ chia nhóm thực tế so với thiết kế cho mọi thử nghiệm, chạy thử nghiệm hai nhóm giống nhau để kiểm tra hệ thống, và dùng dữ liệu trước thử nghiệm để giảm phương sai, nhờ đó rút ngắn thời gian chạy. Khi lưu lượng quá thấp, dùng kiểm thử định tính, thí điểm theo khu vực hoặc so sánh trước và sau có nhóm đối chứng. Với tính năng AI, tách đánh giá trên bộ câu hỏi chuẩn trước phát hành với đánh giá trên lưu lượng thật.

### Hành động cải thiện chỉ số

1. Dùng một mẫu thử nghiệm bắt buộc: giả thuyết, chỉ số chính, chỉ số bảo vệ, cỡ mẫu, quy tắc quyết định.
2. Chốt quy tắc quyết định trước khi xem dữ liệu.
3. Lưu mọi kết quả vào thư viện dùng chung, kể cả thử nghiệm thất bại.
4. Ưu tiên thử nghiệm giả định rủi ro nhất thay vì thay đổi dễ nhất.
5. Theo dõi tốc độ học: số câu hỏi quan trọng được trả lời mỗi quý.

### Mức trưởng thành

- Mức 1, sơ khai: Thử nghiệm không có giả thuyết hay cỡ mẫu.
- Mức 4, tối ưu: Quy tắc quyết định chốt trước, mọi kết quả vào thư viện chung.
