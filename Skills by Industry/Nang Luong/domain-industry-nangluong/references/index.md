# Bảng tra 36 phân tích ngành năng lượng

Tìm theo câu hỏi kinh doanh, rồi mở `references/pt/PTnn.md`. Câu hỏi là một hiện tượng cần tìm nguyên nhân thì xem `diagnosis.md` trước. PT 19 và PT 28-33 do MDA xây dựng cho khâu thu tiền điện, lọc dầu và xăng dầu; các phân tích còn lại chọn từ khung của Umbrex.

## Nhóm A. Cung cầu và cân đối hệ thống điện

Khi nhu cầu lên cao nhất, ở đúng vùng và đúng giờ đó, hệ thống còn đủ điện không? Cây chỉ số: [groups/A.md](groups/A.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [01](pt/PT01.md) | Dự báo phụ tải và cân đối cung cầu | Tháng tới, mùa khô tới khách hàng sẽ dùng bao nhiêu điện, và dự báo của mình lệch ở đâu? | Sai số dự báo phụ tải (MAPE) = Bình quân \|Thực tế − Dự báo\| / Thực tế | Đường, có vùng tô hoặc đường ngưỡng |
| [02](pt/PT02.md) | Biên dự phòng công suất | Khi nhu cầu lên cao nhất, vùng nào còn đủ công suất dự phòng, vùng nào không? | Biên dự phòng công suất = (Khả dụng − Cực đại) / Cực đại | Thanh ngang xếp hạng, có đường ngưỡng |
| [03](pt/PT03.md) | Mức đủ nguồn theo mùa | Nếu gặp năm khô hạn, tháng nào thiếu nguồn và thiếu bao nhiêu? | Mức đủ nguồn theo mùa = Điện năng khả dụng / Nhu cầu | Cột nhóm |
| [04](pt/PT04.md) | Điều chỉnh và dịch chuyển phụ tải | Khách hàng nào có thể dời giờ dùng điện, và việc đó hạ được bao nhiêu MW giờ cao điểm? | Công suất giảm được = Phụ tải cơ sở − Phụ tải thực tế | Đường, có vùng tô hoặc đường ngưỡng |
| [05](pt/PT05.md) | Cơ cấu nguồn và mức đa dạng nhiên liệu | Doanh nghiệp đang phụ thuộc vào một loại nhiên liệu tới mức nào? | Mức tập trung nguồn (HHI) = Σ Bình phương tỷ trọng từng nguồn | Thanh xếp chồng |

## Nhóm B. Vận hành nhà máy điện

Nhà máy đang chạy hết khả năng chưa, và mỗi kWh tốn bao nhiêu nhiên liệu? Cây chỉ số: [groups/B.md](groups/B.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [06](pt/PT06.md) | Công suất và hệ số công suất | Nhà máy đang khai thác bao nhiêu phần trăm khả năng, và phần chưa dùng là do đâu? | Hệ số công suất = Sản lượng / (Công suất đặt × Số giờ) | Quả tạ |
| [07](pt/PT07.md) | Độ khả dụng và ngừng máy sự cố | Tổ máy ngừng bao nhiêu giờ ngoài kế hoạch, và nguyên nhân nào lặp lại? | Tỷ lệ ngừng sự cố (FOR) = Giờ sự cố / (Giờ sự cố + Giờ vận hành) | Pareto |
| [08](pt/PT08.md) | Suất hao nhiệt | Mỗi kWh đang tốn bao nhiêu nhiệt, và phần tiêu hao thêm đáng giá bao nhiêu tiền? | Suất hao nhiệt = Nhiệt lượng nhiên liệu / Sản lượng tinh | Đường, có vùng tô hoặc đường ngưỡng |
| [09](pt/PT09.md) | Chuỗi cung ứng nhiên liệu | Nguồn than, khí, dầu có đến đúng hạn, đúng chất lượng và đủ tồn kho không? | Số ngày tồn kho nhiên liệu = Tồn kho / Tiêu thụ bình quân ngày | Bản đồ nhiệt |

## Nhóm C. Thị trường điện và tài chính phát điện

Giá điện lên xuống từng giờ, vậy bao nhiêu lợi nhuận đã chắc chắn và bao nhiêu còn phụ thuộc vào thị trường? Cây chỉ số: [groups/C.md](groups/C.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [10](pt/PT10.md) | Hợp đồng mua bán điện và sản lượng hợp đồng | Tỷ lệ sản lượng hợp đồng hiện tại bảo vệ doanh thu tới đâu khi giá thị trường thay đổi? | Doanh thu hợp đồng và thị trường = Qc × Pc + (Qm − Qc) × FMP | Cột nhóm |
| [11](pt/PT11.md) | Dự báo giá thị trường điện | Giá thị trường điện các tháng tới sẽ đi thế nào, và mình tin dự báo tới mức nào? | Sai số dự báo giá = Bình quân chênh lệch tuyệt đối với giá thực tế | Đường, có vùng tô hoặc đường ngưỡng |
| [12](pt/PT12.md) | Rủi ro giá thị trường và phòng vệ | Nếu giá thị trường giảm 30%, lợi nhuận năm mất bao nhiêu? | Phần hở với giá thị trường = Sản lượng dự kiến − Sản lượng hợp đồng | Cột hai chiều |
| [13](pt/PT13.md) | Giá thành quy dẫn của điện | Loại nguồn nào cho giá thành mỗi kWh thấp nhất tính trên cả vòng đời? | Giá thành quy dẫn (LCOE) = Chi phí chiết khấu / Sản lượng chiết khấu | Thanh xếp chồng |
| [14](pt/PT14.md) | Tỷ suất lợi nhuận trên vốn đầu tư theo loại nguồn | Loại nguồn nào đang sinh lời cao hơn chi phí vốn? | ROIC = Lợi nhuận hoạt động sau thuế / Vốn đầu tư | Thanh ngang xếp hạng, có đường ngưỡng |

## Nhóm D. Lưới điện và khách hàng

Từ trạm biến áp tới công tơ của khách hàng, điện mất ở đâu, đứt ở đâu và tiền về có đủ không? Cây chỉ số: [groups/D.md](groups/D.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [15](pt/PT15.md) | Tổn thất điện năng | Điện mất đi ở đâu trên lưới, do kỹ thuật hay do đo đếm, sử dụng trái phép? | Tỷ lệ tổn thất điện năng = (Điện nhận − Thương phẩm) / Điện nhận | Thác nước |
| [16](pt/PT16.md) | Độ tin cậy cung cấp điện | Khách hàng mất điện bao lâu, vì nguyên nhân gì, và xử lý nguyên nhân nào trước? | SAIDI, SAIFI = Tổng phút (lần) mất điện / Tổng khách hàng | Pareto |
| [17](pt/PT17.md) | Mức mang tải và nghẽn lưới | Đường dây, trạm nào sắp quá tải và đang giữ lại bao nhiêu nguồn điện? | Mức mang tải = Công suất truyền / Giới hạn cho phép | Thanh ngang xếp hạng, có đường ngưỡng |
| [18](pt/PT18.md) | Phân tích dữ liệu công tơ và biểu đồ phụ tải | Từng nhóm khách hàng dùng điện theo giờ thế nào, và ai đang có dấu hiệu bất thường? | Hệ số phụ tải = Công suất bình quân / Công suất cực đại | Đường, có vùng tô hoặc đường ngưỡng |
| [19](pt/PT19.md) | Thu tiền điện và công nợ | Tiền điện nào thu chậm, thuộc nhóm khách hàng nào, và rủi ro mất vốn là bao nhiêu? | Tỷ lệ thu tiền = Số tiền thu / Số tiền phải thu | Thanh xếp chồng |

## Nhóm E. Năng lượng tái tạo và lưu trữ

Nắng gió có nhiều, vậy bao nhiêu điện thật sự bán được và vào giờ nào? Cây chỉ số: [groups/E.md](groups/E.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [20](pt/PT20.md) | Cắt giảm công suất năng lượng tái tạo | Nhà máy gió, mặt trời mất bao nhiêu sản lượng vì bị cắt giảm, và mất bao nhiêu tiền? | Tỷ lệ cắt giảm = Sản lượng bị giới hạn / Sản lượng khả phát | Cột nhóm |
| [21](pt/PT21.md) | Biến động công suất gió, mặt trời | Công suất gió, mặt trời thay đổi nhanh tới mức nào, và dự báo sai bao nhiêu? | Tốc độ thay đổi công suất = Công suất giờ sau − Công suất giờ trước | Đường, có vùng tô hoặc đường ngưỡng |
| [22](pt/PT22.md) | Hiệu quả đầu tư pin lưu trữ | Đầu tư pin lưu trữ có hoàn vốn không, và nguồn thu nào quyết định? | Thời gian hoàn vốn pin lưu trữ = Vốn đầu tư / Dòng tiền ròng năm | Thác nước |

## Nhóm F. Thăm dò, khai thác dầu khí

Mỏ còn bao nhiêu, đang cạn nhanh thế nào, và mỗi thùng dầu lấy lên tốn bao nhiêu? Cây chỉ số: [groups/F.md](groups/F.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [23](pt/PT23.md) | Trữ lượng và cơ sở tài nguyên | Doanh nghiệp còn bao nhiêu dầu khí khai thác được, và phần nào đã chắc chắn? | Số năm khai thác còn lại = Trữ lượng 2P / Sản lượng năm | Thanh xếp chồng |
| [24](pt/PT24.md) | Hệ số bù trữ lượng và hiệu quả thăm dò | Trữ lượng tăng thêm có bù được lượng đã khai thác không? | Hệ số bù trữ lượng (RRR) = Trữ lượng tăng thêm / Sản lượng khai thác | Đường, có vùng tô hoặc đường ngưỡng |
| [25](pt/PT25.md) | Sản lượng và tốc độ suy giảm | Mỏ đang suy giảm nhanh thế nào, và can thiệp giữ lại được bao nhiêu sản lượng? | Tốc độ suy giảm = (Cùng kỳ − Kỳ này) / Cùng kỳ | Đường, có vùng tô hoặc đường ngưỡng |
| [26](pt/PT26.md) | Chi phí khai thác mỗi thùng | Khai thác một thùng dầu tốn bao nhiêu, và khoản nào đang tăng nhanh nhất? | Chi phí khai thác = Chi phí vận hành tại mỏ / Sản lượng quy dầu | Thác nước |
| [27](pt/PT27.md) | Phân bổ vốn và kinh tế giếng | Đồng vốn tiếp theo nên dành cho sửa giếng, khoan thêm hay mở mỏ mới? | Hiệu quả vốn = NPV / Giá trị hiện tại của vốn | Phân tán |

## Nhóm G. Lọc dầu và kinh doanh xăng dầu

Từ một thùng dầu thô tới một lít xăng tại cột bơm, lợi nhuận nằm ở đâu và rủi ro giá nằm ở đâu? Cây chỉ số: [groups/G.md](groups/G.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [28](pt/PT28.md) | Biên lọc dầu | Mỗi thùng dầu thô chế biến mang về bao nhiêu, và bao nhiêu trong đó do giá tồn kho? | Biên lọc dầu gộp (GRM) = (Giá trị sản phẩm − Dầu thô) / Số thùng | Đường, có vùng tô hoặc đường ngưỡng |
| [29](pt/PT29.md) | Công suất vận hành và cơ cấu sản phẩm | Nhà máy lọc dầu có chạy đủ tải và cho ra đúng cơ cấu sản phẩm có giá trị cao không? | Công suất vận hành = Lượng chế biến / Công suất thiết kế | Thanh xếp chồng |
| [30](pt/PT30.md) | Tồn kho xăng dầu và rủi ro giá | Nếu giá xăng dầu giảm mạnh, lượng tồn kho hiện tại làm mất bao nhiêu tiền? | Lãi, lỗ giá trị tồn kho = Tồn kho × (Giá mới − Giá cũ) | Cột hai chiều |
| [31](pt/PT31.md) | Sản lượng mỗi cửa hàng xăng dầu | Cửa hàng nào bán đủ để có lãi, cửa hàng nào cần đổi cách vận hành? | Điểm hòa vốn cửa hàng = Chi phí cố định / Biên đóng góp mỗi m³ | Thanh ngang xếp hạng, có đường ngưỡng |
| [32](pt/PT32.md) | Hao hụt xăng dầu | Xăng dầu hao hụt ở khâu nào, và có vượt định mức không? | Tỷ lệ hao hụt = (Đầu vào − Đầu ra − Tồn tăng) / Đầu vào | Quả tạ |
| [33](pt/PT33.md) | Biên gộp và chi phí trên mỗi lít | Bán một lít xăng dầu còn lại bao nhiêu sau mọi chi phí? | Lợi nhuận mỗi lít = Biên gộp mỗi lít − Chi phí mỗi lít | Thác nước |

## Nhóm H. Phát thải, an toàn và rủi ro thời tiết

Những rủi ro không nằm trong báo cáo lãi lỗ hôm nay sẽ tốn bao nhiêu tiền vào ngày mai? Cây chỉ số: [groups/H.md](groups/H.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [34](pt/PT34.md) | Cường độ phát thải và hạn ngạch | Nhà máy phát thải bao nhiêu trên mỗi kWh, và có vượt hạn ngạch được giao không? | Cường độ phát thải = Phát thải / Sản lượng điện | Cột nhóm |
| [35](pt/PT35.md) | An toàn và rủi ro vận hành | Mức an toàn đang tốt lên thật hay chỉ là chưa ghi nhận đủ sự cố? | Tỷ lệ sự cố ghi nhận (TRIR) = Số sự cố × 200.000 / Giờ công | Đường, có vùng tô hoặc đường ngưỡng |
| [36](pt/PT36.md) | Rủi ro thời tiết và khả năng chống chịu | Tài sản nào dễ hư hại nhất nếu mùa bão hoặc mùa khô năm tới khắc nghiệt? | Tổn thất bình quân năm = Σ Xác suất × Tài sản phơi nhiễm × Mức hư hại | Bản đồ nhiệt |
