# Nhóm C: Hạ tầng và công nghệ

Câu hỏi của nhóm: Nhà kho, thiết bị và hệ thống dữ liệu có đủ sức chứa, đủ tin cậy và đủ sạch để vận hành và ra quyết định không?

Tìm nhanh bằng `grep -n "^## PT"` rồi chỉ đọc đúng phân tích cần. Số trong ngoặc vuông [n] tra ở `nguon.md`. Mọi con số của "Công ty Tiêu dùng Minh Họa" là số giả định, không dùng làm mốc so sánh.

**Mục lục**

- PT 14. Quản lý nhà kho và cơ sở vật chất
- PT 15. Bảo trì và hiệu suất thiết bị
- PT 16. Hệ thống công nghệ và dữ liệu chuỗi cung ứng

## Tổng quan nhóm Hạ tầng và công nghệ

Ba phân tích trong nhóm này nhìn vào nền móng vật chất và số của chuỗi cung ứng: mặt bằng kho xưởng, thiết bị và hệ thống công nghệ cùng dữ liệu gốc. Chúng ít khi xuất hiện trong báo cáo dịch vụ, nhưng một kho quá đầy, một dây chuyền hay dừng hoặc một bảng mã hàng sai sẽ làm hỏng mọi chỉ số ở các nhóm khác.

## Cây chỉ số nhóm C: Hạ tầng và công nghệ

```
Chi phí hạ tầng mỗi dòng hàng
= Tổng chi phí hạ tầng
    + Mặt bằng, năng lượng (PT 14)
    + Thiết bị, bảo trì (PT 15)
    + Hệ thống công nghệ (PT 16)
÷ Sản lượng xử lý
    = Công suất thiết kế (PT 14, 15) × Mức khai thác (PT 15)
Yếu tố bao quanh: Dữ liệu gốc (PT 16), Thời gian dừng máy (PT 15), An toàn, quy chuẩn (PT 14)
```

### Đọc cây chỉ số này thế nào

Gốc của cây là **chi phí hạ tầng trên mỗi dòng hàng xử lý**, bằng tổng chi phí hạ tầng chia cho sản lượng xử lý. Tử số gồm mặt bằng và năng lượng (PT 14), thiết bị và bảo trì (PT 15), hệ thống công nghệ (PT 16). Mẫu số là sản lượng, bằng công suất thiết kế nhân mức khai thác thực tế. Vì phần lớn chi phí hạ tầng là cố định, chỉ số này tăng nhanh khi mức khai thác giảm. Ba yếu tố bao quanh, dữ liệu gốc, thời gian dừng máy và an toàn, quy chuẩn, quyết định mức khai thác có giữ được hay không.

**Ví dụ truy vết (minh họa).** Chi phí hạ tầng mỗi dòng hàng của Công ty Tiêu dùng Minh Họa tăng từ 5.200 lên khoảng 5.900 đồng, tức khoảng 13%. Đi xuống cây, tổng chi phí hạ tầng chỉ tăng 4%, còn sản lượng xử lý giảm 8%. Tách tiếp nhánh sản lượng, công suất thiết kế không đổi nhưng mức khai thác giảm vì chuyền chiết rót 2 dừng nhiều. Kết luận: nguyên nhân nằm ở mức sẵn sàng của thiết bị (PT 15), không nằm ở tiền thuê kho hay giá điện.

## PT 14. Quản lý nhà kho và cơ sở vật chất

Tên tiếng Anh: Building and Facility Management Analysis

### Mục tiêu phân tích

Đánh giá kho, nhà xưởng và trung tâm phân phối có đủ chỗ, an toàn và tiết kiệm năng lượng cho hoạt động hiện tại và sắp tới với chi phí hợp lý hay không, và khi nào từng địa điểm sẽ chạm trần công suất.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục cơ sở: diện tích, thể tích, tuổi, sở hữu hoặc thuê | Theo cơ sở | Hợp đồng, hồ sơ |
| Vị trí lưu trữ đã dùng và tổng vị trí dùng được | Theo cơ sở, tuần | WMS |
| Tiền thuê, điện nước, bảo trì, an ninh, bảo hiểm | Theo cơ sở, tháng | Kế toán, tài chính |
| Điện năng theo khu vực sử dụng | Theo cơ sở, tháng | BMS, đồng hồ điện |
| Lệnh bảo trì kế hoạch và sửa chữa | Theo lệnh | CMMS, bảo trì |
| Biên bản kiểm tra phòng cháy, kết cấu, giấy phép | Theo đợt | EHS, hồ sơ |

### Cách tính

- Mức sử dụng lưu trữ (%) = Thể tích hoặc số vị trí đã dùng / Thể tích hoặc số vị trí dùng được × 100
- Chi phí cơ sở trên m² = Tổng chi phí cơ sở trong kỳ / Diện tích sử dụng
- Cường độ năng lượng (kWh/m²) = Điện năng tiêu thụ trong năm / Diện tích sử dụng
- Tỷ lệ bảo trì kế hoạch (%) = Giờ bảo trì kế hoạch / Tổng giờ bảo trì × 100

Lập bảng nền cho từng cơ sở, tính mức sử dụng theo cả diện tích sàn lẫn thể tích vì chỉ nhìn mặt sàn sẽ bỏ sót chiều cao chưa dùng. Đặt dự báo sản lượng cạnh công suất để ước lượng thời điểm mỗi cơ sở bị nghẽn, rồi so các phương án bố trí lại, mở rộng, chuyển địa điểm.

### Lưu ý khi phân tích

- **Phân biệt công suất thiết kế với công suất vận hành hiệu quả.** Kho gần đầy tận dụng tốt mặt bằng nhưng thiếu chỗ trống để thao tác, nên việc cất hàng và soạn hàng chậm lại; ngưỡng cụ thể tùy loại hàng và cách vận hành.
- **So chi phí và điện năng** giữa các cơ sở cùng chức năng và cùng điều kiện khí hậu; kho lạnh không so với kho thường.
- **Mức sử dụng đo vào ngày thấp điểm** không phản ánh mùa cao điểm; nên báo cáo cả bình quân và đỉnh.
- **Tồn đọng an toàn và giấy phép** không xếp hạng theo hoàn vốn; chúng phải được xử lý trước.

### Định dạng kết quả đầu ra

Bản đồ nhiệt theo cơ sở và bốn chỉ tiêu, ô đỏ nhạt khi ngoài ngưỡng. Kèm biểu đồ công suất so với nhu cầu có ngày dự kiến nghẽn và danh sách tồn đọng an toàn, quy chuẩn.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Trung tâm phía Bắc quá đầy trong khi miền Trung còn dư hơn 40% vị trí"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): trung tâm phía Bắc đã dùng 93% số vị trí và chỉ 48% giờ bảo trì là theo kế hoạch; trung tâm miền Trung mới dùng 58%; trung tâm phía Nam có chi phí 110 nghìn đồng mỗi m² mỗi tháng và tiêu thụ 88 kWh mỗi m² mỗi năm, cao nhất trong ba nơi. Với sản lượng tăng 8% mỗi năm, trung tâm phía Bắc sẽ hết chỗ trong vòng một năm, trong khi mở rộng cần khoảng 9 tháng.

Mức sử dụng thấp ở một nơi và quá tải ở nơi khác gợi ý nên phân bổ lại khách hàng hoặc nhóm hàng giữa các trung tâm trước khi thuê thêm (PT 04). Thời gian mở rộng gần bằng thời gian còn lại trước khi hết chỗ nghĩa là quyết định phải được đưa ra ngay. Tỷ lệ bảo trì kế hoạch thấp báo hiệu rủi ro gián đoạn và chi phí dài hạn cao hơn.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, hạ tầng thuộc quy trình Orchestrate; điện năng gắn với nhóm chỉ số môi trường về năng lượng tiêu thụ.[28]
- Một bản tóm tắt khảo sát của Hội đồng Nghiên cứu và Giáo dục Kho vận (WERC) dẫn mức công suất sử dụng bình quân từ 90% trở lên ở nhóm kho dẫn đầu;[36] con số này đo việc tận dụng mặt bằng, cần đọc cùng năng suất soạn hàng chứ không dùng riêng làm mục tiêu.
- Nghị định 119/2025/NĐ-CP về kiểm kê khí nhà kính có hiệu lực từ 1/8/2025,[41] nên dữ liệu điện năng theo cơ sở cần được lưu ở mức đủ để kiểm kê.

### Kỹ thuật nâng cao

Lắp đo đếm điện theo khu vực (lạnh, chiếu sáng, sạc xe nâng) và dùng phát hiện bất thường để tìm tiêu thụ ngoài giờ. Mô phỏng bố trí kệ và lối đi trên bản sao số của kho trước khi thay đổi vật lý.

### Hành động cải thiện chỉ số

1. Bố trí lại kệ và mặt bằng trước khi thuê thêm diện tích.
2. Đưa các hệ thống trọng yếu của tòa nhà vào bảo trì phòng ngừa theo lịch.
3. Đóng ngay các tồn đọng an toàn và quy chuẩn, không chờ tính hoàn vốn.
4. Căn thời hạn thuê theo chiến lược mạng lưới và dự báo tăng trưởng; rà soát tình trạng, công suất hằng năm.

## PT 15. Bảo trì và hiệu suất thiết bị

Tên tiếng Anh: Equipment Maintenance and Utilization Analysis

### Mục tiêu phân tích

Đánh giá độ tin cậy, mức khai thác và chi phí bảo trì của thiết bị chuỗi cung ứng như xe nâng, băng tải, dây chuyền và đội xe, để biết nên bảo trì phòng ngừa, thay thế hay điều chuyển ở đâu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục thiết bị: tuổi, nguyên giá, vị trí, mức trọng yếu | Theo thiết bị | ERP, kế toán |
| Lệnh bảo trì: loại, thời lượng, phụ tùng, chi phí | Theo lệnh | CMMS, bảo trì |
| Dừng máy: bắt đầu, kết thúc, nguyên nhân | Theo sự kiện | MES |
| Giờ chạy, tốc độ chuẩn, sản lượng, phế phẩm | Theo thiết bị, ca | MES |
| Tồn kho và mức dùng phụ tùng | Theo phụ tùng | ERP, CMMS |

### Cách tính

- MTBF (giờ) = Tổng thời gian vận hành / Số lần hỏng
- MTTR (giờ) = Tổng thời gian sửa chữa / Số lần sửa
- OEE (%) = Mức sẵn sàng × Hiệu suất tốc độ × Tỷ lệ chất lượng × 100
- Tỷ lệ tuân thủ bảo trì phòng ngừa (%) = Số việc phòng ngừa hoàn thành đúng lịch / Số việc phòng ngừa theo lịch × 100

MTBF (Mean Time Between Failures) là thời gian trung bình giữa hai lần hỏng; MTTR (Mean Time To Repair) là thời gian sửa chữa trung bình; OEE (Overall Equipment Effectiveness) là hiệu suất thiết bị tổng thể. Xếp hạng thiết bị theo hậu quả khi hỏng, tính các chỉ số cho nhóm trọng yếu, rồi dùng Pareto để tách dừng máy do hỏng cơ khí, lỗi vận hành, thiếu phụ tùng và chờ đợi.

### Lưu ý khi phân tích

- **MTBF chia cho (MTBF + MTTR) là mức sẵn sàng nội tại**, chưa tính chuyển đổi sản phẩm, chờ phụ tùng hay chờ người. Mức sẵn sàng trong OEE tính trên toàn bộ thời gian kế hoạch nên thường thấp hơn.
- **Mốc 85% hay được gọi là đẳng cấp thế giới** là tích các mục tiêu của Nakajima cho sản xuất khối lượng lớn, không phải yêu cầu của tiêu chuẩn.[35] Nên so OEE của một thiết bị với chính nó theo thời gian.
- **Tốc độ chuẩn đặt thấp** làm hiệu suất tốc độ vượt 100% và che tổn thất.
- **Chi phí bảo trì** so với giá trị thay thế mới của tài sản, không so với giá trị sổ sách đã khấu hao.

### Định dạng kết quả đầu ra

Bản đồ nhiệt ba thành phần của OEE theo thiết bị. Kèm Pareto dừng máy theo nguyên nhân, biểu đồ chi phí bảo trì theo tuổi thiết bị và kế hoạch thay thế.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Chiết rót 2 có OEE thấp nhất vì mức sẵn sàng chỉ 64%"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): chuyền chiết rót 2 có OEE 56%, thấp nhất, với mức sẵn sàng 64%, tốc độ 90% và chất lượng 97%. Chuyền này có MTBF 32 giờ và MTTR 6 giờ, tức mức sẵn sàng nội tại khoảng 84%; phần chênh xuống 64% đến từ chuyển đổi sản phẩm và chờ phụ tùng. Tỷ lệ tuân thủ bảo trì phòng ngừa của nhà máy là 68%.

MTBF thấp chỉ về tình trạng thiết bị hoặc bảo trì phòng ngừa kém; MTTR cao chỉ về phụ tùng, kỹ năng hoặc chẩn đoán. Ở đây cả hai đều có vấn đề, nhưng tổn thất lớn hơn nằm ngoài hỏng hóc: thời gian chuyển đổi và chờ đợi. Thiết bị vừa có mức khai thác cao vừa kém tin cậy là tổ hợp cần xử lý gấp nhất, vì nó thường chính là điểm nghẽn (PT 26).

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Transform và gắn với hiệu quả sử dụng tài sản cố định (AM.1.2).[28] Cách tính OEE bằng tích ba thành phần được chuẩn hóa trong ISO 22400-2.[35]
- Chỉ số sản xuất ngành chế biến, chế tạo 11 tháng năm 2026 tăng 13,7%;[27] khi sản lượng tăng nhanh, thời gian dừng máy ngoài kế hoạch trở nên đắt hơn.
- Chưa có số liệu công khai về OEE theo ngành tại Việt Nam.

### Kỹ thuật nâng cao

Gắn cảm biến rung, nhiệt và dòng điện cho thiết bị trọng yếu để bảo trì theo tình trạng, và huấn luyện mô hình dự báo hỏng hóc khi đã có đủ lịch sử lỗi. Dùng trợ lý AI tra cứu sổ tay và lịch sử sửa chữa để rút ngắn thời gian chẩn đoán.

### Hành động cải thiện chỉ số

1. Lập lịch phòng ngừa cho mọi thiết bị trọng yếu, bắt đầu từ thiết bị dừng nhiều nhất.
2. Đào tạo người vận hành kiểm tra hằng ngày và xử lý sự cố cơ bản.
3. Giữ phụ tùng trọng yếu theo lịch sử hỏng và thời gian đặt hàng của nhà cung cấp.
4. Thay thế khi tổng chi phí sở hữu vượt thiết bị mới; điều chuyển hoặc thanh lý thiết bị ít dùng.

## PT 16. Hệ thống công nghệ và dữ liệu chuỗi cung ứng

Tên tiếng Anh: Supply Chain I.T. Systems and Data Analysis

### Mục tiêu phân tích

Đánh giá các hệ thống chuỗi cung ứng có được tích hợp, được dùng đúng, an toàn và cung cấp dữ liệu đáng tin cho quyết định hay không, từ đó xếp ưu tiên đầu tư công nghệ.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục hệ thống, sơ đồ kiến trúc và giao diện | Theo hệ thống, giao diện | ITSM, hồ sơ |
| Giấy phép, người dùng hoạt động, chức năng đang dùng | Theo hệ thống, tháng | ITSM, nhật ký hệ thống |
| Sự cố, thời gian ngừng, kết quả thử khôi phục | Theo sự cố | ITSM |
| Mẫu kiểm tra dữ liệu gốc: mã hàng, nhà cung cấp, khách hàng, vị trí | Theo bản ghi | ERP, WMS |
| Đánh giá an ninh mạng và lỗ hổng | Theo đợt | GRC, kiểm toán |
| Chi phí giấy phép, hỗ trợ, dự án | Theo hệ thống, năm | Kế toán, tài chính |

### Cách tính

- Tỷ lệ tích hợp (%) = Số giao diện tự động / Số giao diện cần có × 100
- Mức độ sử dụng (%) = Số người dùng hoạt động / Số người dùng được cấp phép × 100
- Độ chính xác dữ liệu gốc (%) = Số bản ghi đúng mọi trường trọng yếu / Số bản ghi được kiểm × 100
- Mức sẵn sàng hệ thống (%) = (Thời gian vận hành theo lịch − Thời gian ngừng ngoài kế hoạch) / Thời gian vận hành theo lịch × 100

Lập bản đồ hệ thống theo quy trình: hệ thống nào hỗ trợ bước nào, chỗ nào bảng tính lấp khoảng trống, chỗ nào dữ liệu bị nhập lại. Chọn mẫu bản ghi dữ liệu gốc và đối chiếu với thực tế (cân, đo, hợp đồng) theo danh sách trường trọng yếu đã thống nhất.

### Lưu ý khi phân tích

- **Trường trọng yếu phải được định nghĩa trước**: thời gian đặt hàng, số lượng đặt tối thiểu, đơn vị tính, quy cách đóng gói, trọng lượng. Một bản ghi chỉ đúng khi mọi trường này đúng.
- **Mức độ sử dụng thấp** thường là vấn đề quy trình hoặc đào tạo; thay phần mềm không giải quyết được.
- **Bản sao lưu chưa từng được khôi phục thử** không nên được coi là có.
- **Bảng tính chạy song song với hệ thống** là tín hiệu thiếu chức năng hoặc thiếu tin vào dữ liệu, cần ghi nhận chứ không cấm.

### Định dạng kết quả đầu ra

Biểu đồ thanh ngang có đường mục tiêu cho độ chính xác dữ liệu gốc theo đối tượng. Kèm bản đồ hệ thống có đánh dấu giao diện thủ công và bảng mức sử dụng, mức sẵn sàng, chi phí theo hệ thống.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Thời gian đặt hàng và mã hàng là hai nhóm dữ liệu gốc sai nhiều nhất"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): độ chính xác dữ liệu gốc đạt 98% với vị trí kho, 96% với khách hàng, 85% với nhà cung cấp, nhưng chỉ 80% với mã hàng và 68% với thời gian đặt hàng. Có 26 trong 42 giao diện cần có được tự động (62%); 142 trong 200 người dùng được cấp phép của hệ thống hoạch định đang hoạt động (71%).

Thời gian đặt hàng sai ở gần một phần ba bản ghi nghĩa là mọi tính toán điểm đặt hàng lại và tồn kho an toàn (PT 23) đang dựa trên dữ liệu sai. Dữ liệu gốc kém giới hạn lợi ích của bất kỳ dự án hoạch định nâng cao, tự động hóa hay AI nào. Một lộ trình công nghệ không có người chủ trì quy trình và lợi ích đo được chỉ là danh sách mua sắm.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, dữ liệu và công nghệ thuộc quy trình Orchestrate.[28]
- Việt Nam đặt mục tiêu giảm chi phí logistics thông qua chuyển đổi số và kết nối dữ liệu toàn chuỗi;[5] Bộ Công Thương cũng nêu yêu cầu sớm có bộ dữ liệu và đường cơ sở chính thức về chi phí logistics.[1]
- Chưa có số liệu công khai về chất lượng dữ liệu gốc của doanh nghiệp Việt Nam.

### Kỹ thuật nâng cao

Dựng lớp giám sát chất lượng dữ liệu gốc chạy hằng ngày với quy tắc kiểm tra tự động và điểm chất lượng theo người phụ trách. Thử nghiệm AI Agent cho một bài toán hẹp, ví dụ đề xuất cập nhật thời gian đặt hàng từ lịch sử nhận hàng, có người duyệt và có đường cơ sở đo được, trước khi mở rộng. Khi dữ liệu gốc đã sạch, có thể dựng trung tâm điều hành chuỗi cung ứng, nơi đơn hàng, tồn kho và chuyến xe được theo dõi trên cùng một màn hình kèm cảnh báo ngoại lệ.

### Hành động cải thiện chỉ số

1. Gán người phụ trách, tiêu chuẩn và mục tiêu chất lượng cho từng nhóm dữ liệu gốc.
2. Tự động hóa các giao diện thủ công gây nhiều lỗi hoặc chậm trễ nhất.
3. Khai thác tốt hệ thống hiện có bằng đào tạo và cấu hình trước khi mua hệ thống mới.
4. Đóng lỗ hổng an ninh nghiêm trọng và thử khôi phục ít nhất mỗi năm một lần.
