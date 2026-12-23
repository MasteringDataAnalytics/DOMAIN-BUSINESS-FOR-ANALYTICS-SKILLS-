# Bảng tra 47 phân tích ngành sản xuất

Tìm theo câu hỏi kinh doanh, rồi mở `references/pt/PTnn.md`. Câu hỏi là một hiện tượng cần tìm nguyên nhân thì xem `diagnosis.md` trước.

## Nhóm A. Vận hành

Nhà máy đang mất sản lượng ở đâu, và mỗi giờ máy chạy tạo ra bao nhiêu giá trị? Cây chỉ số: [groups/A.md](groups/A.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [01](pt/PT01.md) | Mức sử dụng công suất | Nhà máy đang dùng bao nhiêu phần công suất, và dây chuyền nào đang để máy chạy dưới sức? | Mức sử dụng công suất (%) = Sản lượng thực tế / Công suất tối đa trong cùng kỳ × 100 | Thanh ngang xếp hạng, có đường mục tiêu |
| [02](pt/PT02.md) | Hiệu suất thiết bị tổng thể (OEE) | Máy móc đang mất thời gian và sản lượng ở đâu: dừng máy, chạy chậm hay làm ra hàng lỗi? | Khả dụng = Thời gian chạy thực tế / Thời gian kế hoạch | Thác nước |
| [03](pt/PT03.md) | Tối ưu chuỗi cung ứng và logistics | Chi phí đưa vật tư vào và hàng ra khỏi nhà máy đang nằm ở khâu nào, và có giao đúng hạn không? | Chi phí logistics trên doanh thu (%) = Tổng chi phí logistics / Doanh thu × 100 |  |
| [04](pt/PT04.md) | Thời gian sản xuất (lead time) | Một đơn hàng mất bao lâu để đi qua nhà máy, và bao nhiêu phần thời gian đó là chờ đợi? | Lead time sản xuất = Thời điểm hoàn thành − Thời điểm bắt đầu lệnh | Thanh xếp chồng |
| [05](pt/PT05.md) | Sản xuất tinh gọn và giảm lãng phí | Thời gian và tiền đang bị lãng phí vào đâu trên sàn sản xuất? | Giờ lãng phí theo loại = Tổng thời gian không tạo giá trị được ghi nhận cho loại đó trong kỳ | Biểu đồ thanh ngang xếp hạng lãng phí giúp chọn việc làm trước |
| [06](pt/PT06.md) | Vòng quay và hiệu quả quản lý tồn kho | Tiền đang nằm trong kho bao lâu, ở nguyên vật liệu, bán thành phẩm hay thành phẩm? | Vòng quay tồn kho = Giá vốn hàng bán / Tồn kho bình quân | Đường, có vùng tô hoặc đường ngưỡng |
| [07](pt/PT07.md) | Kiểm soát chất lượng và tỷ lệ lỗi | Lỗi nào chiếm phần lớn hàng hỏng, và chất lượng kém đang tốn bao nhiêu tiền? | Tỷ lệ lỗi (%) = Số sản phẩm lỗi / Tổng sản phẩm × 100 | Pareto (thanh xếp hạng kèm đường lũy kế) |
| [08](pt/PT08.md) | Mở rộng công suất và mức linh hoạt | Khi nào nhà máy sẽ thiếu công suất, và nên mở rộng theo cách nào? | Khoảng thiếu công suất = Nhu cầu dự báo − Công suất hiện có (theo từng năm) | Đường, có vùng tô hoặc đường ngưỡng |
| [09](pt/PT09.md) | Chiến lược bảo trì và thời gian dừng máy | Máy nào hỏng thường xuyên nhất, sửa lâu nhất, và nên đổi cách bảo trì ra sao? | Thời gian trung bình giữa hai lần hỏng (MTBF, Mean Time Between Failures) = Tổng thời gian chạy / Số lần hỏng |  |
| [10](pt/PT10.md) | Bố trí mặt bằng và dòng chảy quy trình | Vật tư và bán thành phẩm đang phải đi bao xa trong nhà máy, và có thể bố trí gọn hơn không? | Quãng đường di chuyển mỗi sản phẩm = Tổng khoảng cách giữa các công đoạn trên lộ trình | Quả tạ, xếp chồng hoặc khung nhỏ trước và sau |
| [11](pt/PT11.md) | Năng lực đầu ra và điểm nghẽn | Công đoạn nào đang giới hạn sản lượng của cả dây chuyền? | Năng lực đầu ra của dây chuyền = Năng lực của công đoạn chậm nhất | Thanh ngang xếp hạng, có đường mục tiêu |
| [12](pt/PT12.md) | Lập kế hoạch sản xuất theo nhu cầu | Kế hoạch sản xuất có bám sát nhu cầu không, hay đang làm thừa rồi lại thiếu? | Độ chính xác dự báo (%) = 1 − /Nhu cầu thực tế − Dự báo/ / Nhu cầu thực tế | Đường, có vùng tô hoặc đường ngưỡng |
| [13](pt/PT13.md) | Chuẩn hóa quy trình giữa các nhà máy | Nhà máy nào đang làm tốt nhất, và các nhà máy khác có thể học theo điều gì? | Chênh lệch so với chuẩn (%) = (Chỉ số nhà máy − Chỉ số chuẩn hoặc tốt nhất) / Chỉ số chuẩn × 100 | Bản đồ nhiệt, thanh đo so với mục tiêu |
| [14](pt/PT14.md) | Quản lý tồn kho bán thành phẩm (WIP) | Bán thành phẩm đang ứ đọng ở đâu trên chuyền, và vì sao? | Vòng quay WIP = Giá trị sản phẩm hoàn thành chuyển kho / WIP bình quân |  |
| [15](pt/PT15.md) | Vận chuyển nội bộ và xếp dỡ vật tư | Xe nâng và người vận chuyển nội bộ đang chạy có hàng hay chạy không? | Tỷ lệ chạy có tải (%) = Thời gian di chuyển có hàng / Tổng thời gian hoạt động × 100 |  |
| [16](pt/PT16.md) | Kho thành phẩm | Kho thành phẩm còn chỗ không, khu nào đầy, khu nào trống? | Mức sử dụng không gian (%) = Vị trí đang dùng / Tổng vị trí × 100 |  |
| [17](pt/PT17.md) | Vùng đệm công suất trước biến động nhu cầu | Nhà máy có đủ dư địa để đón những tuần nhu cầu tăng đột biến không, và giữ dư địa đó tốn bao nhiêu? | Vùng đệm công suất (%) = (Công suất tối đa có thể huy động − Nhu cầu bình quân) / Nhu cầu bình quân × 100 | Đường, có vùng tô hoặc đường ngưỡng |

## Nhóm B. Chuỗi cung ứng và mua hàng

Mỗi đồng nguyên vật liệu được mua với giá, chất lượng và rủi ro thế nào? Cây chỉ số: [groups/B.md](groups/B.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [18](pt/PT18.md) | Định mức nguyên vật liệu (BOM) và cơ cấu chi phí | Giá thành sản phẩm được tạo nên từ đâu, và phần nào có thể giảm? | Giá thành định mức = Σ (Định mức tiêu hao × Đơn giá) + Nhân công trực tiếp + Chi phí sản xuất chung phân bổ | Thanh xếp chồng |
| [19](pt/PT19.md) | Rủi ro và mức phụ thuộc nhà cung cấp | Nhà máy đang phụ thuộc quá nhiều vào nhà cung cấp nào, và nếu họ gặp sự cố thì sao? | Tỷ trọng mua (%) = Giá trị mua từ nhà cung cấp / Tổng giá trị mua mặt hàng đó × 100 | Phân tán, ma trận bốn ô |
| [20](pt/PT20.md) | Quản lý chất lượng nhà cung cấp | Nhà cung cấp nào đang gửi vật tư lỗi nhiều nhất, và xu hướng đang tốt lên hay xấu đi? | PPM nhà cung cấp = Số đơn vị lỗi / Tổng đơn vị nhận × 1.000.000 | Đường, có vùng tô hoặc đường ngưỡng |
| [21](pt/PT21.md) | Hiệu quả tìm nguồn và mua nguyên vật liệu | Giá mua thực sự của nguyên vật liệu là bao nhiêu khi đã cộng mọi chi phí đi kèm? | Tổng chi phí sở hữu = Giá mua + Vận chuyển + Thuế + Kiểm tra, lưu kho + Chi phí lỗi | Thác nước |
| [22](pt/PT22.md) | Đánh giá chương trình nhà cung cấp quản lý tồn kho (VMI) | Để nhà cung cấp quản lý tồn kho có giúp giảm vốn và giảm thiếu hàng không? | Số ngày tồn kho vật tư = Tồn kho bình quân / Mức sử dụng bình quân mỗi ngày | Quả tạ, xếp chồng hoặc khung nhỏ trước và sau |
| [23](pt/PT23.md) | Tự sản xuất hay thuê ngoài | Linh kiện nào nên tự làm, linh kiện nào nên thuê ngoài? | Chi phí tự làm biên = Vật tư + Nhân công + Năng lượng + Chi phí chung thay đổi (không tính chi phí cố định không tránh được) | Biểu đồ cột nhóm đặt hai mức chi phí cạnh nhau cho từng linh kiện |

## Nhóm C. Công nghệ và tự động hóa

Đầu tư công nghệ nào thực sự làm máy chạy nhiều hơn, nhanh hơn và tốn ít năng lượng hơn? Cây chỉ số: [groups/C.md](groups/C.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [24](pt/PT24.md) | Tích hợp tự động hóa và công nghệ | Nên tự động hóa công đoạn nào trước để hoàn vốn nhanh nhất? | Tiết kiệm hằng năm = Giảm chi phí nhân công + Giảm chi phí lỗi + Giá trị sản lượng tăng thêm − Chi phí vận hành, bảo trì tăng thêm | Phân tán, ma trận bốn ô |
| [25](pt/PT25.md) | Mức độ tự động hóa và hiệu quả dùng robot | Nhà máy đã tự động hóa tới đâu, và robot hiện có đang được dùng hết chưa? | Mức tự động hóa (%) = Giờ công việc do máy thực hiện / Tổng giờ công việc của công đoạn × 100 | Thanh xếp chồng |
| [26](pt/PT26.md) | Thời gian đổi khuôn, cài đặt máy | Mỗi lần đổi khuôn làm máy dừng bao lâu, và có thể rút ngắn bao nhiêu? | Thời gian đổi khuôn = Thời điểm sản phẩm tốt đầu tiên của lô mới − Thời điểm sản phẩm cuối của lô cũ | Quả tạ, xếp chồng hoặc khung nhỏ trước và sau |
| [27](pt/PT27.md) | Theo dõi dừng máy và phân tích nguyên nhân gốc | Máy dừng vì những nguyên nhân gì, và nguyên nhân nào cần xử lý trước? | Tỷ trọng thời gian dừng theo nguyên nhân (%) = Giờ dừng do nguyên nhân / Tổng giờ dừng × 100 | Pareto (thanh xếp hạng kèm đường lũy kế) |
| [28](pt/PT28.md) | Quản lý phụ tùng và bảo trì dự đoán | Phụ tùng có sẵn khi cần không, và có thể biết trước máy sắp hỏng không? | Tỷ lệ đáp ứng phụ tùng (%) = Số lần cần có sẵn ngay / Tổng số lần cần × 100 | Đường, có vùng tô hoặc đường ngưỡng |
| [29](pt/PT29.md) | Rút ngắn thời gian chu kỳ sản xuất | Có thể làm ra một sản phẩm nhanh hơn bao nhiêu, và mỗi cải tiến đóng góp bao nhiêu? | Thời gian chu kỳ sản phẩm = Σ thời gian các công đoạn trên lộ trình (gia công, kiểm tra, di chuyển, chờ) | Thác nước |
| [30](pt/PT30.md) | Tiêu thụ và hiệu quả năng lượng | Năng lượng đang tiêu tốn vào thiết bị nào, và có thể tiết kiệm ở đâu? | Cường độ năng lượng = Năng lượng tiêu thụ (kWh hoặc GJ) / Sản lượng |  |

## Nhóm D. Tài chính và tài sản

Mỗi đồng vốn đặt vào nhà máy đang sinh lời bao nhiêu? Cây chỉ số: [groups/D.md](groups/D.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [31](pt/PT31.md) | Hiệu quả đầu tư tài sản cố định (CapEx) | Các khoản đầu tư máy móc vừa qua có mang lại kết quả như đã hứa không? | Tỷ suất sinh lời dự án (ROI, %) = Lợi nhuận tăng thêm mỗi năm / Vốn đầu tư × 100 | Thanh ngang xếp hạng, có đường mục tiêu |
| [32](pt/PT32.md) | Cơ cấu giá vốn hàng bán (COGS) và biên lợi nhuận | Sản phẩm nào có biên lợi nhuận mỏng, và vì phần chi phí nào? | COGS = Nguyên vật liệu trực tiếp + Nhân công trực tiếp + Chi phí sản xuất chung | Thanh xếp chồng |
| [33](pt/PT33.md) | Mức sử dụng và vòng đời tài sản | Máy nào đã đến lúc nên thay, máy nào vẫn nên giữ? | Tỷ lệ chi phí bảo trì (%) = Chi phí bảo trì mỗi năm / Giá trị thay mới × 100 | Phân tán, ma trận bốn ô |
| [34](pt/PT34.md) | Lợi nhuận trên vốn đầu tư (ROIC) của tài sản sản xuất | Mỗi đồng vốn đặt vào nhà máy đang sinh lời bao nhiêu so với chi phí vốn? | NOPAT = Lợi nhuận hoạt động × (1 − Thuế suất) | Thanh ngang xếp hạng, có đường mục tiêu |
| [35](pt/PT35.md) | Quản lý vốn lưu động trong sản xuất | Tiền đang bị giữ bao lâu trong tồn kho, phải thu và phải trả? | Số ngày phải thu (DSO, Days Sales Outstanding) = Phải thu / Doanh thu × 365 | Thác nước |

## Nhóm E. Phát triển sản phẩm và quy trình

Làm sản phẩm theo yêu cầu khách đến mức nào thì vẫn có lãi? Cây chỉ số: [groups/E.md](groups/E.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [36](pt/PT36.md) | Tùy chỉnh sản phẩm và thiết kế mô-đun | Có thể cho khách nhiều lựa chọn hơn mà không làm nhà máy phức tạp thêm không? | Tỷ lệ dùng chung linh kiện (%) = Số linh kiện dùng chung cho nhiều sản phẩm / Tổng số linh kiện × 100 | Quả tạ, xếp chồng hoặc khung nhỏ trước và sau |
| [37](pt/PT37.md) | Ra mắt sản phẩm mới (NPI) và thời gian đưa ra thị trường | Sản phẩm mới đang ra thị trường chậm ở giai đoạn nào? | Thời gian đưa ra thị trường = Ngày bắt đầu bán hàng loạt − Ngày duyệt dự án | Quả tạ, xếp chồng hoặc khung nhỏ trước và sau |
| [38](pt/PT38.md) | Sản xuất theo yêu cầu và sản xuất hàng loạt | Với cỡ đơn hàng nào thì nên sản xuất theo yêu cầu, cỡ nào nên sản xuất hàng loạt? | Giá thành mỗi đơn vị theo cỡ lô = Chi phí thiết lập lô / Cỡ lô + Chi phí biến đổi mỗi đơn vị | Biểu đồ đường giá thành mỗi đơn vị theo cỡ lô cho hai mô hình cho thấy điểm giao nhau |
| [39](pt/PT39.md) | Hiệu suất thu hồi và tỷ lệ phế phẩm | Từ mỗi 100 đơn vị nguyên liệu, bao nhiêu thành thành phẩm đạt ngay lần đầu? | Tỷ lệ đạt lần đầu (FPY, First Pass Yield) của công đoạn = Số đạt ngay lần đầu / Số đưa vào | Phễu |
| [40](pt/PT40.md) | Sản xuất để tồn kho (MTS) hay theo đơn hàng (MTO) | Sản phẩm nào nên làm sẵn để tồn kho, sản phẩm nào chỉ nên làm khi có đơn? | Hệ số biến động nhu cầu (CV, Coefficient of Variation) = Độ lệch chuẩn nhu cầu / Nhu cầu bình quân | Phân tán, ma trận bốn ô |

## Nhóm F. Môi trường và phát triển bền vững

Phát thải và tài nguyên của nhà máy đang trở thành bao nhiêu tiền? Cây chỉ số: [groups/F.md](groups/F.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [41](pt/PT41.md) | Thực hành sản xuất bền vững | Nhà máy phát thải bao nhiêu, phần lớn nằm ở đâu? | Phát thải (tấn CO2 tương đương) = Σ Lượng hoạt động × Hệ số phát thải | Thanh xếp chồng |
| [42](pt/PT42.md) | Sử dụng nhiệt, nước và quản lý chất thải | Nước, nhiệt và chất thải đang được dùng và xử lý hiệu quả đến đâu? | Cường độ nước = Lượng nước cấp (m3) / Sản lượng | Bản đồ nhiệt, thanh đo so với mục tiêu |
| [43](pt/PT43.md) | Tuân thủ môi trường và kiểm soát phát thải | Nhà máy có vượt hạn ngạch phát thải không, và carbon sẽ tốn bao nhiêu tiền? | Chênh lệch hạn ngạch = Phát thải thực tế − Hạn ngạch được phân bổ | Biểu đồ đường cường độ phát thải theo năm có đường ngưỡng hạn ngạch cho thấy nhà máy đang ở trên hay dưới mức cho phép |
| [44](pt/PT44.md) | Logistics ngược và tái sản xuất | Hàng thu hồi về đang được giữ lại bao nhiêu giá trị? | Tỷ lệ thu hồi giá trị (%) = Giá trị thu hồi (bán lại, linh kiện, vật liệu) / Giá trị gốc của hàng thu hồi × 100 |  |

## Nhóm G. Logistics, dịch vụ sau bán và an toàn

Mạng lưới nhà máy, phụ tùng và an toàn đang giữ hay làm mất khách hàng? Cây chỉ số: [groups/G.md](groups/G.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ |
|---|---|---|---|---|
| [45](pt/PT45.md) | Dịch vụ sau bán và phụ tùng thay thế | Khách hàng có nhận được phụ tùng và dịch vụ kịp thời không? | Tỷ lệ đáp ứng phụ tùng (fill rate, %) = Số dòng đặt hàng giao đủ ngay / Tổng số dòng đặt hàng × 100 |  |
| [46](pt/PT46.md) | Tối ưu mạng lưới nhiều nhà máy | Sản phẩm nào nên làm ở nhà máy nào để tổng chi phí giao tới khách thấp nhất? | Giá thành giao tới khách = Chi phí sản xuất tại nhà máy + Chi phí vận chuyển tới vùng khách hàng |  |
| [47](pt/PT47.md) | Đánh giá an toàn và tuân thủ | Nhà máy có an toàn không, và xu hướng sự cố đang tốt lên hay xấu đi? | TRIR = Số sự cố phải ghi nhận × 200.000 / Tổng giờ công làm việc | Đường, có vùng tô hoặc đường ngưỡng |
