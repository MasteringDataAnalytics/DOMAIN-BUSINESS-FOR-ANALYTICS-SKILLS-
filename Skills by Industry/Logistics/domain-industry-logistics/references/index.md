# Bảng tra 45 phân tích ngành logistics, vận tải và cảng biển

Tìm theo câu hỏi kinh doanh, rồi mở `references/pt/PTnn.md`. Câu hỏi là một hiện tượng cần tìm nguyên nhân thì xem `diagnosis.md` trước. PT 41-45 do MDA biên soạn thêm cho cảng và tàu, các phân tích còn lại dựa trên khung của Umbrex.

## Nhóm A. Mạng lưới vận tải và tuyến

Hàng đang đi qua mạng lưới nào, trên phương tiện nào, và mỗi km chạy có đáng tiền không? Cây chỉ số: [groups/A.md](groups/A.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [01](pt/PT01.md) | Mạng lưới và mức sử dụng năng lực | Kho, bãi, tuyến nào đang quá tải, nơi nào đang bỏ trống, và có cần mở thêm điểm mới không? | Mức sử dụng năng lực = Năng lực đã dùng / Năng lực khai thác được | Thanh ngang xếp hạng, có đường ngưỡng |
| [02](pt/PT02.md) | Lựa chọn và so sánh hiệu quả nhà vận tải | Nhà vận tải nào thật sự rẻ sau khi tính cả trễ hẹn, hư hỏng và bỏ chuyến? | Chi phí thật mỗi chuyến = Cước + Chi phí trễ, hư hỏng, thay xe | Bản đồ nhiệt |
| [03](pt/PT03.md) | Năng lực giao hàng chặng cuối | Bao nhiêu đơn giao được ngay lần đầu, và khu vực nào đang làm đội chi phí mỗi đơn? | Tỷ lệ giao thành công lần đầu = Đơn giao thành công lần đầu / Đơn đã đi giao | Thanh xếp chồng |
| [04](pt/PT04.md) | Quản lý rơ moóc rời và đội rơ moóc dùng chung | Đầu kéo đang mất bao nhiêu giờ chờ xếp dỡ, và để lại rơ moóc có giúp chạy thêm chuyến không? | Số chuyến mỗi đầu kéo mỗi ngày = Tổng chuyến / Số đầu kéo hoạt động | Quả tạ, khung nhỏ trước và sau |
| [05](pt/PT05.md) | Kéo container và kết nối đường sắt, đường thủy | Đi thẳng bằng đường bộ hay kết hợp sà lan, đường sắt thì tổng chi phí thấp hơn, và đổi lại mất bao nhiêu thời gian? | Tổng chi phí cửa tới cảng = Kéo ngắn + Nâng hạ + Chặng chính + Phí khác | Thanh xếp chồng |
| [06](pt/PT06.md) | Hoạch định tuyến trục chính | Tuyến trục nào đang lệch tải giữa chiều đi và chiều về, và nên đổi lịch, đổi cỡ xe hay ghép tuyến? | Hệ số chất tải = Tải thực chở / Tải trọng hoặc thể tích cho phép | Cột, cột nhóm |
| [07](pt/PT07.md) | Giao nhận quốc tế và khoảng trống năng lực điều phối | Khách hàng cần những dịch vụ nào mà doanh nghiệp chưa làm được, và khoảng trống nào đáng đầu tư trước? | Khoảng trống năng lực có trọng số = (Mức yêu cầu − Mức hiện có) × Tỷ trọng doanh thu | Quả tạ, khung nhỏ trước và sau |
| [08](pt/PT08.md) | Gom hàng và hợp nhất trên đường vận chuyển | Gom nhiều lô nhỏ về một điểm rồi giao một lần có rẻ hơn giao riêng, và có làm chậm đơn không? | Tiết kiệm nhờ gom = (Chi phí giao riêng − Chi phí khi gom) / Chi phí giao riêng | Thác nước, phễu |
| [09](pt/PT09.md) | Vận tải biển và đối tác giao nhận đường biển | Hãng tàu, đối tác gom hàng nào vừa đúng lịch vừa có giá hợp lý trên từng tuyến? | Tỷ lệ tàu đúng lịch = Chuyến đến trong khoảng cho phép / Tổng số chuyến | Phân tán |
| [10](pt/PT10.md) | Hợp tác chiều về và ghép hàng liên ngành | Bao nhiêu phần trăm km đang chạy không có hàng, và có thể tìm hàng chiều về từ ngành nào? | Tỷ lệ km rỗng = Km chạy không hàng / Tổng km chạy | Quả tạ, khung nhỏ trước và sau |

## Nhóm B. Kho bãi và hoàn tất đơn hàng

Mỗi pallet, mỗi dòng hàng đi qua kho tốn bao nhiêu giờ công và bao nhiêu mét vuông? Cây chỉ số: [groups/B.md](groups/B.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [11](pt/PT11.md) | Xếp dỡ tại cửa kho và đặt lịch hẹn | Xe đang chờ ở cửa kho bao lâu, dồn vào khung giờ nào, và lịch hẹn có được tuân thủ không? | Thời gian xe tại kho = Giờ ra cổng − Giờ vào cổng | Cột, cột nhóm |
| [12](pt/PT12.md) | Vị trí hàng và sơ đồ kho | Mã hàng bán chạy có đang nằm đúng chỗ, và người lấy hàng đi bộ bao xa cho mỗi dòng hàng? | Dòng hàng mỗi giờ công = Tổng dòng hàng đã lấy / Tổng giờ công lấy hàng | Quả tạ, khung nhỏ trước và sau |
| [13](pt/PT13.md) | Trung chuyển thẳng không lưu kho | Bao nhiêu phần trăm hàng đi thẳng từ cửa nhập sang cửa xuất trong ngày, và hàng của khách nào đang nằm lại? | Tỷ lệ ra trong 12 giờ = Pallet rời kho trong 12 giờ / Pallet nhận để trung chuyển | Thanh xếp chồng |
| [14](pt/PT14.md) | Đóng gói, dán nhãn và ghép bộ | Dịch vụ đóng gói, ghép bộ đang lãi hay lỗ trên từng bộ, và khoản nào ăn mòn lợi nhuận? | Lợi nhuận mỗi bộ = Đơn giá − Chi phí nhân công, vật tư, làm lại, mặt bằng | Thác nước, phễu |
| [15](pt/PT15.md) | Pallet và container dùng chung | Pallet đang thất lạc ở đâu, và nên sở hữu, thuê hay dùng chung? | Tỷ lệ thất thoát pallet = Pallet không quay về / Pallet đã giao đi | Thanh ngang xếp hạng, có đường ngưỡng |

## Nhóm C. Công nghệ và dữ liệu

Dữ liệu có đang chạy nhanh bằng hàng hóa, và khoản đầu tư công nghệ có thật sự tạo ra tiền không? Cây chỉ số: [groups/C.md](groups/C.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [16](pt/PT16.md) | Tích hợp hệ thống và trao đổi dữ liệu điện tử | Bao nhiêu chứng từ còn phải nhập tay, và loại chứng từ nào nên tự động hóa trước? | Tỷ lệ chứng từ tự động = Chứng từ xử lý không cần nhập tay / Tổng chứng từ | Thanh ngang xếp hạng, có đường ngưỡng |
| [17](pt/PT17.md) | Theo dõi hành trình theo thời gian thực | Giờ đến dự kiến báo cho khách lệch thực tế bao nhiêu phút, và sự cố được phát hiện trước hay sau khi khách gọi? | Sai số giờ đến dự kiến = Trị tuyệt đối (Giờ đến thực tế − Giờ đến dự kiến) | Đường, có vùng tô hoặc đường ngưỡng |
| [18](pt/PT18.md) | Mức trưởng thành của phân tích và báo cáo | Đội ngũ đang dừng ở mức làm báo cáo hay đã dùng dữ liệu để ra quyết định, và nên nâng khía cạnh nào trước? | Điểm trưởng thành phân tích = Trung bình có trọng số điểm các khía cạnh | Quả tạ, khung nhỏ trước và sau |
| [19](pt/PT19.md) | Sàn ghép hàng và chợ vận tải số | Tìm xe qua sàn số có nhanh hơn, rẻ hơn mà vẫn giữ được chất lượng so với nhà xe quen không? | Thời gian tìm được xe = Giờ xe xác nhận − Giờ phát lệnh | Bản đồ nhiệt |
| [20](pt/PT20.md) | Triển khai hệ thống quản lý vận tải và hiệu quả đầu tư | Khoản đầu tư vào TMS bao giờ hoàn vốn, và lợi ích nào đã thật sự thu được? | Thời gian hoàn vốn = Quý đầu tiên có dòng tiền lũy kế ≥ 0 | Đường, có vùng tô hoặc đường ngưỡng |

## Nhóm D. Hợp đồng và cấu trúc giá

Hợp đồng nào đang thật sự có lãi, và ai chịu phần rủi ro khi chi phí biến động? Cây chỉ số: [groups/D.md](groups/D.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [21](pt/PT21.md) | Hợp đồng và cấu trúc giá | Hợp đồng nào sẽ lỗ nếu giá dầu tăng, và điều khoản nào đang bảo vệ biên lợi nhuận? | Biên đóng góp hợp đồng = (Doanh thu − Chi phí trực tiếp) / Doanh thu | Cột, cột nhóm |
| [22](pt/PT22.md) | Dịch vụ riêng và dịch vụ dùng chung | Từ sản lượng nào thì kho, xe dành riêng rẻ hơn dùng chung cho một khách hàng? | Sản lượng hòa vốn = Chi phí cố định riêng / (Đơn giá chung − Chi phí biến đổi riêng) | Đường, có vùng tô hoặc đường ngưỡng |
| [23](pt/PT23.md) | Thưởng hiệu quả và chia sẻ lợi ích | Phần tiết kiệm tạo ra cho khách là bao nhiêu, được xác nhận thế nào và chia ra sao? | Tiết kiệm được xác nhận = Chi phí gốc đã điều chỉnh − Chi phí thực tế | Thác nước, phễu |
| [24](pt/PT24.md) | Môi giới vận tải tự làm hay thuê ngoài | Từ bao nhiêu chuyến mỗi tháng thì tự xây đội môi giới vận tải có lợi hơn thuê ngoài? | Lãi ròng mỗi chuyến môi giới = Giá bán − Giá mua − Chi phí vận hành mỗi chuyến | Cột, cột nhóm |

## Nhóm E. Dịch vụ giá trị gia tăng

Dịch vụ thêm quanh việc vận chuyển và lưu kho có đang tạo ra lợi nhuận, hay chỉ tạo thêm việc? Cây chỉ số: [groups/E.md](groups/E.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [25](pt/PT25.md) | Dịch vụ giá trị gia tăng và logistics ngược | Hàng hoàn về được kiểm nhanh tới đâu, và bao nhiêu phần quay lại bán được? | Tỷ lệ hàng hoàn bán lại được = Hàng nhập lại bán được / Hàng hoàn đã nhận | Thác nước, phễu |
| [26](pt/PT26.md) | Hoàn tất đơn đa kênh và thương mại điện tử | Kho chịu được bao nhiêu đơn một ngày trong đợt khuyến mại, và mất mấy ngày để giải tỏa tồn đọng? | Đơn tồn đọng cuối ngày = Tồn đọng hôm trước + Đơn mới − Đơn đã xử lý | Đường, có vùng tô hoặc đường ngưỡng |
| [27](pt/PT27.md) | Kho nhiều khách hàng và hiệu ứng gộp | Gộp nhiều khách vào một kho tiết kiệm được bao nhiêu chỗ, và nên ghép khách nào với khách nào? | Mức tiết kiệm nhờ gộp = (Tổng đỉnh riêng lẻ − Đỉnh khi gộp) / Tổng đỉnh riêng lẻ | Thanh ngang xếp hạng, có đường ngưỡng |
| [28](pt/PT28.md) | Giao hàng vào nhà máy và đúng thời điểm | Vì sao xe giao sai khung giờ của nhà máy, và nguyên nhân nào gây nhiều lần trễ nhất? | Tỷ lệ giao đúng khung giờ, đủ hàng = Chuyến đúng khung giờ và đủ hàng / Tổng chuyến | Pareto |

## Nhóm F. Tuân thủ thương mại

Lô hàng nào có thể bị giữ lại, và mỗi lần bị giữ tốn bao nhiêu? Cây chỉ số: [groups/F.md](groups/F.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [29](pt/PT29.md) | Hải quan và tuân thủ thương mại | Nhóm hàng nào hay bị kiểm tra, vì sao, và mất bao lâu để thông quan? | Tỷ lệ tờ khai luồng xanh = Tờ khai luồng xanh / Tổng tờ khai | Thanh xếp chồng |
| [30](pt/PT30.md) | Hàng kiểm soát nhiệt độ và hàng đặc biệt | Nhiệt độ có được giữ suốt hành trình không, và bị vượt ngưỡng ở đâu, trong bao lâu? | Tỷ lệ thời gian đúng nhiệt độ = Số phút trong ngưỡng / Tổng số phút hành trình | Đường, có vùng tô hoặc đường ngưỡng |
| [31](pt/PT31.md) | Hàng nguy hiểm và hàng có quy định riêng | Loại hàng nguy hiểm nào đang có rủi ro cao nhất, và rủi ro nằm ở khâu khai báo, đóng gói, vận chuyển hay lưu kho? | Điểm rủi ro theo khâu = Khả năng xảy ra × Mức độ hậu quả | Bản đồ nhiệt |
| [32](pt/PT32.md) | Doanh nghiệp ưu tiên và an ninh chuỗi cung ứng | Doanh nghiệp còn thiếu điều kiện nào để đạt chứng nhận ưu tiên, và lợi ích có đủ lớn không? | Mức sẵn sàng theo tiêu chí = Yêu cầu đã đạt có bằng chứng / Tổng yêu cầu | Thanh ngang xếp hạng, có đường ngưỡng |
| [33](pt/PT33.md) | Phân loại hàng hóa và khối lượng tính cước | Hàng nào đang bị tính cước theo thể tích thay vì cân nặng, và đóng gói lại có giảm được cước không? | Khối lượng tính cước = Số lớn hơn giữa cân nặng thực và cân nặng quy đổi | Quả tạ, khung nhỏ trước và sau |

## Nhóm G. Chống chịu và nhân lực

Nếu một cảng ngừng, một tuyến đứt hay thiếu lái xe, doanh nghiệp còn giữ được bao nhiêu doanh thu? Cây chỉ số: [groups/G.md](groups/G.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [34](pt/PT34.md) | Khả năng chống chịu và đa dạng hóa địa lý | Kịch bản gián đoạn nào vượt quá khả năng chịu đựng, và cần phương án dự phòng ở đâu? | Khoảng cách chống chịu = Thời gian khôi phục − Thời gian chịu đựng tối đa | Cột, cột nhóm |
| [35](pt/PT35.md) | Năng lực xuyên biên giới và đa vùng | Tuyến sang nước láng giềng mất thời gian ở chặng nào, và có đủ nhanh để bán dịch vụ cam kết không? | Tỷ trọng thời gian chờ = (Giờ chờ cửa khẩu + Giờ thủ tục) / Tổng thời gian | Thanh xếp chồng |
| [36](pt/PT36.md) | Giữ chân lái xe và chủ xe hợp tác | Lái xe nghỉ việc nhiều nhất ở giai đoạn nào, vì sao, và mỗi lần thay người tốn bao nhiêu? | Tỷ lệ nghỉ việc quy năm = Số người nghỉ / Số người bình quân, quy về 12 tháng | Thanh ngang xếp hạng, có đường ngưỡng |

## Nhóm H. Tối ưu chi phí và hiệu quả

Tiền vận chuyển đang rò rỉ ở phương thức, ở hóa đơn, ở phụ phí hay ở những km không có hàng? Cây chỉ số: [groups/H.md](groups/H.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [37](pt/PT37.md) | Cơ cấu phương thức và chi phí vận tải | Lô hàng nào đang đi đường bộ mà có thể chuyển sang đường biển ven bờ hoặc đường sắt? | Chi phí mỗi tấn theo phương thức = Tổng chi phí cửa tới cửa / Số tấn | Phân tán |
| [38](pt/PT38.md) | Kiểm tra và thanh toán hóa đơn cước | Hóa đơn cước sai bao nhiêu, sai ở đâu, và bao nhiêu tiền chưa thu hồi được? | Tỷ lệ sai lệch hóa đơn = Giá trị tính sai / Tổng giá trị hóa đơn cước | Pareto |
| [39](pt/PT39.md) | Phụ phí và phí phát sinh | Phụ phí nào đang tăng nhanh nhất, do ai gây ra, và bao nhiêu phần thu lại được từ khách? | Tỷ lệ thu lại phụ phí = Phụ phí thu lại từ khách / Phụ phí đã trả | Quả tạ, khung nhỏ trước và sau |
| [40](pt/PT40.md) | Chuyến nối liên tục và vòng xe khép kín | Nối chuyến thế nào để mỗi xe có hàng nhiều hơn mà không vượt giờ lái cho phép? | Doanh thu mỗi xe mỗi ngày = Tổng doanh thu chuyến / (Số xe × Số ngày) | Quả tạ, khung nhỏ trước và sau |

## Nhóm I. Khai thác cảng biển và tàu

Mỗi giờ cầu bến, mỗi lượt cẩu và mỗi chỗ trên tàu đang tạo ra bao nhiêu tiền? Cây chỉ số: [groups/I.md](groups/I.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [41](pt/PT41.md) | Mức sử dụng cầu bến | Cầu bến đang bận bao nhiêu phần trăm thời gian, và khi nào tàu bắt đầu phải chờ? | Tỷ lệ chiếm dụng cầu bến = Giờ cầu có tàu / Giờ cầu có thể khai thác | Đường, có vùng tô hoặc đường ngưỡng |
| [42](pt/PT42.md) | Năng suất xếp dỡ và thời gian tàu ở cảng | Tàu ở cảng bao nhiêu giờ, phần nào thật sự làm hàng, và cẩu có đang chạy đúng năng suất không? | Số lượt mỗi giờ cẩu = Tổng lượt nâng hạ / Tổng giờ cẩu hoạt động | Thác nước, phễu |
| [43](pt/PT43.md) | Thời gian quay vòng xe tại cổng và bãi | Xe lấy hoặc trả một container mất bao lâu, và thời gian mất ở cổng hay trong bãi? | Thời gian quay vòng xe = Giờ ra cổng − Giờ bắt đầu xếp hàng ngoài cổng | Thanh xếp chồng |
| [44](pt/PT44.md) | Hiệu quả khai thác tàu container | Mỗi TEU chở trên tàu lãi bao nhiêu, và cần lấp đầy bao nhiêu phần trăm để hòa vốn? | Lợi nhuận mỗi TEU chở = Doanh thu mỗi TEU − Chi phí chuyến / Số TEU chở | Thác nước, phễu |
| [45](pt/PT45.md) | Doanh thu và cơ cấu hàng trên mỗi TEU qua cảng | Vì sao sản lượng tăng mà doanh thu mỗi TEU giảm, và loại hàng nào đáng ưu tiên cầu bến? | Doanh thu mỗi TEU = Doanh thu khai thác cảng / Số TEU qua cảng | Thanh xếp chồng |
