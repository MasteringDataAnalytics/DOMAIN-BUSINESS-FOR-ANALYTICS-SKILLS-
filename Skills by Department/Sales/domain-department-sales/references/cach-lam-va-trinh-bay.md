# Cách làm và trình bày: hệ thống dữ liệu, so sánh, biểu đồ, mô hình bán hàng, vai trò, nhịp rà soát

## Dữ liệu bán hàng nằm ở những hệ thống nào?

Mỗi chỉ số trong bộ này lấy dữ liệu từ một hoặc vài hệ thống dưới đây; ở doanh nghiệp nhỏ, một số "hệ thống" vẫn là bảng tính hoặc hộp thư.

| Hệ thống | Vai trò | Dữ liệu điển hình | Object tương ứng trên Salesforce |
|---|---|---|---|
| CRM | Quản lý lead, khách hàng, cơ hội, hoạt động | Lead, cơ hội, giai đoạn, cuộc gọi, lịch hẹn | Lead, Account, Contact, Opportunity, Task, Event |
| Marketing automation | Tự động hóa tiếp thị, chiến dịch | Nguồn lead, chi phí chiến dịch, điểm lead | Campaign, CampaignMember |
| Báo giá, hợp đồng | Lập báo giá, duyệt chiết khấu, ký | Giá niêm yết, chiết khấu, ngày ký, hạn hợp đồng | Quote, OpportunityLineItem, Contract |
| ERP, kế toán | Đơn hàng, hóa đơn, giá vốn, công nợ | Doanh thu thuần, lãi gộp, hàng trả lại | Order, hoặc nối từ hệ thống ngoài |
| Tổng đài, email, lịch | Ghi nhận tương tác | Thời điểm gọi, thời lượng, email gửi nhận | Task, Event |
| Nhân sự, lương thưởng | Hồ sơ nhân sự, hoa hồng | Ngày vào, ngày nghỉ, thu nhập biến đổi | User, hoặc hệ thống ngoài |
| Hỗ trợ khách hàng | Yêu cầu, khiếu nại | Thời gian phản hồi, thời gian xử lý | Case |
| Khảo sát, phỏng vấn | Ý kiến khách hàng, lý do thắng thua | Điểm hài lòng, lý do chọn đối thủ | Thường nằm ngoài CRM |
| Dữ liệu thị trường | Quy mô thị trường, đối thủ | Số doanh nghiệp mục tiêu, mức chi bình quân | Nối từ nguồn bên ngoài |

*Bảng 3.1. Các hệ thống chứa dữ liệu bán hàng và object tương ứng trên Salesforce.*

## Ba loại so sánh giúp một con số có ý nghĩa

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Tỷ lệ thắng quý này so với cùng quý năm trước | Đổi định nghĩa giai đoạn giữa năm rồi vẫn so hai nửa năm |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Doanh thu thực tế so với mục tiêu gốc theo vùng | So với mục tiêu đã điều chỉnh giữa năm |
| Với nhóm tương đồng | Ở mức nào so với vùng khác, thị trường? | Tăng trưởng doanh thu so với tăng trưởng thị trường của vùng | So doanh thu mỗi nhân viên giữa hai địa bàn khác tiềm năng |

*Bảng 3.2. Ba loại so sánh và bẫy thường gặp.*

## Chọn đúng biểu đồ cho đúng câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong bộ này | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 05, 09, 14, 15, 30, 32, 36 |
| Khoản nào lớn nhất, cộng dồn ra sao? | Pareto, đường lũy kế | PT 31, 33 |
| Thay đổi theo thời gian, theo thâm niên thế nào? | Đường, có đường ngưỡng | PT 11 |
| Phân bố theo nhóm ra sao? | Cột | PT 12, 13, 17, 34, 37 |
| Phần nào tạo ra mức tăng, mức giảm, mất đi qua từng bước? | Thác nước, phễu, thanh hai chiều | PT 01, 02, 06, 07, 08, 19, 25, 39 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 10, 23 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 03, 24, 28 |
| Hai chỉ số của cùng một nhóm lệch nhau bao nhiêu? | Quả tạ, khung nhỏ đặt cạnh nhau | PT 04, 18, 21, 29, 35 |
| So các nhóm trên hai chuỗi số? | Cột nhóm | PT 26, 27, 38 |
| Nhiều nhóm trên nhiều chỉ số, đạt hay chưa đạt? | Bản đồ nhiệt, thanh so mục tiêu, lưới điểm | PT 16, 20, 22, 40 |

*Bảng 3.3. Chọn loại biểu đồ theo câu hỏi.*

## Khi doanh nghiệp không bán hàng theo dự án B2B

Bộ phân tích lấy mô hình bán hàng doanh nghiệp có đội bán trực tiếp làm trung tâm. Bốn mô hình dưới đây dùng lại phần lớn phân tích, nhưng cần đổi đơn vị đo và thêm một số chỉ số riêng.

| Mô hình | Đơn vị đo chính | Phân tích dùng lại nhiều nhất | Chỉ số cần thêm |
|---|---|---|---|
| Phân phối qua đại lý, điểm bán | Điểm bán, tuyến bán hàng | PT 06, 10, 29, 33, 34, 38, 39 | Độ phủ điểm bán, số điểm bán có đơn mỗi tháng, số mặt hàng trên mỗi đơn, tỷ lệ hết hàng tại điểm bán |
| Bán lẻ tại cửa hàng | Lượt khách, hóa đơn | PT 01, 07, 12, 35, 39 | Tỷ lệ khách mua trên lượt vào cửa hàng, giá trị mỗi hóa đơn, doanh thu trên mỗi mét vuông, tăng trưởng của cửa hàng cũ |
| Thương mại điện tử | Lượt truy cập, đơn hàng | PT 04, 05, 21, 33, 39 | Tỷ lệ chuyển đổi, tỷ lệ bỏ giỏ hàng, tỷ lệ hoàn hàng, tỷ lệ mua lại |
| Thuê bao, dịch vụ định kỳ | Hợp đồng đang hiệu lực | PT 02, 05, 20, 21, 24 | Doanh thu định kỳ hằng tháng, tỷ lệ gia hạn, doanh thu mở rộng trên khách cũ |

*Bảng 3.5. Điều chỉnh bộ phân tích theo mô hình bán hàng. Nguồn: nhận định của tác giả.*

## Câu hỏi nên đặt cho từng vai trò

Số liệu cần được đối chiếu với lời kể của người trong cuộc. Hỏi cùng một chủ đề ở nhiều cấp để thấy khoảng cách nhận thức.

| Vai trò | Câu hỏi gợi ý | Phân tích liên quan |
|---|---|---|
| Nhân viên bán hàng | Một thương vụ đi từ lead tới lúc ký như thế nào, bước nào nên sửa? Chính sách thưởng ảnh hưởng tới cách bán ra sao? | PT 02, 03, 13 |
| Quản lý bán hàng | Dự báo được tổng hợp và điều chỉnh thế nào? Dùng chỉ số nào để đánh giá đội? | PT 12, 15, 27, 28 |
| Giám đốc kinh doanh | Chiến lược bán hàng gắn với mục tiêu công ty thế nào? Nguồn doanh thu nào đang quá phụ thuộc? | PT 01, 19, 40 |
| Giám đốc tài chính, kế toán công nợ | Khách nào thường trả chậm và vì sao? Chi phí nào của bán hàng chưa được tính đủ? | PT 05, 06, 34 |
| Trưởng phòng Marketing | Kênh nào tạo lead chính, chuyển giao lead vướng ở đâu? | PT 04, 05, 17 |
| Phụ trách Sales Operations | Dữ liệu bán hàng được thu thập, kiểm tra và sử dụng ra sao? Địa bàn được quyết định dựa trên căn cứ nào? | PT 10, 22, 30 |
| Quản lý kênh, đại lý | Hàng đang nằm ở đâu, đại lý nào bán thật? Chương trình thưởng làm thay đổi hành vi gì? | PT 29, 38, 39 |
| Điều phối đơn hàng, kho | Vì sao đơn trễ hoặc thiếu, ai được hẹn ngày giao với khách? | PT 33, 37 |

*Bảng 4.3. Câu hỏi phỏng vấn gợi ý theo vai trò.*

## Nhịp rà soát gợi ý theo tuần, tháng và quý

Bốn mươi phân tích không cần chạy với cùng một tần suất. Chỉ số thay đổi nhanh và còn kịp sửa trong kỳ thì xem hằng tuần; chỉ số phản ánh cấu trúc thì xem theo quý hoặc theo năm.

| Nhịp | Câu hỏi của buổi rà soát | Phân tích nên có trên bàn |
|---|---|---|
| Hằng tuần | Pipeline có đủ và có đang chuyển động không? Lead mới đã được phản hồi chưa? | PT 17, 28, 36 |
| Hằng tháng | Phễu tắc ở khâu nào? Dự báo lệch bao nhiêu và lệch về phía nào? Tài khoản nào đang chuyển sang đỏ? Đơn nào trễ, khoản nào quá hạn? | PT 02, 03, 24, 27, 33, 34, 37 |
| Hằng quý | Mức đạt chỉ tiêu phân bố ra sao? Giá thực thu và tỷ lệ giữ doanh thu thay đổi thế nào? Dữ liệu CRM có đủ tin không? Nguồn lead, đối thủ, kênh và đại lý thay đổi ra sao? | PT 04, 06, 09, 12, 16, 20, 22, 26, 29, 30, 38 |
| Sau mỗi chương trình | Chương trình có tạo thêm lãi gộp sau chi phí không? | PT 39 |
| Hằng năm, trước kỳ lập kế hoạch | Tăng trưởng đến từ đâu? Năng lực đội có đủ cho mục tiêu mới không? Chính sách giá, thưởng, đào tạo và công cụ có còn phù hợp? Việc nào nên làm trước? | PT 01, 05, 07, 08, 10, 11, 13, 14, 15, 18, 19, 21, 23, 25, 31, 32, 35, 40 |

*Bảng 4.4. Nhịp rà soát gợi ý (nhận định của tác giả, cần điều chỉnh theo độ dài chu kỳ bán hàng của từng doanh nghiệp).*

## Bảng kiểm trước khi gửi một báo cáo bán hàng

Bảy câu hỏi dưới đây gom lại những lỗi lặp lại nhiều nhất trong 40 phân tích. Người làm báo cáo nên tự trả lời trước khi gửi.

1. Chỉ số có định nghĩa bằng văn bản và người nhận có hiểu giống người làm không?
2. Tử số và mẫu số có cùng phạm vi, cùng kỳ và cùng nhóm cơ hội (khách mới, mở rộng, gia hạn) không?
3. Con số đã được so với mục tiêu, cùng kỳ hoặc thị trường chưa, hay đang đứng một mình?
4. Số bình quân có đang che khác biệt giữa các phân khúc, vùng hoặc nhóm thâm niên không?
5. Dữ liệu nguồn có đủ tin không: tỷ lệ hồ sơ đủ trường, tỷ lệ tương tác được ghi nhận, số liệu đã khớp với kế toán chưa?
6. Doanh thu tăng có đi kèm tiền thu về, hàng đã tới người dùng cuối và lãi gộp tăng, hay chỉ tăng trên hóa đơn?
7. Báo cáo dẫn tới quyết định nào, ai là người quyết định và khi nào đo lại kết quả?
