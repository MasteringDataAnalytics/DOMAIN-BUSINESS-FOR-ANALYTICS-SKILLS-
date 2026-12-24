# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, nhịp đọc số, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Hệ thống chứa dữ liệu · 4 Ba loại so sánh · 5 Chọn biểu đồ · 6 Nhịp đọc số theo cấp quản lý · 7 Cấp độ dữ liệu và lộ trình áp dụng · 8 Khác hàng tiêu dùng nhanh ở điểm nào · 9 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong chuỗi F&B nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Doanh thu | Trước hay sau thuế; trước hay sau giảm giá; gồm món tặng hay không | Doanh thu thuần: trước thuế, sau giảm giá cửa hàng chịu, không gồm món tặng | Riêng thuế 8% đã làm lệch 8%, cộng chương trình giảm giá có thể đảo thứ tự xếp hạng cửa hàng |
| Doanh thu giao hàng | Giá niêm yết; giá sau giảm; số tiền ứng dụng chuyển về sau hoa hồng | Sau giảm giá cửa hàng chịu, trước hoa hồng; hoa hồng ghi là phí kênh. Riêng PT 21, 23 dùng giá niêm yết làm mẫu số | Ghi số tiền chuyển về làm phí kênh biến mất và tỷ lệ nguyên liệu phình ra |
| Cửa hàng cũ (SSSG) | Ngưỡng 13 tháng (Chipotle), 15 tháng (Highlands Coffee) hoặc khác; tính theo tháng hay ngày khai trương[21][30] | Đủ 13 tháng, có doanh thu trọn ở cả hai kỳ, loại ngày sửa chữa ở cả hai kỳ; ghi rõ ngưỡng | Ngưỡng thấp kéo cả đà khai trương vào nhóm cũ |
| Lượt khách | Số hóa đơn; số người mỗi bàn; lượt vào cửa từ camera | Quán cà phê: số hóa đơn. Nhà hàng tại bàn: số người | Nhà hàng dùng hóa đơn làm khách sẽ thấy chi tiêu mỗi khách cao gấp nhiều lần |
| Giá vốn | Theo công thức (lý thuyết) hay theo kiểm kê (thực tế); có gồm bao bì không | Báo cả hai, gồm bao bì, tách món tặng và món nhân viên dùng | Chỉ có số lý thuyết thì không bao giờ thấy thất thoát |
| Lợi nhuận góp | Sau nguyên liệu; sau nguyên liệu và phí kênh | Giá trước thuế trừ nguyên liệu, bao bì, giảm giá, hoa hồng, phí thanh toán; chưa trừ nhân công, tiền thuê | Quên hoa hồng làm đơn giao hàng trông tốt hơn đơn tại chỗ |
| Lợi nhuận cửa hàng | Có hay không khấu hao, chi phí vùng, chi phí trước khai trương | Không gồm khấu hao, văn phòng, lãi vay, chi phí trước khai trương; ghi rõ khoản bị loại | Haidilao quốc tế trừ khấu hao, Chipotle không trừ;[28][30] đặt cạnh nhau là so sai |
| Chi phí nhân công | Lương; lương cộng bảo hiểm, thưởng, ăn ca | Toàn bộ chi phí cho nhân viên cửa hàng | Thiếu phần ngoài lương làm chi phí gốc thấp giả |
| Tiền thuê | Tiền thuê; gồm phí dịch vụ, điều hòa, giữ xe | Gồm phí dịch vụ; chia đều thời gian miễn phí | Phí ngoài tiền thuê có thể cộng thêm đáng kể |
| Ngày kinh doanh | Theo ngày dương lịch hay theo ca | Theo ca: hóa đơn sau nửa đêm thuộc ngày mở ca | Quán mở khuya bị lệch doanh thu cuối tuần sang ngày sau |

Bảng này là quy ước làm việc đề xuất của tác giả, không phải chuẩn bắt buộc của ngành.

## 2. Kiểm tra dữ liệu trước khi tính

1. **Mã cửa hàng và mã món**: cùng một món trên máy bán hàng và trên ứng dụng giao hàng phải về một mã; món đổi tên, đổi cỡ phải nối về mã gốc trước khi so theo thời gian.
2. **Hóa đơn hủy, món hủy, hóa đơn thử máy**: tách khỏi doanh thu và đếm riêng; tỷ lệ hủy cao bất thường ở một ca là tín hiệu cần xem.
3. **Kiểm kê**: tồn cuối kỳ trước phải bằng tồn đầu kỳ này; phiếu nhập chưa ghi làm giá vốn thực tế thấp giả.
4. **Hàng hủy bằng không**: thường là không ghi; đối chiếu với phần chênh giá vốn.
5. **Giờ phục vụ**: loại đơn có thời gian gần bằng không (bấm "xong" hàng loạt) và đơn quá dài (quên bấm), báo số đơn bị loại.
6. **Giờ công**: nhân viên chạy nhiều cửa hàng phải chia theo giờ thực tế; ca qua nửa đêm phải tính đúng ngày.
7. **Đối soát ứng dụng giao hàng**: phần giảm giá do ứng dụng tài trợ không phải chi phí của cửa hàng; đơn hủy sau khi làm món vẫn tốn nguyên liệu.
8. **Hội viên**: một người nhiều số điện thoại, nhân viên quét mã của mình cho khách vãng lai; lọc mã có số hóa đơn mỗi ngày cao bất thường.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một món trong hóa đơn, một dòng cho một ca của một nhân viên, một dòng cho một nguyên liệu ở một cửa hàng mỗi lần kiểm kê.

## 3. Hệ thống chứa dữ liệu

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| POS | Point of Sale, phần mềm bán hàng tại quầy | Hóa đơn, món, giá, giảm giá, giờ bán, hủy món |
| Bếp, bàn | Màn hình bếp, gọi món tại bàn, đặt bàn | Giờ gọi, giờ xong món, giờ mở và đóng bàn |
| Kho cửa hàng | Nhập, xuất, kiểm kê nguyên liệu | Tồn kho, định lượng công thức, hàng hủy |
| Ứng dụng giao hàng | Cổng đối tác của từng ứng dụng | Đơn, hoa hồng, khuyến mại, quảng cáo, đánh giá |
| CRM | Customer Relationship Management, quản lý hội viên | Hồ sơ hội viên, điểm, lịch sử mua |
| Xếp ca, nhân sự | Lịch ca, chấm công, bảng lương | Giờ công, vị trí, ngày vào, ngày nghỉ |
| Kế toán, ERP | Enterprise Resource Planning, hoạch định nguồn lực | Tiền thuê, giá mua, công nợ, tài sản |
| Bảng kiểm, đánh giá | Kiểm tra cửa hàng, đánh giá trực tuyến | Điểm vệ sinh, nhật ký nhiệt độ, sao, bình luận |

*Bảng 3.2. Các hệ thống chứa dữ liệu của chuỗi F&B.*

Hai việc cần làm trước mọi báo cáo là thống nhất **mã cửa hàng** và **mã món** giữa các hệ thống, để cùng một món trên máy bán hàng và trên ứng dụng giao hàng được đếm chung.

## 4. Ba loại so sánh

Một con số đứng một mình gần như không nói lên điều gì; luôn nói rõ đang so với mốc nào.

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Doanh thu tháng 2 năm nay so với tháng 2 năm trước | Tết rơi vào tháng khác nhau, số ngày cuối tuần khác nhau |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Doanh thu ngày của cửa hàng mới so với phương án mở cửa hàng | Kế hoạch lập khi chưa tính cửa hàng lân cận |
| Với nhóm tương đồng | Ở mức nào so với cửa hàng cùng loại? | Tỷ lệ nhân công so với các kiosk khác | So kiosk 25 m² với cửa hàng 150 m² |

*Bảng 3.3. Ba loại so sánh và bẫy thường gặp.*

## 5. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong tài liệu này | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp so với ngưỡng? | Thanh ngang xếp hạng, có đường mục tiêu | PT 03, 22 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 09, 27 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 04, 11, 12, 15, 24, 29 |
| Phần nào tạo ra mức tăng, mức giảm? | Thác nước, cột hai chiều | PT 01, 02, 06, 07, 17, 20, 23, 30 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 05, 19, 32 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 18, 21 |
| Hai giá trị của cùng một nhóm chênh nhau bao xa? | Quả tạ, khung nhỏ | PT 26, 31 |
| So các nhóm trên hai chỉ số? | Cột nhóm | PT 08, 14, 25 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 10, 13, 16, 28 |

*Bảng 3.4. Chọn loại biểu đồ theo câu hỏi.*

## 6. Nhịp đọc số theo cấp quản lý

Dữ liệu cửa hàng có từng phút, nhưng không phải chỉ số nào cũng cần xem mỗi ngày. Bảng dưới đây gợi ý nhịp đọc số để mỗi cuộc họp chỉ bàn những con số còn kịp thay đổi (nhận định của tác giả).

| Nhịp | Chỉ số nên xem | Người chủ trì | Quyết định có thể đưa ra |
|---|---|---|---|
| Trong ca | Đơn đang chờ, món sắp hết, số người có mặt (PT 10, 12, 14) | Quản lý ca | Đổi vị trí, tạm tắt món, gọi thêm người |
| Hằng ngày | Doanh thu theo giờ, giá trị hủy, đơn hủy (PT 04, 09) | Quản lý cửa hàng | Lượng chuẩn bị ngày mai, nhắc việc cho ca sau |
| Hằng tuần | Lượt khách, hóa đơn bình quân, chi phí gốc, phàn nàn (PT 02, 18, 27) | Quản lý vùng | Chọn cửa hàng cần xuống hỗ trợ |
| Hằng tháng | Lãi lỗ cửa hàng, lợi nhuận theo kênh, hội viên quay lại (PT 17, 21, 24) | Giám đốc vận hành, tài chính | Khuyến mại, giá, ngân sách marketing |
| Hằng quý | Cùng cửa hàng, thực đơn, đợt mở mới, danh mục cửa hàng (PT 01, 05, 29, 32) | Ban điều hành | Mở, sửa, dời, đóng cửa hàng; đổi thực đơn |

*Bảng 3.5. Nhịp đọc số gợi ý theo cấp quản lý. Nguồn: nhận định của tác giả.*

## 7. Cấp độ dữ liệu và lộ trình áp dụng

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân cấp độ là nhận định của tác giả, không phải chuẩn ngành.

### Chuỗi đang ở cấp độ nào?

Chuỗi F&B thường có dữ liệu bán hàng khá đầy đủ từ rất sớm, nhưng dữ liệu kho, giờ công và ứng dụng giao hàng lại rời rạc. Biết mình đang ở đâu giúp chọn đúng phân tích để làm trước.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Xuất bảng tính từ phần mềm bán hàng; mỗi phòng ban một con số doanh thu; kiểm kê cuối tháng | PT 01, 02, 04, 08, 17: cùng cửa hàng, lượt khách, khung giờ, giá vốn, lãi lỗ cửa hàng |
| 2. Chuẩn hóa | Mã cửa hàng, mã món thống nhất giữa bán hàng, giao hàng, kho; định nghĩa chung; báo cáo hằng tuần | Thêm PT 05, 07, 09, 12, 18, 19, 21, 24: thực đơn, khuyến mại, hủy, xếp ca, chi phí gốc, tiền thuê, kênh, giữ chân |
| 3. Dự báo và tối ưu | Dự báo theo giờ, đề xuất lượng chuẩn bị và lịch ca, mô phỏng mở cửa hàng | Thêm PT 06, 10, 20, 23, 26, 28, 29, 30, 32: độ nhạy giá, tồn kho, kịch bản, bán thêm, vòng đời khách, mạng lưới |

*Bảng 4.1. Ba cấp độ trưởng thành phân tích dữ liệu của chuỗi F&B. Nguồn: nhận định của tác giả.*

### Kế hoạch 90 ngày để hiểu domain F&B

1. **Ngày 1-30: đứng trong cửa hàng.** Làm trọn một ca sáng và một ca tối, theo một hóa đơn từ lúc gọi tới lúc giao món, xem quản lý kiểm kê và đặt hàng. Vẽ lại cây chỉ số nhóm A và nhóm E cho chính cửa hàng đó, ghi rõ mỗi con số nằm ở hệ thống nào và ai nhập.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 01, 02, 03, 08, 12, 17, 18, 21), viết định nghĩa, công thức, phạm vi, rồi xác nhận với vận hành, marketing và tài chính. Đặc biệt thống nhất doanh thu trước hay sau giảm giá, và ngưỡng tháng tuổi của cửa hàng cũ.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ lợi nhuận khu trung tâm giảm dù doanh thu tăng. Đi xuống cây chỉ số để tìm nguyên nhân, trình bày kết quả kèm một hành động đề xuất và cách đo sau bốn tuần.

**Hai vai trò, một ngôn ngữ**

Data Analyst tính đúng con số, Business User ra quyết định từ con số. Ở chuỗi F&B, Business User là quản lý cửa hàng, quản lý vùng, giám đốc vận hành, trưởng phòng marketing, người phát triển mạng lưới và giám đốc tài chính. Hai bên làm việc hiệu quả khi cùng hiểu một ca bán hàng diễn ra thế nào và mỗi bước để lại dữ liệu gì.

### Vai trò của AI trong phân tích chuỗi F&B

Đến năm 2027, AI có thể hỗ trợ chuỗi ở ba tầng: tự phát hiện bất thường (cửa hàng có giá vốn tăng đột ngột, món bị tắt vào giờ đông), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao lợi nhuận khu trung tâm tháng này giảm?") và hỗ trợ quyết định (đề xuất lượng chuẩn bị, lịch ca, nhóm khách nên nhận ưu đãi).

AI chỉ trả lời đúng khi chuỗi đã có định nghĩa chỉ số thống nhất. Nếu marketing tính doanh thu trước giảm giá còn tài chính tính sau giảm giá, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: với chuỗi F&B, nên làm tư duy phân tích, mã cửa hàng, mã món và định nghĩa chỉ số trước, rồi mới tới AI. Dữ liệu hội viên là dữ liệu cá nhân, nên một AI Agent hỏi đáp dữ liệu khách hàng cần được kiểm soát ai được xem dữ liệu nào và truy vết được mọi câu trả lời.

## 8. Khác hàng tiêu dùng nhanh ở điểm nào

FMCG (Fast-Moving Consumer Goods, hàng tiêu dùng nhanh) bán sản phẩm đóng gói qua nhà phân phối và điểm bán của người khác. Chuỗi F&B sản xuất và bán ngay tại cửa hàng của mình. Khác biệt này kéo theo cách phân tích khác hẳn.

| Khía cạnh | Chuỗi nhà hàng, cà phê | Hàng tiêu dùng nhanh |
|---|---|---|
| Đơn vị phân tích | Cửa hàng, ngày, khung giờ, ca | Mã sản phẩm, nhà phân phối, điểm bán, tháng |
| Dữ liệu gốc | Từng hóa đơn, từng món, theo phút | Lượng bán vào nhà phân phối, lượng bán ra điểm bán |
| Chỉ số trung tâm | Tăng trưởng cùng cửa hàng, lượt khách, hóa đơn bình quân, lợi nhuận cửa hàng | Độ phủ, thị phần, tốc độ bán, ngày tồn kho |
| Chi phí tại nơi bán | Doanh nghiệp tự gánh tiền thuê, nhân công, điện nước | Điểm bán gánh, doanh nghiệp trả chiết khấu và chi phí trưng bày |
| Nhịp ra quyết định | Theo giờ, ngày (ca, chuẩn bị hàng), theo quý (mở, đóng cửa hàng) | Theo tháng, quý (kế hoạch bán hàng, chương trình kênh) |
| Khách hàng | Biết từng hội viên qua ứng dụng, số điện thoại | Chủ yếu qua dữ liệu khảo sát, dữ liệu mẫu |

*Bảng 3.1. So sánh cách phân tích chuỗi F&B và hàng tiêu dùng nhanh. Nguồn: tổng hợp của tác giả.*

## 9. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|---|---|---|
| ADS | Average Daily Sales | Doanh thu bình quân ngày mỗi cửa hàng |
| AUV | Average Unit Volume | Doanh thu bình quân năm mỗi cửa hàng |
| CAC | Customer Acquisition Cost | Chi phí có một khách mới |
| CLV | Customer Lifetime Value | Giá trị vòng đời khách |
| CRM | Customer Relationship Management | Quản lý quan hệ khách hàng, hội viên |
| EBITDA | Earnings Before Interest, Taxes, Depreciation and Amortization | Lợi nhuận trước lãi vay, thuế và khấu hao |
| ERP | Enterprise Resource Planning | Hoạch định nguồn lực doanh nghiệp |
| F&B | Food and Beverage | Dịch vụ ăn uống |
| FMCG | Fast-Moving Consumer Goods | Hàng tiêu dùng nhanh |
| GTGT | Giá trị gia tăng | Thuế giá trị gia tăng |
| HACCP | Hazard Analysis and Critical Control Points | Phân tích mối nguy và điểm kiểm soát tới hạn |
| NPS | Net Promoter Score | Điểm sẵn lòng giới thiệu |
| POS | Point of Sale | Phần mềm bán hàng tại quầy |
| RevPASH | Revenue per Available Seat Hour | Doanh thu trên mỗi ghế mỗi giờ |
| RFM | Recency, Frequency, Monetary | Lần mua gần nhất, tần suất, chi tiêu |
| SSSG | Same-Store Sales Growth | Tăng trưởng doanh thu cùng cửa hàng |

*Bảng B.1. Thuật ngữ dùng trong tài liệu này.*

## Nguồn

- [21] [The Investor: Highlands Coffee posts strongest quarterly earnings in 2 years on robust same-store sales](https://theinvestor.vn/highlands-coffee-posts-strongest-quarterly-earnings-in-2-years-on-robust-same-store-sales-d17638.html)
- [28] [Super Hi International: Annual results announcement 2025](https://ir.superhiinternational.com/static-files/e91b2838-9704-47cc-9d12-a71337d52b9e)
- [30] [Chipotle: Fourth quarter and full year 2025 results](https://ir.chipotle.com/2026-02-03-CHIPOTLE-ANNOUNCES-FOURTH-QUARTER-AND-FULL-YEAR-2025-RESULTS)
