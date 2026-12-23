# Quy ước: định nghĩa, dữ liệu, bản đồ phân tích, công thức, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu · Bản đồ phân tích và mốc tham chiếu (từ Chương 3 của ebook) · Sổ tay công thức · Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Hành khách | Thông qua cảng; vận chuyển; khách của hãng Việt Nam; tổng thị trường | Khách vận chuyển của hãng, ghi rõ nội địa hay quốc tế | 121,6 triệu lượt thông qua cảng (11 tháng 2026) so với 70,5 triệu lượt thị trường vận chuyển (9 tháng) |
| Hệ số ghế | Bình quân các chặng; RPK/ASK toàn mạng | RPK/ASK | Bình quân đơn giản đánh trọng số sai chặng ngắn và chặng dài |
| Đúng giờ | Cất cánh hay hạ cánh; ngưỡng 15 phút; có tính chuyến hủy | Cất cánh trong 15 phút trên chuyến đã khai thác, ghi rõ | Cục Hàng không và Cirium cho số khác nhau vì khác định nghĩa |
| Doanh thu phụ trợ | Trên doanh thu vận tải hay tổng doanh thu | Ghi rõ mẫu số; đo thêm trên mỗi khách | 41% và 17,4% có thể cùng mô tả một hãng |
| CASK | Gồm hay không nhiên liệu; điều chỉnh độ dài chặng hay chưa | Báo cả CASK và CASK trừ nhiên liệu, ghi độ dài chặng bình quân | Chặng ngắn luôn có CASK cao hơn |
| Đội tàu | Tàu sở hữu, thuê khô, thuê ướt, nằm đất; hãng mẹ hay gồm hãng con | Tàu khai thác thương mại, ghi rõ loại hợp đồng | Số tàu của một hãng khác nhau giữa nguồn |
| Lợi nhuận | Vận tải hay gồm bán và thuê lại tàu; hợp nhất hay công ty mẹ | Tách lợi nhuận vận tải; ghi rõ phạm vi | Giao dịch tài sản làm lợi nhuận một năm tăng giả |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Loại chuyến**: chuyến thương mại, chuyến kỹ thuật, bay thuê chuyến, chuyến hủy, chuyển hướng phải tách.
2. **Khách**: khách miễn phí, đổi thưởng, nhân viên, trẻ em dưới 2 tuổi; khách nối chuyến đếm một hay hai lần.
3. **Khoảng cách**: dùng khoảng cách đại vòng tròn thống nhất giữa các chặng.
4. **Giờ**: giờ UTC và giờ địa phương; giờ block (rời bến tới đỗ) khác giờ bay (cất cánh tới hạ cánh).
5. **Doanh thu**: ngày bay hay ngày bán; vé chưa bay nằm ở doanh thu nhận trước; tiền tệ và tỷ giá.
6. **Nhiên liệu**: giá theo hợp đồng tra nạp tại từng sân bay, phụ phí, phần phòng ngừa giá.

## 3. Mã nối dữ liệu

```text
Lịch bay (số hiệu, ngày, chặng, loại tàu, cấu hình ghế) → Chuyến khai thác (số đăng ký tàu, giờ block, giờ bay, nhiên liệu, chậm và nguyên nhân)
   → Đặt chỗ và vé (mã đặt chỗ, hạng, giá, kênh bán) → Doanh thu theo ngày bay · Dịch vụ phụ trợ
      → Hành khách (mã hội viên, hạng thẻ) → Điểm thưởng (phát hành, đổi, hết hạn) · Khảo sát, khiếu nại
   → Tàu bay (số đăng ký) → Bảo dưỡng (lệnh công việc, giờ nằm đất, chi phí) · Hợp đồng thuê
```

Chỗ đứt thường gặp nhất là giữa hệ thống đặt chỗ, kiểm soát khởi hành và kế toán doanh thu (khác mã chuyến, khác ngày), và giữa chuyến khai thác với hệ thống bảo dưỡng (khác số đăng ký tàu khi đổi tàu). Giữ một dòng cho một chặng bay của một chuyến, một dòng cho một coupon vé, một dòng cho một lệnh bảo dưỡng.

## Chương 3. Bản đồ 40 phân tích

40 phân tích không phải là 40 báo cáo rời rạc. Chúng là các góc nhìn khác nhau vào cùng một hãng bay, đi từ mạng đường bay đến từng vòng quay tàu bay, từ giá vé đến từng lít nhiên liệu, và chỉ phát huy giá trị khi dùng chung dữ liệu và chung định nghĩa chỉ số.

### 3.1 Toàn cảnh 40 phân tích

| Nhóm | Các phân tích | Câu hỏi chung | Người dùng chính |
|---|---|---|---|
| A. Mạng đường bay và thị trường (01-07) | Hub, đường bay vệ tinh, lợi nhuận đường bay, mùa vụ, mở đường bay mới, đối thủ, quyền vận chuyển | Bay đi đâu và cạnh tranh ra sao? | Kế hoạch mạng bay, thương mại |
| B. Đội tàu bay và tài sản (08-12) | Khai thác đội bay, mua hay thuê, nhiên liệu theo loại tàu, bảo dưỡng, huấn luyện phi công | Tài sản đắt nhất có được khai thác hiệu quả không? | Kế hoạch đội bay, kỹ thuật |
| C. Hiệu quả vận hành (13-21) | Load factor, chi phí MRO (bảo dưỡng, sửa chữa, đại tu), đúng giờ, nguồn lực sân bay, tổ bay, cấu hình khoang, mặt đất, phục vụ mặt đất, lên tàu bay | Mỗi chuyến có đúng giờ và tiết kiệm không? | Khai thác, mặt đất |
| D. Doanh thu và lợi suất (22-27) | Định giá động, doanh thu phụ trợ, hàng hóa, lợi suất theo nhóm khách, dịch vụ trên tàu, chi phí đổi thưởng | Mỗi ghế mang về bao nhiêu? | Thương mại, quản trị doanh thu |
| E. Trải nghiệm và khách hàng thân thiết (28-29) | Trải nghiệm hành khách, hài lòng với chương trình hội viên | Khách có quay lại không? | Dịch vụ, marketing |
| F. Pháp lý, an toàn và môi trường (30-32) | Môi trường, thời tiết và dự phòng, an toàn và báo cáo sự cố | Hãng có tuân thủ và chịu rủi ro ra sao? | An toàn, pháp chế |
| G. Chi phí và tài chính (33-37) | Nhiên liệu và phòng ngừa giá, nợ và thuê tàu, chi phí theo sân bay và đường bay, tra nạp mang theo, gian lận vé | Mỗi ghế-km tốn bao nhiêu và rủi ro tài chính nằm ở đâu? | Tài chính, kiểm soát chi phí |
| H. Liên minh và đối tác (38-39) | Đánh giá liên danh, đóng góp và cộng hưởng của liên minh | Đối tác mang lại bao nhiêu giá trị? | Liên minh, thương mại |
| I. Công nghệ và chuyển đổi số (40) | Năng lực IT và chuyển đổi số | Nền công nghệ có đủ sức cho tăng trưởng không? | Công nghệ, ban điều hành |

**Bảng 3.1.** 40 phân tích theo 9 nhóm. Nguồn: khung Umbrex[U], MDA sắp xếp lại.

### 3.2 Mốc tham chiếu: khung gốc, số liệu quốc tế và bối cảnh Việt Nam

| Chỉ số | Số liệu quốc tế | Bối cảnh Việt Nam |
|---|---|---|
| Load factor | IATA công bố hằng tháng trong báo cáo thị trường hành khách; nên lấy bản mới nhất | Vietjet 86% (9 tháng 2025)[4] |
| Đúng giờ (OTP, On-Time Performance) | Vietnam Airlines xếp thứ 3 châu Á - Thái Bình Dương với 87,77% chuyến đến đúng giờ theo Cirium[44] | Toàn ngành 65,8% chuyến cất cánh đúng giờ năm 2025[45] |
| Giờ khai thác mỗi tàu bay mỗi ngày | Chưa có benchmark công khai cập nhật trong ebook | Vietnam Airlines 11,8 giờ năm 2025[46] |
| Doanh thu phụ trợ | Toàn thế giới khoảng 157 tỷ USD năm 2025[42] | Vietjet 41% doanh thu vận tải (9 tháng 2025)[4] |
| Biên lợi nhuận ròng | Toàn ngành 2,0% năm 2026 (dự báo)[6] | Theo VIRAC (công ty nghiên cứu thị trường), quý III/2026 khoảng 0,8% (Vietnam Airlines) và 1,5% (Vietjet)[25] |

**Bảng 3.2.** Mốc tham chiếu cho các chỉ số chính. Nguồn: như trích dẫn. Lưu ý CAAV đo đúng giờ lúc cất cánh, Cirium đo lúc đến.

### 3.3 Nên bắt đầu từ đâu?

Nhận định của tác giả: với hãng hàng không hoặc doanh nghiệp trong chuỗi hàng không mới xây năng lực phân tích, nên ưu tiên theo thứ tự sau:

1. **Chuẩn hóa định nghĩa chỉ số nền.** ASK, RPK, load factor, yield, RASK, CASK, đúng giờ theo cùng một quy ước (PT 13, PT 22, PT 35).
2. **Đo lợi nhuận đường bay.** Doanh thu và chi phí theo đường bay, quy tắc phân bổ chi phí minh bạch (PT 03, PT 35).
3. **Kiểm soát nhiên liệu và tỷ giá.** Độ nhạy chi phí theo giá nhiên liệu, chiến lược phòng ngừa (PT 10, PT 33, PT 36).
4. **Ổn định vận hành.** Đúng giờ theo chuỗi vòng quay, thời gian quay đầu, bảo dưỡng (PT 11, PT 15, PT 19).
5. **Mở rộng sang doanh thu phụ trợ, khách hàng và số hóa.** Phụ trợ, hội viên, kênh trực tiếp, nền tảng dữ liệu (PT 23, PT 29, PT 40).

> **ĐIỂM CẦN NHỚ**
> 40 phân tích chia thành 9 nhóm; mỗi nhóm có một Driver Tree cho thấy các chỉ số con cùng đẩy một kết quả chung.
> Nhiều chỉ số vận hành chưa có benchmark công khai cho Việt Nam; so với chính mình theo thời gian.
> Bắt đầu từ chuẩn hóa chỉ số nền và lợi nhuận đường bay trước khi mở rộng.

## Sổ tay công thức

| Nhóm | Chỉ số | Công thức |
|---|---|---|
| Nền | ASK | Số ghế cung ứng × Số km bay |
| Nền | RPK | Số khách trả tiền × Số km bay |
| Nền | Load factor | RPK / ASK × 100 |
| Nền | Yield | Doanh thu hành khách / RPK |
| Nền | RASK | Tổng doanh thu / ASK |
| Nền | CASK | Tổng chi phí hoạt động / ASK |
| Nền | Lợi nhuận hoạt động | ASK × (RASK - CASK) |
| Mạng bay | Biên lợi nhuận đường bay | (Doanh thu - Chi phí đường bay) / Doanh thu × 100 |
| Mạng bay | Thị phần đường bay | Khách của hãng / Tổng khách trên đường bay × 100 |
| Mạng bay | Load factor hòa vốn | CASK / Yield × 100 |
| Đội bay | Giờ khai thác mỗi tàu mỗi ngày | Tổng giờ bay / (Số tàu × Số ngày) |
| Đội bay | Tỷ lệ nằm đất | Ngày nằm đất / Ngày tàu trong đội bay × 100 |
| Đội bay | Tổng chi phí sở hữu | Giá mua + Bảo dưỡng + Khấu hao - Giá trị còn lại |
| Đội bay | Mức sử dụng buồng lái mô phỏng | Giờ đã dùng / Giờ khả dụng × 100 |
| Vận hành | OTP | Chuyến đúng giờ / Tổng chuyến × 100 |
| Vận hành | Tỷ lệ hủy chuyến | Chuyến hủy / Chuyến kế hoạch × 100 |
| Vận hành | Thời gian quay đầu bình quân | Tổng thời gian quay đầu / Số chuyến |
| Vận hành | Chi phí nằm đất | Giờ nằm đất × Doanh thu mất mỗi giờ |
| Doanh thu | Doanh thu phụ trợ mỗi khách | Doanh thu phụ trợ / Tổng khách |
| Doanh thu | Load factor hàng hóa | RTK / ACTK × 100 |
| Doanh thu | Doanh thu mỗi RTK | Doanh thu hàng hóa / RTK |
| Doanh thu | Tỷ lệ điểm không sử dụng | (Điểm phát hành - Điểm đã đổi) / Điểm phát hành × 100 |
| Khách hàng | NPS | Tỷ lệ người ủng hộ - Tỷ lệ người phản đối |
| Khách hàng | Tỷ lệ giữ chân hội viên | (Tổng hội viên - Hội viên rời bỏ) / Tổng hội viên × 100 |
| Môi trường | Phát thải mỗi chuyến | Nhiên liệu tiêu thụ × Hệ số phát thải |
| An toàn | Tỷ lệ sự cố | Số sự cố / Số chuyến × 10.000 |
| Tài chính | Độ nhạy chi phí nhiên liệu | Thay đổi chi phí năm / Thay đổi giá 1 USD/thùng |
| Tài chính | Tỷ lệ trả nợ và thuê | (Chi phí trả nợ + Tiền thuê) / Dòng tiền hoạt động × 100 |
| Tài chính | Tiết kiệm từ tankering | Chênh lệch giá × Nhiên liệu mang theo - Chi phí đốt thêm |
| Đối tác | Giá trị ròng của đối tác | Doanh thu tăng thêm + Chi phí tiết kiệm - Chi phí hợp tác |
| Công nghệ | Chi phí gián đoạn hệ thống | Giờ gián đoạn × Chi phí vận hành mỗi giờ |

**Bảng A.1.** Các công thức chính dùng trong ebook. Nguồn: khung Umbrex[U] và bổ sung của tác giả.

## Thuật ngữ

| Thuật ngữ | Giải thích |
|---|---|
| ACTK, RTK | Tấn-km hàng hóa cung ứng; tấn-km có doanh thu |
| Airport Collaborative Decision Making | Ra quyết định phối hợp tại sân bay giữa cảng, hãng và điều hành bay |
| AOG (Aircraft on Ground) | Tàu bay nằm đất không khai thác được |
| ASK, RPK | Ghế-km cung ứng; hành khách-km có doanh thu |
| Block hours | Giờ bay tính từ lúc rời vị trí đỗ đến lúc vào vị trí đỗ |
| CAAV | Cục Hàng không Việt Nam |
| CASK, RASK | Chi phí, doanh thu trên mỗi ghế-km cung ứng |
| Codeshare | Liên danh, một chuyến bay mang số hiệu của nhiều hãng |
| CORSIA | Cơ chế bù trừ và giảm phát thải carbon cho hàng không quốc tế |
| DCS (Departure Control System) | Hệ thống làm thủ tục và kiểm soát khởi hành |
| EI (Effective Implementation) | Chỉ số thực hiện hiệu quả trong đánh giá giám sát an toàn của ICAO |
| FFP (Frequent Flyer Program) | Chương trình khách hàng thân thiết của hãng bay |
| FSC, LCC | Hãng dịch vụ đầy đủ; hãng chi phí thấp |
| IATA, ICAO | Hiệp hội Vận tải Hàng không Quốc tế; Tổ chức Hàng không dân dụng quốc tế |
| Load factor | Hệ số sử dụng ghế, RPK / ASK |
| MRO | Bảo dưỡng, sửa chữa và đại tu tàu bay |
| NDC (New Distribution Capability) | Chuẩn phân phối mới của IATA để bán gói dịch vụ qua đại lý |
| O&D (Origin and Destination) | Cặp điểm đi - điểm đến thật của hành khách |
| OCC (Operations Control Center) | Trung tâm điều hành khai thác |
| OTP (On-Time Performance) | Tỷ lệ chuyến bay đúng giờ |
| PSS (Passenger Service System) | Hệ thống đặt chỗ, bán vé và dịch vụ hành khách |
| RMS (Revenue Management System) | Hệ thống quản trị doanh thu |
| SAF (Sustainable Aviation Fuel) | Nhiên liệu hàng không bền vững |
| Sale and leaseback | Bán tàu bay cho bên cho thuê rồi thuê lại |
| Slot | Giờ cất hạ cánh được phân bổ tại sân bay |
| SMS (Safety Management System) | Hệ thống quản lý an toàn |
| Tankering | Nạp thêm nhiên liệu ở sân bay giá rẻ để dùng cho chặng sau |
| Turnaround | Thời gian quay đầu của tàu bay giữa hai chuyến |
| Wet lease | Thuê ướt, thuê cả tàu bay lẫn tổ bay |
| Yield | Lợi suất, doanh thu hành khách trên mỗi RPK |
