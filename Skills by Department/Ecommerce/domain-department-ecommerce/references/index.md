# Bảng tra 40 phân tích phòng Thương mại điện tử

Tìm theo câu hỏi kinh doanh, rồi mở `references/pt/PTnn.md`. Câu hỏi là một hiện tượng cần tìm nguyên nhân thì xem `diagnosis.md` trước.

## Nhóm A. Lưu lượng và phễu chuyển đổi

Bao nhiêu người nhìn thấy sản phẩm, bao nhiêu người mua, và họ rơi rụng ở bước nào? Cây chỉ số: [groups/A.md](groups/A.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [01](pt/PT01.md) | Phễu chuyển đổi theo từng bước | Khách đang rơi rụng nhiều nhất ở bước nào của phễu mua hàng? | Tỷ lệ bước i (%) = Số người ở bước i / Số người ở bước i − 1 × 100 | Phễu |
| [02](pt/PT02.md) | Tỷ lệ chuyển đổi theo kênh và thiết bị | Nguồn khách và kênh nào đang chuyển thành đơn tốt nhất? | CR theo kênh, nguồn (%) = Đơn đặt từ kênh, nguồn / Người xem sản phẩm từ kênh, nguồn × 100 | Bản đồ nhiệt |
| [03](pt/PT03.md) | Bỏ giỏ hàng và rơi rụng ở bước thanh toán | Vì sao khách đã thêm vào giỏ lại không thanh toán? | Tỷ lệ bỏ giỏ (%) = (1 − Số giỏ đã đặt đơn / Số giỏ được tạo) × 100 | Pareto (thanh xếp hạng kèm đường lũy kế) |
| [04](pt/PT04.md) | Hiệu quả tìm kiếm và trang sản phẩm | Sản phẩm thiếu người thấy hay thiếu sức thuyết phục khi khách đã vào trang? | Tỷ lệ nhấp (CTR, %) = Lượt nhấp / Lượt hiển thị × 100 | Phân tán, ma trận bốn ô |

## Nhóm B. GMV, giá trị đơn và doanh thu ròng

Từ giá trị giao dịch trên sàn tới tiền người bán thực nhận, mỗi đồng GMV còn lại bao nhiêu? Cây chỉ số: [groups/B.md](groups/B.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [05](pt/PT05.md) | Cầu nối GMV, NMV và doanh thu ròng | Mỗi 100 đồng GMV còn lại bao nhiêu đồng doanh thu thật? | NMV = GMV − Đơn hủy − Đơn giao thất bại − Đơn hoàn, hoàn tiền | Thác nước |
| [06](pt/PT06.md) | Phân rã tăng trưởng GMV | GMV tăng vì có thêm người mua, vì bán hàng đắt hơn hay vì mỗi người mua nhiều hơn? | GMV = Số đơn × AOV, với AOV = Giá bình quân mỗi sản phẩm × Số sản phẩm mỗi đơn | Thác nước |
| [07](pt/PT07.md) | Cơ cấu GMV theo ngành hàng và phân khúc giá | Doanh số đang dựa vào ngành hàng, phân khúc giá và kênh nào? | Tỷ trọng phân khúc (%) = GMV của phân khúc / Tổng GMV × 100 | Thanh xếp chồng |
| [08](pt/PT08.md) | Pareto mã hàng và hiệu suất danh mục | Nhóm mã hàng nào tạo ra phần lớn doanh số, mã nào chỉ chiếm chỗ? | Tỷ trọng GMV lũy kế (%) = Σ GMV các mã đứng trước và mã đang xét / Tổng GMV × 100 | Pareto (thanh xếp hạng kèm đường lũy kế) |

## Nhóm C. Khách hàng và giữ chân

Khách mua một lần rồi đi, hay quay lại đủ nhiều để bù chi phí có được họ? Cây chỉ số: [groups/C.md](groups/C.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [09](pt/PT09.md) | Cohort giữ chân theo tháng mua đầu | Khách mới của các tháng gần đây có quay lại tốt như trước không? | Cohort tháng m = Tập khách có đơn thành công đầu tiên trong tháng m | Bản đồ nhiệt |
| [10](pt/PT10.md) | Tần suất mua và tỷ lệ khách quay lại | Khách có mua lại đủ thường xuyên so với chu kỳ dùng sản phẩm không? | Tần suất mua = Số đơn thành công trong kỳ / Số khách có đơn trong kỳ | Đường, có vùng tô hoặc đường ngưỡng |
| [11](pt/PT11.md) | LTV và tỷ lệ LTV/CAC | Kênh nào đang mua khách có lãi, kênh nào đang mua doanh số bằng lỗ? | LTV (24 tháng) = Σ Lãi đóng góp của khách trong 24 tháng kể từ đơn đầu, bình quân theo cohort | Thanh ngang có đường ngưỡng |
| [12](pt/PT12.md) | Phân khúc khách hàng RFM | Nhóm khách nào cần giữ, cần kéo lên, cần cứu và nhóm nào không nên tốn tiền? | R = Số ngày từ đơn gần nhất tới ngày phân tích; F = Số đơn trong 12 tháng; M = Doanh thu ròng trong 12 tháng | Cột nhóm, quả tạ |

## Nhóm D. Quảng cáo, KOC, affiliate và livestream

Mỗi đồng chi cho quảng cáo, nhà sáng tạo và livestream đang mua về doanh số có lãi hay chỉ mua về GMV? Cây chỉ số: [groups/D.md](groups/D.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [13](pt/PT13.md) | ROAS và ACOS quảng cáo nội sàn | Chiến dịch quảng cáo nào đang có lãi sau khi trừ chi phí quảng cáo? | ROAS = Doanh thu quy cho quảng cáo / Chi phí quảng cáo | Phân tán, ma trận bốn ô |
| [14](pt/PT14.md) | CAC theo kênh | Có thêm một khách mới qua mỗi kênh tốn bao nhiêu, và có vượt mức cho phép không? | CAC của kênh = (Chi phí quảng cáo + Hoa hồng, phí nhà sáng tạo + Voucher khách mới + Chi phí nội dung phân bổ) / Số khách mới từ kênh | Thanh ngang có đường ngưỡng |
| [15](pt/PT15.md) | Hiệu quả KOC và affiliate | Nhà sáng tạo nào mang về đơn có lãi, ai chỉ mang về đơn dễ hủy, dễ hoàn? | Doanh thu ròng của nhà sáng tạo = GMV quy cho nhà sáng tạo − Hủy − Hoàn − Voucher người bán | Bản đồ nhiệt |
| [16](pt/PT16.md) | Hiệu quả phiên livestream | Phiên livestream nào, khung phút nào bán hiệu quả và có lãi? | Tỷ lệ chuyển đổi phiên (%) = Số người đặt đơn / Số người xem không trùng × 100 | Đường, có vùng tô hoặc đường ngưỡng |

## Nhóm E. Đa sàn và phí sàn

Mỗi sàn đang lấy đi bao nhiêu trên một đồng doanh thu, và bán ở đâu thì thực sự có lãi? Cây chỉ số: [groups/E.md](groups/E.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [17](pt/PT17.md) | Take rate thực tế theo sàn | Mỗi sàn thực tế đang lấy đi bao nhiêu phần trăm GMV? | Take rate phí sàn (%) = Σ Phí cố định, hoa hồng, phí giao dịch, phí dịch vụ / GMV đơn thành công × 100 | Thanh xếp chồng |
| [18](pt/PT18.md) | So sánh lãi theo sàn và kênh riêng | Bán ở sàn nào, kênh nào thì giữ lại nhiều lãi nhất trên mỗi đồng doanh thu? | Biên gộp (%) = (Doanh thu ròng − Giá vốn) / Doanh thu ròng × 100 | Cột nhóm, quả tạ |
| [19](pt/PT19.md) | Mô phỏng tác động thay đổi biểu phí | Sàn đổi biểu phí thì lãi của từng ngành hàng thay đổi ra sao và nên phản ứng thế nào? | Tác động giữ giá = Σ GMV mã hàng × (Tỷ lệ phí mới − Tỷ lệ phí cũ) + Số đơn × (Phí cố định mỗi đơn mới − cũ) | Thanh hai chiều |
| [20](pt/PT20.md) | Điểm sức khỏe gian hàng | Gian hàng có đang tiến gần ngưỡng bị sàn hạn chế hiển thị hay phạt không? | Tỷ lệ phản hồi chat (%) = Cuộc chat được trả lời trong thời hạn / Tổng cuộc chat × 100 | Bản đồ nhiệt |

## Nhóm F. Tồn kho và hoàn tất đơn

Đơn được đóng gói đủ nhanh, đủ đúng và đủ rẻ chưa, và hàng có sẵn đúng lúc khách cần không? Cây chỉ số: [groups/F.md](groups/F.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [21](pt/PT21.md) | Thời gian xử lý đơn đến khi bàn giao vận chuyển | Đơn có được bàn giao cho hãng vận chuyển trong hạn của sàn không, nhất là ngày sale? | Thời gian xử lý (giờ) = Thời điểm bàn giao vận chuyển − Thời điểm đơn được xác nhận | Đường, có vùng tô hoặc đường ngưỡng |
| [22](pt/PT22.md) | Độ chính xác lấy hàng và đóng gói | Lỗi lấy hàng, đóng gói nào xảy ra nhiều nhất và vì sao? | Tỷ lệ lỗi hoàn tất (%) = Đơn có lỗi do kho / Tổng đơn đã giao × 100 | Pareto (thanh xếp hạng kèm đường lũy kế) |
| [23](pt/PT23.md) | Vòng quay tồn kho và hết hàng trên sàn | Mã nào đang hết hàng làm mất đơn, mã nào đang tồn thừa giữ vốn? | Số ngày tồn kho = Tồn kho hiện tại / Lượng bán bình quân mỗi ngày (28 ngày gần nhất) | Phân tán, ma trận bốn ô |
| [24](pt/PT24.md) | Chi phí hoàn tất mỗi đơn | Hoàn tất một đơn tốn bao nhiêu, và tự làm kho hay thuê ngoài thì rẻ hơn? | Chi phí hoàn tất mỗi đơn = (Nhân công kho + Vật tư + Thuê kho, phí lưu kho + Xử lý lỗi, hàng hoàn) / Số đơn xuất kho | Thanh xếp chồng |

## Nhóm G. Giao hàng chặng cuối và COD

Giao một đơn tới tay khách thật sự tốn bao nhiêu, bao nhiêu đơn phải giao lại, và tiền thu hộ về chậm tới đâu? Cây chỉ số: [groups/G.md](groups/G.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [25](pt/PT25.md) | Chi phí giao hàng mỗi đơn | Giao một đơn thành công tới từng vùng tốn bao nhiêu so với giá trị đơn? | Chi phí giao người bán chịu mỗi đơn = Σ (Cước + Phụ phí − Phần khách trả − Phần sàn tài trợ) / Số đơn giao thành công | Thanh ngang có đường ngưỡng |
| [26](pt/PT26.md) | Giao thành công lần đầu và giao thất bại | Bao nhiêu đơn phải giao lại hoặc hoàn về, và đơn COD rủi ro hơn bao nhiêu? | Tỷ lệ thành công lần đầu (%) = Đơn giao thành công ở lần 1 / Tổng đơn đã bàn giao × 100 | Thanh xếp chồng |
| [27](pt/PT27.md) | So sánh đơn vị vận chuyển | Hãng vận chuyển nào rẻ thật khi tính cả giao thất bại, thất lạc và đúng hẹn? | Tỷ lệ đúng hẹn (%) = Đơn giao trước hạn cam kết / Tổng đơn × 100 | Bản đồ nhiệt |
| [28](pt/PT28.md) | Rủi ro COD và đối soát tiền thu hộ | Tiền thu hộ đang nằm ở đâu, về chậm bao lâu và có khoản nào lệch không? | Tiền COD chưa đối soát = Σ Tiền thu hộ của đơn đã giao thành công nhưng chưa về tài khoản | Đường, có vùng tô hoặc đường ngưỡng |

## Nhóm H. Hủy đơn, hoàn trả và khiếu nại

Bao nhiêu đơn đã bán rồi lại mất đi, vì sao, và mỗi đơn mất tốn bao nhiêu? Cây chỉ số: [groups/H.md](groups/H.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [29](pt/PT29.md) | Tỷ lệ hủy đơn theo nguyên nhân | Vì sao đơn bị hủy trước khi giao, và phần nào thuộc trách nhiệm người bán? | Tỷ lệ hủy (%) = Đơn hủy trước khi bàn giao / Tổng đơn đặt × 100 | Pareto (thanh xếp hạng kèm đường lũy kế) |
| [30](pt/PT30.md) | Tỷ lệ hoàn trả theo mã hàng và lý do | Mã hàng nào bị trả lại nhiều nhất và vì lý do gì? | Tỷ lệ hoàn (%) = Đơn được chấp nhận trả hàng, hoàn tiền / Đơn giao thành công × 100 | Phân tán, ma trận bốn ô |
| [31](pt/PT31.md) | Chi phí hoàn trả | Một đơn hoàn thật sự tốn bao nhiêu tiền? | Chi phí mỗi đơn hoàn = Cước chiều đi + Cước chiều về + Xử lý tại kho + Tổn thất hàng kỳ vọng + Phí sàn và hoa hồng không hoàn | Thác nước |
| [32](pt/PT32.md) | Khiếu nại và đánh giá xấu theo chủ đề | Khách đang phàn nàn về điều gì, và vấn đề nào đang nổi lên? | Tỷ lệ đánh giá xấu (%) = Đánh giá 1-2 sao / Tổng đánh giá × 100 | Cột nhóm, quả tạ |

## Nhóm I. Giá, khuyến mãi và mùa sale

Giảm giá, voucher và ngày siêu sale đang tạo thêm đơn có lãi, hay chỉ dời đơn và tặng tiền cho người vốn sẽ mua? Cây chỉ số: [groups/I.md](groups/I.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [33](pt/PT33.md) | Độ co giãn giá và chỉ số giá so với đối thủ | Nhóm hàng nào nhạy giá, có thể tăng giá ở đâu mà không mất nhiều đơn? | Độ co giãn giá = % thay đổi số lượng bán / % thay đổi giá | Thanh hai chiều |
| [34](pt/PT34.md) | Hiệu quả voucher và mã giảm giá | Voucher tạo thêm bao nhiêu đơn thật, bao nhiêu tiền rơi vào đơn vốn sẽ có? | Đơn tăng thêm thật = Tỷ lệ mua của nhóm nhận voucher × Số khách nhận − Tỷ lệ mua của nhóm đối chứng × Số khách nhận | Cột nhóm, quả tạ |
| [35](pt/PT35.md) | Hậu kiểm chiến dịch ngày đôi | Ngày đôi vừa rồi bán thêm được bao nhiêu sau khi trừ phần nhu cầu bị kéo lùi? | Mức nền = GMV bình quân mỗi ngày của các ngày thường cùng kỳ, không có chiến dịch | Đường, có vùng tô hoặc đường ngưỡng |
| [36](pt/PT36.md) | Dự báo nhu cầu mùa sale | Dự báo nhu cầu mùa sale sai bao nhiêu và thường lệch về phía nào? | Sai số tuyệt đối bình quân theo phần trăm (MAPE, %) = Bình quân /Thực tế − Dự báo/ / Thực tế × 100 | Đường, có vùng tô hoặc đường ngưỡng |

## Nhóm J. Kinh tế đơn vị, dòng tiền và tuân thủ

Sau mọi khoản phí, mỗi đơn còn lãi bao nhiêu, tiền về khi nào, và doanh thu đa kênh đã được kê khai đúng chưa? Cây chỉ số: [groups/J.md](groups/J.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [37](pt/PT37.md) | Lãi đóng góp mỗi đơn | Sau mọi khoản phí, mỗi đơn hàng còn lãi bao nhiêu? | Lãi đóng góp mỗi đơn = Giá bán sau voucher − Giá vốn − Phí sàn − Quảng cáo phân bổ − Hoa hồng − Giao hàng người bán chịu − Kho, đóng gói − Chi phí hủy, hoàn phân bổ | Thác nước |
| [38](pt/PT38.md) | Lãi theo mã hàng sau toàn bộ chi phí | Mã hàng nào đang lỗ khi tính đủ phí sàn, quảng cáo, giao hàng và hoàn trả? | Lãi đóng góp của mã = Σ Lãi đóng góp các dòng hàng của mã trong kỳ | Thanh hai chiều |
| [39](pt/PT39.md) | Dòng tiền và chu kỳ đối soát với sàn | Tiền bán hàng đang nằm ở sàn bao nhiêu, bao lâu, và có khoản nào bị giữ bất thường? | Tiền chờ thanh toán = Σ Doanh thu ròng của đơn đã hoàn tất nhưng chưa được sàn chuyển | Thanh xếp chồng |
| [40](pt/PT40.md) | Doanh thu đa kênh và ngưỡng thuế | Doanh thu mọi kênh đã gần hoặc vượt ngưỡng thuế chưa, và có khớp với số sàn đã khấu trừ? | Doanh thu lũy kế năm = Σ Doanh thu mọi kênh từ đầu năm | Đường, có vùng tô hoặc đường ngưỡng |
