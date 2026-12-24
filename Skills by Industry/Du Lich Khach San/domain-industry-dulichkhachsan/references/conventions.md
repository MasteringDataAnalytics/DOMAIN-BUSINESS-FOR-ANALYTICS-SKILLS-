# Quy ước: định nghĩa, dữ liệu, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu · 4 Hệ thống chứa dữ liệu · 5 Ba loại so sánh · 6 Chọn biểu đồ · 7 Cấp độ dữ liệu và lộ trình 90 ngày · 8 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong khách sạn nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời. Cột cuối là phép tính minh họa, không phải số thống kê.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Phòng sẵn có | Tổng số phòng; trừ phòng hỏng; trừ cả phòng đóng dài hạn và phòng nhân viên | Mỗi khách sạn chọn một cách và giữ nguyên qua các kỳ; ghi riêng số phòng hỏng | 100 phòng, 10 phòng hỏng, bán 72: công suất là 72% hoặc 80% |
| Phòng bán | Có hay không tính phòng miễn phí, phòng nội bộ, phòng khách không đến nhưng đã thu tiền | Phòng có doanh thu; phòng miễn phí ghi riêng | Đưa phòng miễn phí vào mẫu số làm ADR thấp giả |
| ADR | Trước hay sau thuế GTGT, phí phục vụ; có hay không gồm bữa sáng | Trước thuế và phí, đã tách bữa sáng | Giá 2.000 gồm 10% thuế và bữa sáng 200 nghìn chỉ còn khoảng 1.618 |
| Doanh thu kênh | Ghi gộp trước hoa hồng, hay ghi ròng số kênh chuyển về | Ghi gộp, hoa hồng thành chi phí riêng | Kênh hoa hồng 20% trông có ADR thấp hơn 20% |
| Chi phí kênh | Hoa hồng trong hợp đồng, hay cả ưu đãi hiển thị, giảm giá thành viên, quảng cáo, phí thẻ | Tổng thực trả | Kênh trực tiếp trông như miễn phí |
| Kỳ của doanh thu | Ngày lưu trú, ngày đặt, ngày xuất hóa đơn | Ngày lưu trú; ngày đặt dùng cho nhịp đặt phòng | Lượt đặt tháng 12 cho Tết đẩy doanh thu sang nhầm quý |
| Tỷ lệ hủy | Trên lượt đặt hay đêm phòng; theo ngày đặt hay ngày đến; có tính khách không đến | Trên lượt đặt theo ngày đến; khách không đến ghi riêng | Kỳ chưa kết thúc luôn trông ít hủy hơn |
| Nhóm cạnh tranh | Khách sạn tự chọn, hay nhóm của đơn vị cung cấp dữ liệu | Danh sách cố định ít nhất một năm, ghi rõ tên nhóm | Chọn nhóm dễ thì RGI luôn trên 100 |
| GOP | Trước hay sau phí quản lý | Trước phí quản lý, phí thương hiệu, thuế đất, bảo hiểm | So hai khách sạn khác mô hình sở hữu sẽ sai |
| Chi phí thực phẩm | Nhập trong kỳ, hay tiêu dùng trong kỳ; có trừ suất nhân viên | Tồn đầu + nhập − tồn cuối − suất nhân viên | Tháng nhập hàng lễ trông như lãng phí |
| Khách du lịch | Lượt khách tới địa phương, lượt qua đêm, lượt nhập cảnh | Ghi đúng cách đếm của nguồn | Lượt khách trong ngày không tạo đêm phòng |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Trần công suất**: phòng bán không lớn hơn phòng sẵn có ở bất kỳ đêm nào. Vượt thường do phòng bán hai lần trong ngày hoặc phòng hỏng cập nhật muộn.
2. **Trạng thái đặt phòng**: loại lượt hủy, khách không đến khỏi đêm phòng đã ở; giữ lại bảng riêng để tính tỷ lệ hủy.
3. **Mã nguồn đặt phòng**: phần "Khác", "Khách vãng lai" lớn bất thường nghĩa là lễ tân chọn đại. Đối chiếu với báo cáo của kênh trước khi kết luận về cơ cấu.
4. **Lượt ở nối tiếp và đổi phòng**: cùng khách, ngày đi trùng ngày đến ở mã khác thì ghép lại, nếu không số đêm bình quân thấp giả.
5. **Giá bất thường**: ADR bằng 0, âm hoặc rất cao thường là phòng miễn phí, bút toán điều chỉnh, tiền phạt hủy.
6. **Lệch lịch**: số thứ Bảy trong tháng, Tết Âm lịch, ngày nghỉ bù, ngày khách sạn đóng một phần.
7. **Khớp ba nơi**: doanh thu phòng theo PMS, theo kênh và theo sổ cái phải khớp sau khi quy về cùng định nghĩa thuế và hoa hồng. Ghi rõ phần lệch còn lại.

## 3. Mã nối dữ liệu từ kênh bán tới sổ cái

Khách sạn thường có dữ liệu đặt phòng khá đầy đủ, nhưng kênh, ẩm thực, buồng phòng và kế toán nằm riêng. Chuỗi khóa tối thiểu:

```text
Mã đặt phòng của kênh
   → Mã đặt phòng PMS + ngày đặt + trạng thái
      → Đêm lưu trú (mã đặt phòng, số phòng, ngày lưu trú, hạng phòng, giá trước thuế)
         → Hóa đơn khách (POS nhà hàng, spa, giặt là ghi về số phòng + ngày)
         → Lượt dọn (số phòng + ngày, loại dọn, giờ bắt đầu, giờ xong)
         → Bộ phận và tài khoản kế toán theo USALI
```

Chỗ đứt thường gặp nhất là giữa mã của kênh và mã PMS khi khách đổi ngày, và giữa hóa đơn POS trả tiền mặt với số phòng. Giữ mỗi bảng ở một mức chi tiết: một dòng cho một đêm của một phòng, một dòng cho một món trong một hóa đơn, một dòng cho một lượt dọn. Thêm một bảng chụp số phòng đã đặt mỗi đêm, vì nhiều PMS chỉ giữ trạng thái hiện tại và không dựng lại được quá khứ.

## 4. Hệ thống chứa dữ liệu

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| PMS | Property Management System, quản lý khách sạn | Đặt phòng, giá, ngày đến, ngày đi, hóa đơn khách |
| CRS, quản lý kênh | Central Reservation System, đặt phòng tập trung và phân phối | Giá và phòng mở bán theo kênh, lượt đặt, lượt hủy |
| RMS | Revenue Management System, quản lý doanh thu | Dự báo, giá đề xuất, lịch sự kiện |
| Website, công cụ đặt phòng | Trang đặt phòng của khách sạn, công cụ phân tích truy cập | Lượt xem, lượt tìm, bước bỏ dở |
| POS | Point of Sale, bán hàng tại điểm | Món bán, giờ bán, số khách, giảm giá |
| CRM | Customer Relationship Management, quản lý khách hàng | Hồ sơ khách, hạng thành viên, lịch sử lưu trú |
| Đánh giá, khảo sát | Trang đánh giá và phiếu khảo sát sau lưu trú | Điểm số, bình luận, chủ đề khen chê |
| Buồng phòng, bảo trì | Phần mềm hoặc bảng phân công | Giờ dọn, trạng thái phòng, sự cố |
| Sự kiện | Phần mềm bán hàng sự kiện | Báo giá, lịch phòng họp, số khách |
| Kế toán, nhân sự | Sổ cái, bảng lương, chấm công | Chi phí theo bộ phận, giờ công |
| Dữ liệu thị trường, lịch bay | Nguồn bên ngoài | Công suất và giá nhóm cạnh tranh, số ghế bay |

Ở khách sạn nhỏ, một số hệ thống vẫn là bảng tính hoặc sổ giao ca.

## 5. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Đêm thứ Bảy tuần này so với đêm thứ Bảy cùng tuần năm trước | So theo ngày dương lịch làm lệch thứ và lệch Tết Âm lịch |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Số phòng đã đặt cho tháng 4 so với nhịp kế hoạch | Kế hoạch đặt theo công suất, không theo doanh thu trên phòng |
| Với nhóm cạnh tranh | Ở mức nào so với đối thủ? | Giá và công suất so với năm khách sạn cùng hạng, cùng khu vực | Chọn nhóm cạnh tranh quá dễ để trông tốt hơn |

## 6. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu hoặc hòa vốn | PT 08, 22, 24, 29 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 14, 21 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 02, 06, 13, 28, 34 |
| Phần nào tạo ra mức tăng, mức giảm, mất đi qua từng bước? | Thác nước, thanh hai chiều, phễu | PT 07, 09, 12, 26, 27, 30, 35 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 01, 16, 19, 23 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 03, 15, 36 |
| Trước và sau, hai phương án? | Quả tạ, khung nhỏ đặt cạnh nhau | PT 05, 10, 17, 25, 32 |
| So các nhóm trên hai chỉ số? | Cột nhóm | PT 04, 11, 18 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 20, 31, 33 |

Mỗi biểu đồ một ý, tiêu đề là câu kết luận. Không đặt hai nguồn khác cách đo trên cùng một trục.

## 7. Cấp độ dữ liệu và lộ trình 90 ngày

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân loại này là nhận định của tác giả, không phải chuẩn ngành.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Báo cáo từ PMS và bảng tính; mỗi bộ phận một định nghĩa công suất, giá phòng, doanh thu | PT 01, 02, 03, 14, 20: công suất và giá, RevPAR, kênh bán, điểm đánh giá, điểm bán ẩm thực |
| 2. Chuẩn hóa | PMS, POS, kênh bán và kế toán nối theo mã đặt phòng, ngày lưu trú; định nghĩa chỉ số thống nhất | Thêm PT 04, 06, 15, 17, 19, 27, 30, 35: khách đoàn, nhịp đặt, phân khúc, buồng phòng, thực đơn, chuẩn USALI, sự kiện, tour |
| 3. Dự báo và tối ưu | Dự báo nhu cầu có biến bên ngoài, giá linh hoạt, thử nghiệm có nhóm đối chứng | Thêm PT 05, 07, 12, 13, 25, 26, 34: số đêm, website, gói, sự kiện, căn hộ, mô hình sở hữu, ghế bay |

1. **Ngày 1-30: đi theo một lượt lưu trú.** Ngồi cùng bộ phận đặt phòng khi một lượt đặt vào hệ thống, đứng ở quầy lễ tân giờ cao điểm, đi cùng tổ buồng phòng một ca, xem hóa đơn khách được đóng. Vẽ lại cây chỉ số nhóm A và nhóm D cho chính khách sạn mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai nhập.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 01, 02, 03, 06, 14, 17, 20, 27), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với bộ phận doanh thu, vận hành và kế toán. Đặc biệt thống nhất phòng sẵn có, giá phòng trước thuế và cách tách bữa sáng.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ phần doanh thu giữ lại sau hoa hồng giảm trong quý vừa rồi. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu PMS, kênh bán và kế toán, trình bày kết quả cùng hành động đề xuất trước mùa cao điểm tiếp theo.

## 8. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|----|------------|------------|
| ACV | Airports Corporation of Vietnam | Tổng công ty Cảng hàng không Việt Nam |
| ADR | Average Daily Rate | Giá phòng bình quân |
| APEC | Asia-Pacific Economic Cooperation | Diễn đàn Hợp tác Kinh tế châu Á - Thái Bình Dương |
| ARI | Average Rate Index | Chỉ số giá so với nhóm cạnh tranh |
| CRM | Customer Relationship Management | Quản lý quan hệ khách hàng |
| CRS | Central Reservation System | Hệ thống đặt phòng tập trung |
| BI | Business Intelligence | Phân tích và báo cáo dữ liệu kinh doanh |
| FF&E | Furniture, Fixtures and Equipment | Nội thất, trang thiết bị |
| GMV | Gross Merchandise Value | Tổng giá trị giao dịch |
| GOP | Gross Operating Profit | Lợi nhuận hoạt động gộp |
| GOPPAR | Gross Operating Profit per Available Room | Lợi nhuận hoạt động gộp trên mỗi phòng sẵn có |
| GTGT | Giá trị gia tăng | Loại thuế tính trên phần giá trị tăng thêm |
| GPS | Global Positioning System | Hệ thống định vị toàn cầu |
| IoT | Internet of Things | Mạng thiết bị, cảm biến kết nối |
| MICE | Meetings, Incentives, Conferences, Exhibitions | Hội nghị, khen thưởng, hội thảo, triển lãm |
| MPI | Market Penetration Index | Chỉ số thâm nhập thị trường theo công suất |
| NPS | Net Promoter Score | Chỉ số giới thiệu |
| OTA | Online Travel Agency | Đại lý du lịch trực tuyến |
| PMS | Property Management System | Hệ thống quản lý khách sạn |
| POS | Point of Sale | Hệ thống bán hàng tại điểm |
| RevPAR | Revenue per Available Room | Doanh thu trên mỗi phòng sẵn có |
| RevPASH | Revenue per Available Seat Hour | Doanh thu trên mỗi ghế-giờ |
| RGI | Revenue Generation Index | Chỉ số RevPAR so với nhóm cạnh tranh |
| RMS | Revenue Management System | Hệ thống quản lý doanh thu |
| TRevPAR | Total Revenue per Available Room | Tổng doanh thu trên mỗi phòng sẵn có |
| USALI | Uniform System of Accounts for the Lodging Industry | Hệ thống tài khoản thống nhất ngành lưu trú |
