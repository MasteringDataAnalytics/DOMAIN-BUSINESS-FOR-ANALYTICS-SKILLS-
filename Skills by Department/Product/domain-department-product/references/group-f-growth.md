# Nhóm F. Khách hàng và tăng trưởng

**Câu hỏi cốt lõi:** Doanh nghiệp đang phục vụ đúng khách hàng, thắng vì lý do gì và tăng trưởng có bền không?

Năm phân tích trong nhóm này nhìn sản phẩm từ phía thị trường: nhóm khách hàng nào tạo ra giá trị thật, vì sao khách chọn mình hay chọn đối thủ, lần ra mắt có tới được người cần dùng không, người dùng mới rơi ở bước nào trước khi thấy giá trị, và tăng trưởng đến từ khách hàng ở lại hay từ việc liên tục bù khách đã mất. Nhóm này do MDA bổ sung vào khung 22 phân tích gốc.

**Trong file này** (đọc riêng một mục: `awk '/^## PT 23\./{f=1;print;next} /^## /{f=0} f' FILE`)

- PT 23. Phân khúc và giá trị khách hàng (Customer Segmentation and Value Analysis)
- PT 24. Cạnh tranh và lý do thắng, thua (Competitive and Win/Loss Analysis)
- PT 25. Ra mắt sản phẩm ra thị trường (Go-to-Market and Launch Analysis)
- PT 26. Phễu kích hoạt và chuyển đổi (Activation and Conversion Funnel Analysis)
- PT 27. Tăng trưởng và mức phù hợp với thị trường (Growth and Product-Market Fit Analysis)

## Cây chỉ số nhóm F

```
Doanh thu định kỳ (cuối kỳ, PT 27)
├─ [ ] Giữ lại từ khách cũ
│  ├─ [ ] Doanh thu đầu kỳ (PT 27)
│  └─ [×] Tỷ lệ giữ doanh thu (PT 06, 21)
├─ [+] Từ khách mới
│  ├─ [ ] Số người dùng thử (PT 25)
│  ├─ [×] Tỷ lệ kích hoạt (PT 26)
│  ├─ [×] Tỷ lệ trả tiền (PT 26)
│  └─ [×] Doanh thu mỗi khách (PT 06)
└─ [+] Mở rộng ở khách cũ (PT 23, 27)
```

Yếu tố bao quanh, không nằm trong công thức: Phân khúc (PT 23); Vị thế cạnh tranh (PT 24); Chất lượng ra mắt (PT 25).

Gốc của cây là **doanh thu định kỳ cuối kỳ**, bằng tổng của ba nhánh: doanh thu **giữ lại từ khách cũ**, doanh thu từ **khách mới** và phần **mở rộng** ở khách đang có. Nhánh khách mới bằng số người dùng thử × tỷ lệ kích hoạt (PT 26) × tỷ lệ trả tiền × doanh thu mỗi khách. Nhánh mở rộng phụ thuộc việc hiểu phân khúc nào còn dư địa (PT 23). Ba yếu tố bao quanh là phân khúc, vị thế cạnh tranh và chất lượng ra mắt: chúng không nằm trong công thức nhưng quyết định ai bước vào phễu.

**Ví dụ truy vết (minh họa).** Doanh thu định kỳ hằng tháng của phần mềm bán hàng tại Minh Họa cuối quý đạt 8,50 tỷ đồng, thấp hơn kế hoạch 8,90 tỷ đồng. Đi xuống cây, doanh thu giữ lại hụt 0,05 tỷ (7,75 so với 7,80), mở rộng hụt 0,08 tỷ (0,12 so với 0,20) và khách mới hụt 0,27 tỷ (0,63 so với 0,90). Ở nhánh khách mới, số người dùng thử vẫn đúng 18.000, nhưng tỷ lệ kích hoạt là 50% thay vì 62,5% và tỷ lệ trả tiền sau kích hoạt là 35% thay vì 40%, nên chỉ có 3.150 khách mới thay vì 4.500. Riêng kích hoạt làm mất 900 khách, gấp đôi phần mất do tỷ lệ trả tiền. Kết luận: việc cần làm trước là sửa trải nghiệm dùng thử (PT 26), không phải tăng ngân sách kéo thêm người dùng thử.

## PT 23. Phân khúc và giá trị khách hàng (Customer Segmentation and Value Analysis)

### Mục tiêu phân tích

Chia khách hàng thành các nhóm khác nhau về nhu cầu, hành vi và giá trị, rồi đo mỗi nhóm mang lại bao nhiêu sau khi trừ chi phí phục vụ. Kết quả cho biết nên xây sản phẩm cho ai trước và nhóm nào đang được phục vụ vượt quá giá trị họ tạo ra.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Đặc điểm khách hàng: ngành, quy mô, khu vực | Theo khách hàng | CRM, bán hàng |
| Doanh thu, gói, ngày bắt đầu, ngày hủy | Theo khách hàng, tháng | Tính cước thuê bao |
| Tần suất, độ sâu sử dụng | Theo khách hàng, tuần | Phân tích sản phẩm |
| Số yêu cầu hỗ trợ, thời gian xử lý | Theo khách hàng | Hỗ trợ khách hàng |
| Nhu cầu và công việc cần hoàn thành | Theo cuộc phỏng vấn | Khảo sát, nghiên cứu người dùng |

### Cách tính

- `Chỉ số giá trị phân khúc = Tỷ trọng doanh thu của phân khúc / Tỷ trọng số khách hàng của phân khúc`
- `Biên sau phục vụ = Doanh thu − Giá vốn dịch vụ − Chi phí bán hàng và hỗ trợ gắn được với phân khúc`
- `Tỷ lệ lên nhóm (%) = Số khách hàng chuyển sang phân khúc cao hơn trong kỳ / Số khách hàng của phân khúc đầu kỳ × 100`

Bắt đầu từ hành vi và nhu cầu, không từ nhân khẩu học. Với dữ liệu giao dịch, có thể dùng bộ ba RFM (Recency, Frequency, Monetary: lần mua gần nhất, tần suất, giá trị) làm bản nháp đầu tiên. Kiểm tra mỗi phân khúc theo bốn câu hỏi: có đủ lớn không, có khác nhau về hành vi không, có tiếp cận riêng được không, và đội có làm gì khác cho nhóm đó không.

### Lưu ý khi phân tích

- **Phân khúc không dẫn tới hành động khác nhau** thì chỉ là cách chia báo cáo; gộp lại.
- **Người mua và người dùng có thể là hai người khác nhau**, nhất là với sản phẩm bán cho doanh nghiệp; cần chân dung cho cả hai.
- **Doanh thu cao chưa chắc biên cao**: chi phí hỗ trợ và chiết khấu thường không được gắn về khách hàng.
- **Ranh giới phân khúc thay đổi giữa hai kỳ** làm mất khả năng so sánh; ghi phiên bản của quy tắc phân nhóm.

### Định dạng kết quả đầu ra

Cột nhóm đặt cạnh nhau tỷ trọng số khách hàng, doanh thu và biên sau phục vụ của từng phân khúc. Kèm thẻ mô tả mỗi phân khúc và ma trận khách hàng chuyển nhóm giữa hai kỳ.

### Cách diễn giải kết quả

**Ví dụ minh họa** (phần mềm bán hàng của Minh Họa, số giả định): 40.000 khách hàng mang về 96 tỷ đồng mỗi năm. Hộ kinh doanh nhỏ chiếm 60% số khách nhưng 25% doanh thu, chỉ số giá trị 0,42; chuỗi nhiều điểm bán chiếm 4% số khách và 30% doanh thu, chỉ số giá trị 7,5. Sau khi trừ giá vốn và chi phí phục vụ, biên của ba nhóm là 16 tỷ (chuỗi), 20 tỷ (cửa hàng ổn định) và 1 tỷ đồng (hộ nhỏ). Trong năm, 900 trên 24.000 hộ nhỏ lên nhóm cửa hàng ổn định, tức 3,75%.

Nhóm đông nhất gần như chỉ hòa vốn, vì mỗi yêu cầu hỗ trợ tốn công như nhau dù khách trả một triệu hay mười tám triệu đồng mỗi năm. Điều đó chưa có nghĩa là nên bỏ hộ nhỏ: họ là nguồn khách của nhóm trên. Hướng xử lý là hạ chi phí phục vụ bằng tự phục vụ trong sản phẩm, và ưu tiên tính năng giúp khách lên nhóm.

### Tham chiếu và bối cảnh Việt Nam

- Mức tập trung giá trị rất rõ trong thương mại điện tử: gian hàng chính hãng chỉ chiếm 3,54% số gian hàng nhưng mang về 36,8% doanh số trên bốn sàn sau chín tháng năm 2026,[5] tức chỉ số giá trị khoảng 10 (tính toán của tác giả).
- Pragmatic Framework tách riêng chân dung người mua và chân dung người dùng thành hai hạng mục.[52]
- Chưa tìm thấy số liệu công khai về chi phí phục vụ theo phân khúc của doanh nghiệp phần mềm tại Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng thuật toán gom cụm trên dữ liệu hành vi để gợi ý phân khúc, rồi cho đội sản phẩm đặt tên và kiểm chứng bằng phỏng vấn. Lưu phân khúc như một thuộc tính dùng chung trong kho dữ liệu để mọi báo cáo giữ chân, phễu và thử nghiệm đều tách được theo cùng một cách.

### Hành động cải thiện chỉ số

1. Chốt ba đến năm phân khúc dùng chung cho sản phẩm, bán hàng và marketing.
2. Gắn chi phí hỗ trợ và chiết khấu về từng khách hàng để tính biên sau phục vụ.
3. Ghi rõ phân khúc mục tiêu trong mọi đặc tả và mọi hạng mục roadmap.
4. Chuyển việc hỗ trợ lặp lại của nhóm giá trị thấp sang tự phục vụ.
5. Rà soát lại phân khúc mỗi năm và khi ra sản phẩm mới.

### Mức trưởng thành

- Mức 1, sơ khai: Phân nhóm theo quy mô hoặc khu vực.
- Mức 4, tối ưu: Phân khúc theo nhu cầu, biết biên sau phục vụ của từng nhóm.

## PT 24. Cạnh tranh và lý do thắng, thua (Competitive and Win/Loss Analysis)

### Mục tiêu phân tích

Xác định khách hàng đang so sánh sản phẩm với ai, vì sao họ chọn hoặc không chọn, và lợi thế nào là thật dưới góc nhìn người mua. Kết quả cho biết khoảng cách nào cần bù bằng sản phẩm, khoảng cách nào chỉ cần nói rõ hơn.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Cơ hội đã chốt: thắng, thua, đối thủ, lý do | Theo cơ hội | CRM, bán hàng |
| Phỏng vấn người mua sau quyết định | Theo cuộc phỏng vấn | Khảo sát, phỏng vấn |
| Tính năng, giá, gói của đối thủ | Theo đối thủ, quý | Nguồn bên ngoài, báo cáo ngành |
| Đánh giá công khai về mình và đối thủ | Theo bài | Nguồn bên ngoài |
| Khách hàng rời sang đối thủ | Theo khách hàng | Hỗ trợ khách hàng, tính cước |

### Cách tính

- `Tỷ lệ thắng (%) = Số cơ hội thắng / (Số cơ hội thắng + Số cơ hội thua) × 100`
- `Thị phần tương đối = Thị phần của mình / Thị phần của đối thủ lớn nhất`
- `Khoảng cách giá trị = Tổng của [Trọng số tiêu chí × (Điểm của mình − Điểm của đối thủ)]`

Tính tỷ lệ thắng riêng theo từng đối thủ và từng phân khúc. Xem "khách không mua gì, giữ cách làm cũ" như một đối thủ thật. Phỏng vấn người mua trong vòng vài tuần sau quyết định, do người ngoài đội bán hàng thực hiện, rồi đặt lý do họ nêu cạnh lý do được ghi trong CRM.

### Lưu ý khi phân tích

- **Lý do "giá" trong CRM thường bị ghi quá nhiều**, vì đó là câu trả lời dễ nhất cho cả người bán lẫn người mua.
- **Bảng so sánh tính năng do nội bộ tự chấm** thiên về điểm mạnh của mình; lấy trọng số từ người mua.
- **Cơ hội không có đối thủ được ghi** không có nghĩa là không có cạnh tranh.
- **Số cơ hội mỗi đối thủ nhỏ** thì tỷ lệ thắng dao động mạnh; ghi kèm số lượng.

### Định dạng kết quả đầu ra

Thanh ngang tỷ lệ thắng theo đối thủ, có đường bình quân. Kèm bảng lý do thắng, thua từ hai nguồn CRM và phỏng vấn, và hồ sơ một trang cho mỗi đối thủ chính.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): trong 200 cơ hội chốt của sáu tháng, Minh Họa thắng 84, tức 42%. Tỷ lệ thắng là 54% trước đối thủ B (27 trên 50), 47% khi khách cân nhắc giữ cách làm cũ (42 trên 90) và 25% trước đối thủ A (15 trên 60). Trong 116 cơ hội thua, CRM ghi "giá" ở 48 trường hợp, tức 41%. Khi phỏng vấn 30 người mua trong số đó, chỉ 6 người nêu giá là lý do đầu tiên, tức 20%; 13 người nêu thiếu hóa đơn điện tử.

Con số 42% che hai câu chuyện trái ngược: sản phẩm thắng quá nửa trước đối thủ B nhưng thua ba trên bốn lần trước đối thủ A. Lý do chính là một tính năng còn thiếu, trùng với chủ đề phản hồi gắn doanh thu lớn nhất ở PT 20. Nếu tin vào CRM, doanh nghiệp sẽ giảm giá và vẫn tiếp tục thua.

### Tham chiếu và bối cảnh Việt Nam

- Pragmatic Framework định nghĩa phân tích thắng, thua là tìm hiểu vì sao người vừa đánh giá sản phẩm đã mua hoặc không mua, và họ đi qua những bước nào.[52]
- Vị thế cạnh tranh có thể đổi trong một năm: chênh lệch thị phần giữa Shopee và TikTok Shop thu hẹp từ gần 15 điểm phần trăm xuống hơn 1 điểm phần trăm.[5]
- Chưa tìm thấy số liệu công khai về tỷ lệ thắng của sản phẩm phần mềm tại Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng mô hình ngôn ngữ lớn để tóm tắt ghi âm cuộc gọi bán hàng theo cùng một bộ lý do, có người kiểm tra mẫu ngẫu nhiên. Theo dõi thay đổi giá và tính năng của đối thủ theo lịch, lưu ngày và ảnh chụp để đối chiếu được về sau.

### Hành động cải thiện chỉ số

1. Phỏng vấn đều đặn người mua của cả cơ hội thắng lẫn thua.
2. Rút gọn danh sách lý do trong CRM và bắt buộc ghi đối thủ.
3. Đưa khoảng cách sản phẩm được người mua xác nhận vào buổi ưu tiên (PT 13).
4. Viết lại thông điệp định vị theo lý do khách thắng thật sự nêu ra.
5. Cập nhật hồ sơ đối thủ hằng tháng, có người chịu trách nhiệm.

### Mức trưởng thành

- Mức 1, sơ khai: Lý do thua chỉ có trong CRM.
- Mức 4, tối ưu: Phỏng vấn người mua đều đặn, kết quả đi vào ưu tiên sản phẩm.

## PT 25. Ra mắt sản phẩm ra thị trường (Go-to-Market and Launch Analysis)

### Mục tiêu phân tích

Đánh giá một lần ra mắt có chuẩn bị đủ, tới được đúng người và biến người biết thành người dùng lại hay không. PT 05 đo lợi ích cuối cùng; phân tích này tách riêng phần do khâu ra mắt gây ra để không đổ lỗi nhầm cho sản phẩm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục sẵn sàng ra mắt và trạng thái | Theo mục, lần ra mắt | Tài liệu, roadmap |
| Số người đủ điều kiện, đã thấy thông báo | Theo người dùng | Phân tích sản phẩm |
| Lượt dùng thử, dùng lại | Theo người dùng, tuần | Phân tích sản phẩm |
| Chi phí và kết quả truyền thông theo kênh | Theo kênh, tuần | Ngân sách marketing |
| Yêu cầu hỗ trợ trong bốn tuần đầu | Theo chủ đề | Hỗ trợ khách hàng |

### Cách tính

- `Mức sẵn sàng (%) = Số mục bắt buộc đã đạt / Tổng số mục bắt buộc trong danh mục ra mắt × 100`
- `Tỷ lệ sử dụng = Tỷ lệ biết tới × Tỷ lệ dùng thử trong số người biết × Tỷ lệ dùng lại trong số người dùng thử`
- `Phần hụt do tiếp cận = (Tỷ lệ biết kế hoạch − Tỷ lệ biết thực tế) × Tỷ lệ dùng thử kế hoạch × Tỷ lệ dùng lại kế hoạch`

Tách mục tiêu sử dụng thành ba tỷ lệ ngay trong đề xuất, để sau ra mắt biết mắt xích nào hụt. Chấm mức sẵn sàng trước ngày ra mắt ít nhất hai tuần: tài liệu hỗ trợ, đào tạo chăm sóc khách hàng, nội dung trong ứng dụng, kịch bản bán hàng, đo lường sự kiện, phương án lùi lại.

### Lưu ý khi phân tích

- **Tỷ lệ sử dụng thấp có hai nghĩa ngược nhau**: không ai biết, hoặc biết rồi mà không cần. Cách xử lý khác hẳn nhau.
- **Mở tính năng cho toàn bộ người dùng cùng lúc** làm mất nhóm đối chứng để đo tác động.
- **Tuần đầu bị đẩy cao bởi sự tò mò**; đọc tỷ lệ dùng lại sau khi hiệu ứng này qua đi.
- **Chi phí ra mắt** thường không nằm trong đề xuất đầu tư; bổ sung trước khi tính lợi ích ròng.

### Định dạng kết quả đầu ra

Cột nhóm đặt kế hoạch cạnh thực tế ở từng mắt xích từ đủ điều kiện tới dùng lại. Kèm bảng sẵn sàng ra mắt tô màu theo trạng thái và biểu đồ yêu cầu hỗ trợ theo ngày.

### Cách diễn giải kết quả

**Ví dụ minh họa** (tính năng gợi ý mua lại của Minh Họa, số giả định): kế hoạch là 80% trong 600.000 người đủ điều kiện biết tới tính năng, 50% trong số đó dùng thử và 60% dùng lại, tức 24% hay 144.000 người. Thực tế, tỷ lệ dùng thử và dùng lại đúng kế hoạch, nhưng chỉ 45% biết tới tính năng, nên còn 13,5% hay 81.000 người. Mức sẵn sàng khi ra mắt là 14 trên 20 mục, tức 70%.

Toàn bộ phần hụt nằm ở khâu tiếp cận: 63.000 người không dùng vì không biết, không phải vì không thích. Con số này khớp với PT 05, nơi tính năng chỉ đạt 57% lợi ích cam kết. Sáu mục chưa sẵn sàng gồm nội dung giới thiệu trong ứng dụng và đào tạo chăm sóc khách hàng, tức đúng hai kênh rẻ nhất để người dùng biết tới. Đây là trường hợp nên ra mắt lại, không nên làm lại.

### Tham chiếu và bối cảnh Việt Nam

- Câu nói quen thuộc "80% sản phẩm mới thất bại" không có cơ sở: bài viết của Castellion và Markham trên Journal of Product Innovation Management dẫn các nghiên cứu thực nghiệm từ năm 1977 cho thấy tỷ lệ này ở mức 40% hoặc thấp hơn.[53]
- Một mốc về tốc độ lan của tính năng mới tại Việt Nam: soạn tin bằng giọng nói của Zalo thêm 1,5 triệu người dùng thường xuyên hằng tháng chỉ trong ba tháng.[19]
- Chưa tìm thấy số liệu công khai về tỷ lệ ra mắt thành công của sản phẩm số tại Việt Nam.

### Bổ sung kỹ thuật 2027

Mở tính năng theo từng phần người dùng (5%, 25%, 100%) và giữ lại một nhóm nhỏ chưa thấy tính năng trong vài tuần để đo tác động thật. Đặt sẵn ngưỡng dừng cho chỉ số bảo vệ, ví dụ tỷ lệ lỗi hoặc số khiếu nại, để việc lùi lại không phải chờ họp.

### Hành động cải thiện chỉ số

1. Ban hành danh mục sẵn sàng ra mắt dùng chung, có người ký từng mục.
2. Phân hạng lần ra mắt theo mức tác động để dồn công sức truyền thông đúng chỗ.
3. Dùng thông báo trong sản phẩm, đúng ngữ cảnh, trước khi mua thêm quảng cáo.
4. Đo ba mắt xích biết, dùng thử, dùng lại trong bốn đến tám tuần đầu.
5. Quyết định rõ sau đánh giá: ra mắt lại, sửa sản phẩm hoặc dừng.

### Mức trưởng thành

- Mức 1, sơ khai: Ra mắt là gửi một email thông báo.
- Mức 4, tối ưu: Danh mục sẵn sàng, mở từng phần, đo biết, thử, dùng lại.

## PT 26. Phễu kích hoạt và chuyển đổi (Activation and Conversion Funnel Analysis)

### Mục tiêu phân tích

Theo dấu người dùng mới từ lần mở đầu tiên tới lúc nhận được giá trị và trả tiền, để biết bước nào mất nhiều người nhất. PT 19 xem xét một tác vụ cụ thể; phân tích này xem toàn bộ hành trình đầu đời của người dùng và khác biệt giữa các kênh.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Sự kiện theo bước: mở, đăng ký, kích hoạt, mua | Theo người dùng, thời điểm | Phân tích sản phẩm |
| Kênh thu hút, chiến dịch, chi phí | Theo người dùng, kênh | Ngân sách marketing, phân tích sản phẩm |
| Đơn hàng, giao dịch đầu tiên | Theo người dùng | Thanh toán, tính cước |
| Lỗi kỹ thuật và thời gian tải theo bước | Theo phiên, thiết bị | Giám sát sự cố |
| Lý do dừng lại | Theo người trả lời | Khảo sát, nghiên cứu người dùng |

### Cách tính

- `Tỷ lệ chuyển bước (%) = Số người vào bước sau / Số người vào bước trước × 100`
- `Tỷ lệ chuyển đổi toàn phễu (%) = Số người hoàn thành bước cuối / Số người vào bước đầu × 100`
- `Tỷ lệ bỏ giỏ (%) = (Số người thêm giỏ − Số người đặt đơn) / Số người thêm giỏ × 100`
- `Thời gian tới giá trị đầu tiên = Trung vị của (Thời điểm kích hoạt − Thời điểm mở lần đầu)`

Chọn mốc kích hoạt bằng dữ liệu: so tỷ lệ giữ chân của người có và chưa có từng hành vi trong bảy ngày đầu, rồi chọn hành vi vừa phân biệt rõ vừa hợp lý về mặt giá trị. Luôn dựng phễu theo cohort và theo kênh, với một khung thời gian hoàn thành cố định.

### Lưu ý khi phân tích

- **Tương quan không phải nhân quả**: người kích hoạt sớm ở lại lâu hơn có thể chỉ vì họ vốn có nhu cầu mạnh hơn. Kiểm chứng bằng thử nghiệm (PT 22).
- **Phễu trộn nhiều kênh** che việc một kênh kéo về người dùng không phù hợp.
- **Khung thời gian khác nhau** cho tỷ lệ khác nhau; ghi rõ bảy ngày hay ba mươi ngày.
- **Người dùng không đi theo đường thẳng**; cho phép bỏ qua bước không bắt buộc khi dựng phễu.

### Định dạng kết quả đầu ra

Phễu theo bước kèm tỷ lệ so với bước đầu. Kèm bảng tỷ lệ kích hoạt theo kênh và phân bố thời gian tới giá trị đầu tiên.

### Cách diễn giải kết quả

**Ví dụ minh họa** (ứng dụng mua sắm của Minh Họa, số giả định): trong 300.000 người dùng mới của tháng, 210.000 người tạo tài khoản, 165.000 người xem từ ba sản phẩm, 120.000 người thêm giỏ trong bảy ngày (mốc kích hoạt, 40%) và 42.000 người đặt đơn đầu tiên (14%). Tỷ lệ bỏ giỏ là 65%. Tách theo kênh, 180.000 người đến từ quảng cáo video chỉ kích hoạt 28%, còn 120.000 người từ giới thiệu và tìm kiếm kích hoạt 58%.

Bước tạo tài khoản mất nhiều người nhất trước kích hoạt (90.000 người), nên cho xem hàng trước khi đăng ký là thử nghiệm đáng làm đầu tiên. Con số 40% chung thực ra là trung bình của hai kênh rất khác nhau: nếu ngân sách quảng cáo video tăng gấp đôi, tỷ lệ chung sẽ giảm dù trải nghiệm không đổi. Vì vậy phải tách kênh trước khi kết luận sản phẩm tốt lên hay xấu đi.

### Tham chiếu và bối cảnh Việt Nam

- Baymard Institute tổng hợp 50 nghiên cứu cho tỷ lệ bỏ giỏ bình quân 70,22%. Trong nhóm có ý định mua tại Mỹ, 40% nêu chi phí phát sinh quá cao và 18% nêu việc bị buộc tạo tài khoản.[55]
- Userpilot ghi tỷ lệ kích hoạt bình quân 37,5% trên 62 công ty phần mềm cho doanh nghiệp;[56] mỗi công ty tự chọn mốc kích hoạt nên chỉ dùng để tham khảo.
- Khảo sát của ChartMogul và ProductLed với 200 sản phẩm phần mềm (tháng 1/2026): trung vị 8% người đăng ký miễn phí trở thành khách trả tiền trong sáu tháng.[40]
- Các nguồn trên đều không phải số liệu Việt Nam. Thanh toán số đã phổ biến,[10] nên cần xem kỹ các bước trước thanh toán.

### Bổ sung kỹ thuật 2027

Chấm điểm người dùng thử theo hành vi để nhận ra khách hàng đủ điều kiện qua sản phẩm (Product Qualified Lead, người đã tự thấy giá trị trước khi gặp đội bán hàng) và đưa danh sách này cho bán hàng. Đặt cảnh báo tự động khi tỷ lệ chuyển của một bước lệch khỏi dải bình thường sau mỗi lần phát hành.

### Hành động cải thiện chỉ số

1. Thống nhất một mốc kích hoạt cho mỗi sản phẩm, có bằng chứng giữ chân đi kèm.
2. Bỏ hoặc dời các bước chưa cần thiết ra sau thời điểm người dùng thấy giá trị.
3. Báo cáo phễu theo kênh và theo cohort thay cho một con số chung.
4. Hiển thị sớm phí giao hàng và tổng tiền để giảm bỏ giỏ.
5. Chuyển ngân sách sang kênh có tỷ lệ kích hoạt cao, không chỉ kênh có chi phí cài đặt thấp.

### Mức trưởng thành

- Mức 1, sơ khai: Một tỷ lệ chuyển đổi chung.
- Mức 4, tối ưu: Mốc kích hoạt có bằng chứng, phễu theo kênh và cohort.

## PT 27. Tăng trưởng và mức phù hợp với thị trường (Growth and Product-Market Fit Analysis)

### Mục tiêu phân tích

Xác định tăng trưởng đến từ đâu, có bền không và sản phẩm đã đạt mức phù hợp với thị trường (product-market fit) ở phân khúc nào. Kết quả giúp ban điều hành quyết định tăng tốc, giữ nhịp hay quay lại khâu khám phá.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Doanh thu định kỳ: mới, mở rộng, thu hẹp, mất | Theo khách hàng, tháng | Tính cước thuê bao |
| Tỷ lệ giữ chân theo cohort và phân khúc | Theo cohort, tháng | Phân tích sản phẩm |
| Khảo sát mức thất vọng nếu không còn sản phẩm | Theo người trả lời, phân khúc | Khảo sát |
| Nguồn khách hàng mới, lời mời giới thiệu | Theo người dùng | Phân tích sản phẩm, CRM |
| Chi phí thu hút theo kênh | Theo kênh, tháng | Ngân sách marketing, kế toán |

### Cách tính

- `Tỷ số tăng trưởng nhanh (quick ratio) = (Doanh thu định kỳ mới + Mở rộng) / (Mất đi + Thu hẹp)`
- `Tăng trưởng ròng (%) = (Mới + Mở rộng − Thu hẹp − Mất đi) / Doanh thu định kỳ đầu kỳ × 100`
- `Hệ số giới thiệu = Số lời mời bình quân mỗi người dùng × Tỷ lệ lời mời thành người dùng mới`
- `Tỷ lệ rất thất vọng (%) = Số người trả lời "rất thất vọng nếu không còn sản phẩm" / Tổng số người trả lời × 100`

Tách doanh thu tăng thêm thành bốn dòng mới, mở rộng, thu hẹp, mất. Đọc mức phù hợp với thị trường bằng ba tín hiệu cùng lúc: đường giữ chân có đi ngang không (PT 21), khách có tự nhiên giới thiệu và mở rộng không, và kinh tế đơn vị có dương không (PT 06). Làm riêng cho từng phân khúc.

### Lưu ý khi phân tích

- **Không có một con số duy nhất** chứng minh mức phù hợp với thị trường; mỗi tín hiệu đều có thể sai khi đứng một mình.
- **Quick ratio cao ở quy mô nhỏ** là bình thường, vì chưa có nhiều khách để mất; so với chính mình theo thời gian.
- **Khảo sát chỉ gửi người đang dùng thường xuyên** sẽ cho tỷ lệ rất thất vọng cao giả tạo.
- **Tăng trưởng nhờ khuyến mại** biến mất khi dừng chi; tách riêng cohort đến từ khuyến mại.

### Định dạng kết quả đầu ra

Thác nước từ doanh thu định kỳ đầu kỳ tới cuối kỳ qua bốn dòng. Kèm bảng tín hiệu phù hợp theo phân khúc và biểu đồ quick ratio theo quý.

### Cách diễn giải kết quả

**Ví dụ minh họa** (phần mềm bán hàng của Minh Họa, số giả định): doanh thu định kỳ hằng tháng đầu quý là 8,00 tỷ đồng, thêm 0,63 tỷ từ khách mới và 0,12 tỷ mở rộng, bớt 0,05 tỷ thu hẹp và 0,20 tỷ mất đi, cuối quý còn 8,50 tỷ. Tăng trưởng ròng 6,25%, quick ratio bằng 3,0. Trong 200 người trả lời khảo sát, 62 người chọn "rất thất vọng", tức 31%, biên sai số khoảng 6 điểm phần trăm; tách theo phân khúc là 52% ở chuỗi, 36% ở cửa hàng ổn định và 18% ở hộ nhỏ.

Sản phẩm phù hợp rất rõ với chuỗi, gần tới với cửa hàng ổn định và chưa phù hợp với hộ nhỏ, dù hộ nhỏ chiếm 60% số khách. Phần tăng trưởng hiện dựa vào khách mới: nếu dừng thu hút, doanh thu sẽ giảm 0,13 tỷ mỗi quý. Bước tiếp theo hợp lý là đi sâu ở nhóm chuỗi và thử một gói đơn giản, chi phí phục vụ thấp cho hộ nhỏ, trước khi tăng ngân sách quảng cáo chung.

### Tham chiếu và bối cảnh Việt Nam

- Quick ratio do nhà đầu tư Mamoon Hamid đưa ra; mức 4 là mốc ông cho là đáng đầu tư, không phải chuẩn cho mọi doanh nghiệp.[57]
- Ngưỡng 40% "rất thất vọng" của Sean Ellis chưa được nghiên cứu bình duyệt nào kiểm chứng theo rà soát của MeasuringU.[34]
- Trung vị NRR của doanh nghiệp phần mềm thuê bao tư nhân trong khảo sát Benchmarkit là 102%:[40] ở mức này, tệp khách cũ tự tăng nhẹ mà không cần khách mới.
- Số người dùng internet tại Việt Nam chỉ tăng khoảng 0,6% một năm,[16] nên tăng trưởng dựa hoàn toàn vào khách mới sẽ ngày càng đắt.

### Bổ sung kỹ thuật 2027

Vẽ vòng lặp tăng trưởng (growth loop: đầu ra của một người dùng trở thành đầu vào thu hút người dùng kế tiếp) và đo tỷ lệ chuyển ở từng mắt xích, thay cho nhìn từng chiến dịch rời rạc. Dự báo doanh thu bằng cách cộng đường giữ chân của từng cohort, để thấy trước tác động của cohort yếu.

### Hành động cải thiện chỉ số

1. Báo cáo doanh thu tăng thêm theo bốn dòng thay cho một con số tăng trưởng.
2. Đo mức phù hợp theo phân khúc mỗi nửa năm với cùng một bộ câu hỏi.
3. Sửa giữ chân trước khi tăng chi phí thu hút.
4. Đặt điều kiện định lượng để tăng tốc một phân khúc, gồm giữ chân, hoàn vốn và giới thiệu.
5. Tìm nguyên nhân thu hẹp và mất đi từ phỏng vấn khách hàng rời bỏ.

### Mức trưởng thành

- Mức 1, sơ khai: Chỉ nhìn tổng tăng trưởng.
- Mức 4, tối ưu: Bốn dòng doanh thu, mức phù hợp đo theo phân khúc.
