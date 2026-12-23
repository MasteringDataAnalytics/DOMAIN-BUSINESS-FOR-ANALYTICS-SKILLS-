# Định nghĩa, dữ liệu, riêng tư và cách trình bày

Mở file này khi cần chốt định nghĩa, xin hoặc kiểm tra dữ liệu, thiết kế mô hình dữ liệu và dashboard, chọn mốc so sánh, chọn biểu đồ, hoặc xử lý dữ liệu sức khỏe.

Mục lục: 1 Định nghĩa phải chốt trước · 2 Chỉ số dễ nhầm · 3 Mốc sàng lọc · 4 Hệ thống nguồn · 5 Mô hình dữ liệu gợi ý · 6 Kiểm tra dữ liệu · 7 Riêng tư · 8 So sánh · 9 Biểu đồ · 10 Thống kê tối thiểu · 11 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" đến từ bốn khái niệm này. Ghi lựa chọn lên đầu báo cáo.

| Khái niệm | Câu hỏi phải trả lời | Mặc định gợi ý nếu người dùng chưa chốt |
|---|---|---|
| Hợp đồng mất hiệu lực | Tính từ ngày đến hạn, ngày hết thời gian gia hạn hay ngày hệ thống đổi trạng thái? Khôi phục thì trả lại thế nào? | Ngày hết thời gian gia hạn đóng phí; hợp đồng khôi phục được trả lại trạng thái còn hiệu lực |
| Duy trì (persistency) | Theo phí quy năm hay theo số hợp đồng? Mẫu số là nhóm phát hành nào? "Còn đóng phí" có gồm hợp đồng đang trong gia hạn không? | Theo phí quy năm, theo nhóm phát hành cùng tháng, chỉ tính kỳ phí đã đóng; báo kèm số theo hợp đồng |
| Hủy trong 21 ngày cân nhắc | Có nằm trong mẫu số duy trì, mất hiệu lực không? | Loại khỏi mẫu số và báo cáo riêng |
| Phí | Phí thu thực tế, phí đã hưởng, phí quy năm (APE), phí năm đầu hay tổng phí? | Bán mới dùng APE hoặc phí năm đầu; tỷ lệ chi trả dùng phí đã hưởng; tỷ lệ chi phí dùng phí thu |

Mặc định chỉ để làm tiếp được khi chưa có câu trả lời. Luôn nêu rõ đang dùng mặc định nào.

## 2. Chỉ số dễ nhầm

| Cặp dễ nhầm | Khác nhau ở đâu | PT |
|---|---|---|
| Mất hiệu lực (lapse) và hủy (surrender) | Mất hiệu lực vì ngừng đóng phí; hủy là khách chủ động lấy giá trị hoàn lại, có dòng tiền ra | 01, 04 |
| Duy trì 13 tháng và 100% trừ tỷ lệ mất hiệu lực năm đầu | Khác mẫu số, khác mốc thời gian, một bên thường tính theo phí | 01, 02 |
| Duy trì theo phí và theo số hợp đồng | Khách giảm số tiền bảo hiểm vẫn "còn hợp đồng" nhưng phí giảm | 02 |
| Còn hiệu lực và còn đóng phí | Sản phẩm liên kết có thể tự trích tài khoản để giữ hợp đồng trong khi khách đã ngừng đóng | 01, 16, 17 |
| Phí khai thác mới, APE, phí năm đầu | APE chỉ tính 10% phí đóng một lần; phí năm đầu là tiền thu trong 12 tháng đầu | 22, 14 |
| Số hợp đồng và số phí | Tử kỳ tăng thì số hợp đồng tăng mà phí có thể giảm | 22, 15 |
| Lãi suất công bố, lãi suất đảm bảo, lợi suất quỹ | Công bố là mức trả cho khách; đảm bảo là sàn cam kết; lợi suất quỹ là tiền kiếm được | 17, 09 |
| Chi trả quyền lợi và chi trả rủi ro | Số công bố gồm cả đáo hạn và giá trị hoàn lại khi hủy | 04, 40 |
| Tỷ lệ chi trả và tỷ lệ kết hợp | Tỷ lệ kết hợp cộng thêm hoa hồng và chi phí | 18, 20 |
| A/E tử vong thấp | Tốt cho sản phẩm bảo vệ, xấu cho hưu trí và niên kim | 08, 13, 35 |
| Dự phòng theo quy định và ước tính tốt nhất | Một bên thận trọng theo luật, một bên là kỳ vọng hiện tại | 07 |
| Lợi nhuận kế toán, VNB, EV | Lợi nhuận kế toán năm đầu thường âm; VNB nhìn cả đời hợp đồng mới; EV gồm cả khối hiện hữu | 11, 14 |
| Vốn điều lệ tối thiểu và vốn yêu cầu theo rủi ro | Một bên là điều kiện thành lập, một bên thay đổi theo rủi ro đang gánh | 23 |
| Đại lý hiện diện và đại lý hoạt động | Có mã số khác với có bán hợp đồng trong kỳ | 31 |
| Liên kết chung và liên kết đơn vị | Liên kết chung có lãi suất đảm bảo, doanh nghiệp chịu rủi ro đầu tư; liên kết đơn vị thì khách chịu | 16, 17 |

## 3. Mốc sàng lọc

Các mốc dưới đây chỉ để chọn chỗ cần xem trước. Không có mốc nào là chuẩn ngành cho Việt Nam; ngưỡng thật lấy từ giả định định phí, khẩu vị rủi ro và quy định áp dụng cho chính doanh nghiệp.

| Mốc | Giá trị | Nguồn gốc |
|---|---|---|
| Duy trì thấp hơn giả định định phí | Trên 5 điểm thì điều tra | Kinh nghiệm |
| A/E tử vong | Chỉ kết luận khi khoảng tin cậy không chứa 100% | Thống kê |
| Tỷ lệ kết hợp | Trên 100% nghĩa là phí không đủ trả bồi thường và chi phí | Theo định nghĩa |
| Chỉ số đóng góp của sản phẩm | Dưới 1 nghĩa là đóng góp lợi nhuận ít hơn tỷ trọng phí | Theo định nghĩa |
| Tỷ lệ an toàn vốn | So với ngưỡng quy định và ngưỡng nội bộ; mức 200% hay gặp trong tài liệu là khung của Mỹ | PT 23 |
| Vay trên giá trị hoàn lại | Từ 50% đưa vào danh sách theo dõi, từ 80% gọi trước | Kinh nghiệm, PT 49 |
| Bao phủ thanh khoản 30 ngày | Dưới 1 ở kịch bản căng thẳng là thiếu | Theo định nghĩa |
| Tỷ lệ chuyển đổi kênh ngân hàng cao bất thường kèm hủy sớm | Kiểm tra ép mua | PT 32 |

## 4. Hệ thống nguồn

| Hệ thống | Dữ liệu điển hình | Điều hay sai |
|---|---|---|
| Quản trị hợp đồng (PAS) | Hợp đồng, sản phẩm, quyền lợi, trạng thái, lịch sử thay đổi | Trạng thái bị ghi đè, mất lịch sử; hệ thống cũ và mới chạy song song |
| Thu phí | Kỳ phí, ngày đến hạn, ngày đóng, trích nợ tự động | Tiền về chưa khớp hợp đồng nên treo |
| Đại lý, CRM | Đại lý, ngân hàng đối tác, khách tiềm năng, thù lao | Đại lý nghỉ nhưng hợp đồng chưa gán người mới |
| Thẩm định | Hồ sơ yêu cầu, khai báo sức khỏe, quyết định | Không lưu phiên bản quy tắc |
| Giải quyết quyền lợi | Yêu cầu, chứng từ, thời gian xử lý | Chỉ ghi ngày đủ hồ sơ, thiếu ngày khách nộp lần đầu |
| Mô hình định phí | Giả định, dòng tiền dự kiến, dự phòng | Số hợp đồng trong mô hình lệch hệ thống quản trị |
| Đầu tư | Tài sản, lợi suất, kỳ hạn, giá trị hợp lý | Giá trị ghi sổ che biến động lãi suất |
| Tái bảo hiểm | Phần nhượng, phí nhượng, bồi thường thu hồi | Bảng kê về chậm so với kỳ chốt số |
| Kế toán | Doanh thu, chi phí, dự phòng, vốn | Khóa phân bổ chi phí đổi giữa kỳ |
| Kênh số, tổng đài | Giao dịch tự phục vụ, phản hồi, khiếu nại | Không nối được về mã hợp đồng |

## 5. Mô hình dữ liệu gợi ý

Mức chi tiết quan trọng nhất là **một hợp đồng ở một cuối tháng**. Thiếu bảng này thì không tính lại được duy trì, mất hiệu lực, thời gian chịu rủi ro cho quá khứ.

| Bảng | Một dòng là | Cột chính | Dùng cho |
|---|---|---|---|
| Hợp đồng cuối tháng | Hợp đồng x tháng | Trạng thái, tháng hợp đồng thứ mấy, phí quy năm, số tiền bảo hiểm, giá trị tài khoản, giá trị hoàn lại, dư nợ vay | 01-05, 08, 16, 17, 22, 49 |
| Sự kiện hợp đồng | Một lần đổi trạng thái | Loại (phát hành, mất hiệu lực, khôi phục, hủy, đáo hạn, chuyển đổi, giảm số tiền), ngày hiệu lực, lý do | 01, 04, 21, 33, 48 |
| Kỳ phí | Hợp đồng x kỳ phí | Ngày đến hạn, ngày đóng, số tiền, cách đóng | 01, 02, 06, 39 |
| Hồ sơ thẩm định | Hồ sơ yêu cầu | Luồng, quyết định, phiên bản quy tắc, các mốc thời gian | 41, 32 |
| Yêu cầu quyền lợi | Hồ sơ yêu cầu | Ngày nộp, ngày đủ, ngày trả, loại, số tiền, lý do chậm hoặc từ chối | 13, 18, 19, 20, 40 |
| Giả định | Sản phẩm x năm hợp đồng x phiên bản | Duy trì, tử vong, chi phí, lãi suất | 02, 07, 08, 11, 14 |
| Tài sản cuối tháng | Mã tài sản x tháng | Loại, kỳ hạn, lợi suất, giá trị ghi sổ, giá trị hợp lý, khối sản phẩm | 04, 23, 29, 30 |
| Chi phí | Trung tâm chi phí x tháng | Khoản mục, cố định hay biến đổi, khóa phân bổ | 31, 42, 43 |

Bảng dùng chung để lọc: khách hàng, sản phẩm, kênh và người bán (giữ cả người bán lúc phát hành lẫn người đang phục vụ), thời gian, kỳ phát hành. Hai vai trò của ngày là ngày phát hành và ngày quan sát; trộn hai ngày này là lỗi thường gặp khi làm báo cáo duy trì.

## 6. Kiểm tra dữ liệu

1. Hợp đồng đầu kỳ + phát hành + khôi phục - mất hiệu lực - hủy - đáo hạn - tử vong - chấm dứt khác = hợp đồng cuối kỳ. Lệch thì dừng lại tìm nguyên nhân.
2. Phí trên hệ thống quản trị hợp đồng cộng phần treo bằng doanh thu phí trên sổ cái.
3. Số hợp đồng và tổng số tiền bảo hiểm trong mô hình định phí khớp hệ thống quản trị.
4. Mỗi nhóm phát hành chỉ góp vào mốc 13, 25, 37 tháng khi đã đủ số tháng.
5. Duy trì theo tháng hợp đồng của một nhóm chỉ đi ngang hoặc giảm; tăng lên thường do khôi phục hoặc do đổi định nghĩa.
6. Tổng vốn phân bổ theo sản phẩm bằng tổng vốn yêu cầu.
7. Ngày đóng phí, ngày sự kiện không nằm trước ngày phát hành; không có sự kiện sau khi hợp đồng đã chấm dứt.

## 7. Riêng tư

- Tình trạng sức khỏe là dữ liệu cá nhân nhạy cảm.[116] Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 có hiệu lực từ 1/1/2026.[115] Đây là thông tin tham khảo, cần pháp chế xác nhận.
- File dữ liệu có tên, căn cước, số điện thoại, chẩn đoán thì không chép lại trong kết quả. Đề nghị thay bằng mã hợp đồng đã mã hóa trước khi chia sẻ tiếp hoặc đưa vào công cụ AI.
- Báo cáo về bệnh, tử vong, trục lợi trình bày ở mức nhóm. Nhóm quá ít người thì gộp lại, vì người đọc có thể suy ra danh tính.
- Danh sách khách cần gọi (sắp mất hiệu lực, vay sát giá trị hoàn lại) là việc vận hành bình thường, lập theo mã hợp đồng cho đúng người phụ trách, chỉ gồm các cột cần để gọi.

## 8. So sánh

| So với | Trả lời | Bẫy |
|---|---|---|
| Chính mình theo thời gian | Tốt lên hay xấu đi? | So nhóm hợp đồng mới với khối đã sống nhiều năm |
| Giả định định phí | Có lời như lúc thiết kế không? | Giả định đã đổi giữa kỳ mà không ghi lại |
| Nhóm tương đồng, thị trường | Đứng ở đâu? | So số ước tính sơ bộ với số đã kiểm toán; so phạm vi khác nhau |

## 9. Biểu đồ

| Câu hỏi của người xem | Loại biểu đồ | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | 01, 13, 18, 24, 42 |
| Nguyên nhân nào lớn nhất? | Pareto | 40 |
| Thay đổi theo thời gian, theo tháng hợp đồng? | Đường, có đường ngưỡng | 02, 04, 08, 11, 12, 17, 30, 35, 37, 43 |
| Phần nào tạo ra mức tăng giảm? | Thác nước, thanh hai chiều, phễu | 06, 07, 10, 14, 25, 32, 34 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | 03, 15, 26, 31, 49 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | 16, 22, 23, 41, 46, 48 |
| Trước và sau, giả định và thực tế? | Quả tạ, khung nhỏ so sánh | 19, 21, 27, 33, 38, 47 |
| So các nhóm trên hai chỉ số? | Cột nhóm | 05, 28, 29, 39, 45 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | 09, 20, 36, 44 |

Mỗi biểu đồ trả lời một câu hỏi, tiêu đề là câu kết luận. Riêng duy trì, bảng tam giác (hàng là kỳ phát hành, cột là tháng hợp đồng) giúp thấy cả nhóm yếu lẫn mốc yếu.

## 10. Thống kê tối thiểu

- **Tử vong, bệnh hiểm nghèo là sự kiện hiếm.** Với 25 ca dự kiến, A/E 72% vẫn có thể là ngẫu nhiên. Chạy lệnh `ae` để có khoảng tin cậy.
- **Nhóm phát hành chưa đủ tháng** là dữ liệu bị cắt, không phải dữ liệu thiếu. Dùng `song_sot` thay vì bỏ đi hoặc ghép vào bình quân.
- **Tỷ lệ chung đổi vì cơ cấu đổi.** Chạy `co_cau` trước khi kết luận chất lượng kém đi.
- **Mô hình dự báo hủy** đánh giá bằng tỷ lệ bắt được ở nhóm 10% rủi ro cao nhất, kiểm tra trên kỳ phát hành sau, không chia ngẫu nhiên.
- **Chương trình giữ chân** cần nhóm đối chứng (lệnh `thu_nghiem`); so trước và sau dễ lẫn với mùa vụ, lãi suất.

## 11. Thuật ngữ

| Thuật ngữ | Viết đầy đủ hoặc tiếng Anh | Nghĩa |
|---|---|---|
| A/E | Actual to Expected | Thực tế trên giả định |
| ALM | Asset-Liability Management | Quản lý tài sản - nợ |
| APE | Annual Premium Equivalent | Phí quy năm: phí định kỳ cộng 10% phí đóng một lần |
| Bancassurance | | Bán bảo hiểm qua ngân hàng |
| CLV | Customer Lifetime Value | Giá trị vòng đời khách hàng |
| CSM | Contractual Service Margin | Biên dịch vụ hợp đồng, lợi nhuận chưa thực hiện theo IFRS 17 |
| CSO 1980 | Commissioners Standard Ordinary 1980 | Bảng tử vong chuẩn của Mỹ, cơ sở định phí tại Việt Nam |
| DAC | Deferred Acquisition Costs | Chi phí khai thác hoãn lại |
| EV | Embedded Value | Giá trị nội tại |
| Hỗn hợp | Endowment | Vừa bảo vệ vừa trả khi đáo hạn |
| IFRS 17 | International Financial Reporting Standard 17 | Chuẩn mực quốc tế về hợp đồng bảo hiểm |
| Liên kết chung | Universal Life | Tài khoản hưởng lãi suất công bố, có mức đảm bảo |
| Liên kết đơn vị | Unit-Linked | Tài khoản theo giá đơn vị quỹ, khách chịu rủi ro đầu tư |
| PAS | Policy Administration System | Hệ thống quản trị hợp đồng |
| PVFP | Present Value of Future Profits | Giá trị hiện tại lợi nhuận tương lai |
| RBC | Risk-Based Capital | Vốn trên cơ sở rủi ro |
| ROAC | Return on Allocated Capital | Lợi nhuận trên vốn phân bổ |
| Runoff | | Khối hợp đồng ngừng bán, thu nhỏ dần |
| Tử kỳ | Term Life | Bảo vệ có thời hạn, thường không có giá trị hoàn lại |
| VNB | Value of New Business | Giá trị hợp đồng mới |

## Nguồn

- [115] Ngân hàng Nhà nước: Tài liệu giới thiệu Luật Bảo vệ dữ liệu cá nhân: https://sbv.gov.vn/documents/20117/1445080/T%C3%A0i%20li%E1%BB%87u%20gi%E1%BB%9Bi%20thi%E1%BB%87u%20Lu%E1%BA%ADt%20B%E1%BA%A3o%20v%E1%BB%87%20d%E1%BB%AF%20li%E1%BB%87u%20c%C3%A1%20nh%C3%A2n.docx.docx/1334c638-924f-58e2-f754-998f8ba38e5d
- [116] LuatVietnam: Thông tin về sức khỏe là dữ liệu cá nhân nhạy cảm: https://luatvietnam.vn/tin-van-ban-moi/thong-tin-ve-suc-khoe-la-du-lieu-ca-nhan-nhay-cam-186-106394-article.html
