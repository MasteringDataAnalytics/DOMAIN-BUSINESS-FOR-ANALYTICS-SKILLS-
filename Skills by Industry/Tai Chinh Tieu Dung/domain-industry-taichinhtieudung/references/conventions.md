# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Hệ thống chứa dữ liệu · 4 Ba loại so sánh · 5 Chọn biểu đồ · 6 Cấp độ dữ liệu và lộ trình áp dụng · 7 Sổ tay công thức · 8 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong doanh nghiệp tài chính số nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời. Mặc định là quy ước của tài liệu này, không phải chuẩn ngành hay định nghĩa pháp lý.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Hậu quả nếu nhầm |
|---|---|---|---|
| Khách hoạt động | Mở ứng dụng, có số dư, có giao dịch; trong 1, 30, 90 ngày | Có ít nhất một giao dịch do khách tự khởi tạo trong 30 ngày; loại trả nợ tự động, hoàn tiền | Số khách lệch nhiều lần, tần suất lệch theo |
| Khách, ví | Số ví, số người, số thiết bị | Đếm theo người (mã khách đã che định danh), báo kèm số ví | Một người có nhiều ví làm giữ chân trông kém |
| Ví kích hoạt | Đã định danh, đã liên kết ngân hàng, đã giao dịch | Khách kích hoạt = có giao dịch bằng tiền của mình trong 30 ngày đầu. Số "ví đã kích hoạt" trong thống kê toàn thị trường là khái niệm khác, không trộn | Chi phí thu hút thấp giả tạo |
| Ngủ đông | 30, 60, 90 ngày, 12 tháng không giao dịch | 90 ngày, loại khách theo mùa | Khách theo mùa bị tính là rời bỏ |
| Chi phí thu hút (CAC) | Chỉ quảng cáo; hoặc gồm khuyến mại, hoa hồng | Gồm quảng cáo, khuyến mại khách mới, hoa hồng kênh; chia cho khách kích hoạt | Thấp hơn thực tế nhiều lần |
| Giá trị thanh toán (TPV) | Có hay không có nạp, rút, chuyển tiền; gộp hay trừ hoàn hủy | Giao dịch thành công, đã trừ hoàn hủy; chuyển tiền tách dòng riêng; nạp rút không tính | Đếm hai lần khi nạp rồi thanh toán |
| Tỷ lệ thu phí | Doanh thu gộp hay sau phí trả đối tác; có gồm lãi vay không | Báo cả gộp và thuần; không gồm lãi cho vay | Hai số khác xa khi phần lớn phí trả lại cho đối tác |
| Biên đóng góp | Trước hay sau khuyến mại, chăm sóc khách hàng, tổn thất | Sau mọi chi phí tăng theo giao dịch; khoản vay trừ thêm tổn thất dự kiến | Tưởng lãi trong khi mỗi giao dịch lỗ |
| Tỷ lệ phê duyệt | Mẫu số là lượt gửi hay số khách; hồ sơ thiếu có tính không | Theo khách, trên hồ sơ đã gửi đủ | Gửi lại nhiều lần kéo tỷ lệ xuống |
| Nợ xấu | Quá hạn trên 90 ngày; nhóm 3-5 theo quy định, theo CIC; trước hay sau xóa nợ | Quản trị nội bộ: quá hạn trên 90 ngày, báo kèm số trước xóa nợ. Báo cáo ra ngoài: theo phân loại nhóm nợ hiện hành | Nợ đã xóa biến mất làm tỷ lệ đẹp lên |
| Tỷ lệ xấu theo đợt giải ngân | Mẫu số là tiền giải ngân ban đầu hay dư nợ còn lại | Tiền giải ngân ban đầu, lũy kế "đã từng" quá hạn trên 90 ngày | Đường cong méo, có thể giảm theo tuổi |
| Biên lãi thuần, chi phí tín dụng | Trên tài sản sinh lãi, tổng tài sản hay dư nợ; lũy kế hay quy năm | Dư nợ bình quân, quy năm, cùng mẫu số cho mọi lớp | Trừ các tỷ lệ khác mẫu số cho kết quả vô nghĩa |
| Tổn thất gian lận | Theo ngày giao dịch hay ngày báo; gộp hay sau thu hồi | Theo ngày giao dịch, tổn thất ròng của doanh nghiệp; khách bị lừa tự chuyển tiền tách riêng | Tháng gần nhất luôn trông tốt |
| Giao dịch thành công | Mẫu số có gồm khách hủy, chặn vì rủi ro không | Trên mọi lần khách thử; phần chủ ý chặn tách dòng riêng | Lỗi kỹ thuật bị giấu trong "khách hủy" |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Định danh**: nối ví, khoản vay, khiếu nại bằng một mã khách đã che; kiểm tra một người nhiều ví, một thiết bị nhiều người.
2. **Giao dịch**: loại giao dịch thử, giao dịch từ tiền thưởng, cặp nạp rồi thanh toán; đưa hoàn và hủy về ngày của giao dịch gốc.
3. **Thời gian theo dõi**: nhóm khách và đợt giải ngân chưa đủ tuổi luôn đẹp hoặc xấu giả tạo; để trống thay vì vẽ chung.
4. **Khoản vay**: đánh dấu nợ cơ cấu lại, cộng lại nợ đã xóa và đã bán, tách khoản vay tất toán sớm để vay lại.
5. **Mốc thay đổi**: ngày phát hành ứng dụng, đổi chính sách duyệt, đổi hạn mức, hiệu lực quy định. Ghi vào biểu đồ.
6. **Mùa vụ**: Tết, ngày hội mua sắm, kỳ đóng học phí; so cùng kỳ.
7. **Độ trễ**: gian lận báo muộn, khiếu nại mở nhiều ngày, thu hồi sau xóa nợ. Ghi ngày chốt dữ liệu.
8. **Dữ liệu nhạy cảm**: chỉ lấy cột cần cho mục đích đã thông báo với khách, che định danh trước khi phân tích.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một giao dịch, một dòng cho một khoản vay mỗi cuối tháng với dư nợ và số ngày quá hạn, một dòng cho một lần liên hệ thu hồi. Khóa nối là mã khách, mã giao dịch, mã khoản vay, mã đơn vị chấp nhận và ngày.

## 3. Hệ thống chứa dữ liệu

Ví dụ phần mềm thường gặp (chỉ là ví dụ, không phải khuyến nghị):

| Hệ thống | Vai trò | Dữ liệu điển hình | Ví dụ |
|---|---|---|---|
| Lõi ví (core wallet) | Quản lý tài khoản ví, số dư, bút toán | Giao dịch, số dư, trạng thái ví, phí | hệ thống lõi ví nội bộ, kho dữ liệu giao dịch |
| Khởi tạo và quản lý khoản vay (LOS, LMS) | Loan Origination System nhận và duyệt hồ sơ; Loan Management System quản lý sau giải ngân | Hồ sơ, điểm tín dụng, lịch trả nợ, số ngày quá hạn | hệ thống khởi tạo và quản lý khoản vay nội bộ, FICO, Finacle |
| Cổng thanh toán, chuyển mạch | Nối ví với ngân hàng, thẻ, đơn vị chấp nhận | Mã lỗi, thời gian phản hồi, tệp đối soát | cổng thanh toán nội bộ, tệp đối soát NAPAS, tổ chức thẻ |
| eKYC | electronic Know Your Customer, định danh khách hàng điện tử | Ảnh giấy tờ, kết quả đối chiếu khuôn mặt | giải pháp eKYC nội bộ, VNPT eKYC, FPT.AI |
| Phân tích ứng dụng | Ghi hành vi trên ứng dụng | Lượt mở, màn hình, bước bỏ dở, kênh cài đặt | Firebase, AppsFlyer, Adjust, Amplitude |
| CRM | Customer Relationship Management, quản lý quan hệ khách hàng | Phân khúc, chiến dịch, sản phẩm đang dùng | Salesforce, Microsoft Dynamics 365, công cụ gửi tin nội bộ |
| Thu hồi nợ | Phân công và ghi kết quả nhắc nợ | Lịch gọi, cam kết trả, số tiền thu | phần mềm thu hồi nợ, tổng đài tự động |
| Chống gian lận | Luật và mô hình cảnh báo theo thời gian thực | Cảnh báo, kết quả xử lý, thiết bị, danh sách đen | bộ luật cảnh báo nội bộ, FICO Falcon, dữ liệu SIMO |
| CIC | Trung tâm Thông tin tín dụng Quốc gia Việt Nam | Lịch sử vay và nhóm nợ tại các tổ chức | cổng thông tin của CIC |
| Tổng đài, khiếu nại | Tiếp nhận yêu cầu khách hàng | Lý do liên hệ, thời gian xử lý | Zendesk, Genesys, phần mềm tổng đài |
| Kế toán, ERP | Enterprise Resource Planning, hoạch định nguồn lực | Doanh thu, chi phí vốn, dự phòng | SAP, Oracle, Bravo, Fast |

Bên ngoài hệ thống lõi còn có: nền tảng quảng cáo (chi phí theo kênh), cổng quản lý đơn vị chấp nhận, giám sát hệ thống (thời điểm sự cố, độ trễ), theo dõi nguồn vốn (hợp đồng vay, lịch đáo hạn) và thống kê thị trường của Ngân hàng Nhà nước.

## 4. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Tỷ lệ giữ chân tháng thứ ba của nhóm khách tháng 6 so với nhóm tháng 3 | So tổng thể mà không tách nhóm khách cũ và mới |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Chi phí tín dụng so với khẩu vị rủi ro đã duyệt | Kế hoạch đặt theo dư nợ, còn dư nợ tăng quá nhanh làm tỷ lệ nợ xấu trông đẹp |
| Với nhóm tương đồng | Ở mức nào so với ngành? | Tỷ lệ nợ xấu so với công ty cùng cơ cấu sản phẩm | So công ty cho vay tiền mặt với công ty trả góp hàng điện máy |

Với nhóm khách và đợt giải ngân, luôn so ở **cùng độ tuổi**. Với một thay đổi do doanh nghiệp tạo ra (khuyến mại, luật chặn, kịch bản nhắc nợ), so với **nhóm đối chứng**; so trước với sau không đủ.

## 5. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 02, 09, 14, 20 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 27, 30 |
| Thay đổi theo thời gian thế nào? | Đường, có đường ngưỡng | PT 03, 05, 18, 25 |
| Phần nào tạo ra mức tăng, mức giảm, mất đi qua từng bước? | Thác nước, thanh hai chiều, phễu | PT 01, 07, 10, 12, 15, 21, 24 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán | PT 04, 22 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 11, 23, 29 |
| Trước và sau, nhiều thước đo cạnh nhau? | Quả tạ, khung nhỏ cạnh nhau | PT 19, 28 |
| So các nhóm, nhóm thử với nhóm đối chứng? | Cột, cột nhóm | PT 08, 13, 16 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 06, 17, 26 |

- Mỗi biểu đồ một ý, tiêu đề là câu kết luận.
- Hai số khác phạm vi hoặc khác cách đo không đặt chung một trục.
- Đánh dấu mốc hiệu lực quy định, mốc phát hành ứng dụng và kỳ chưa đủ dữ liệu ngay trên biểu đồ.

## 6. Cấp độ dữ liệu và lộ trình áp dụng

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân cấp độ là nhận định của tác giả, không phải chuẩn ngành.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Mỗi bộ phận tự kéo số từ hệ thống riêng; người dùng hoạt động, nợ xấu, chi phí thu hút có nhiều định nghĩa | PT 01, 05, 10, 17, 27: phễu mở ví, mức hoạt động, giá trị thanh toán, dịch chuyển nhóm nợ, giao dịch thành công |
| 2. Chuẩn hóa | Một mã khách hàng xuyên suốt ví và khoản vay; định nghĩa thống nhất; báo cáo theo nhóm khách và theo đợt giải ngân | Thêm PT 02, 06, 11, 12, 18, 20, 21, 28: chi phí thu hút, giữ chân, tỷ lệ thu phí, biên mỗi giao dịch, tổn thất theo đợt, dự phòng, biên sau rủi ro, đối soát |
| 3. Dự báo và tối ưu | Mô hình rời bỏ, mô hình tín dụng có giám sát, chống gian lận thời gian thực, thử nghiệm có đối chứng | Thêm PT 09, 13, 16, 22, 23, 25: giá trị vòng đời, khuyến mại, chấm điểm, định giá, thanh khoản, gian lận |

**Kế hoạch 90 ngày để hiểu domain**

1. **Ngày 1-30: đi theo một giao dịch và một khoản vay.** Tự mở ví, thanh toán tại quán, rồi lần theo giao dịch đó qua hệ thống lõi, cổng thanh toán, tệp đối soát tới sổ kế toán. Ngồi cạnh người xét duyệt và nghe một ca nhắc nợ. Vẽ lại cây chỉ số nhóm C hoặc nhóm D cho chính đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (ví dụ PT 01, 05, 06, 10, 12 với ví; PT 15, 17, 18, 20, 21 với cho vay), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với sản phẩm, rủi ro và tài chính. Đặc biệt thống nhất thế nào là khách hoạt động, thế nào là nợ xấu và khuyến mại được tính vào đâu.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ doanh thu thanh toán đứng yên dù giao dịch tăng. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu từ ít nhất ba hệ thống, trình bày kết quả kèm hành động đề xuất và người phụ trách.

**Vai trò của AI.** AI hỗ trợ được ở ba tầng: phát hiện bất thường (tỷ lệ thành công của một ngân hàng giảm đột ngột, một kênh nhiều khoản vay không trả kỳ đầu), trả lời câu hỏi bằng ngôn ngữ tự nhiên, và hỗ trợ quyết định (kênh nhắc nợ, mức hoàn tiền, ngưỡng duyệt). AI chỉ trả lời đúng khi định nghĩa chỉ số đã thống nhất. Trợ lý AI cần kiểm soát ai được xem gì, che định danh và truy vết được câu trả lời; quyết định duyệt vay phải giải thích được và có người chịu trách nhiệm.

## 7. Sổ tay công thức

Bản rút gọn; điều kiện áp dụng và lưu ý nằm trong file PT.

| PT | Chỉ số chính | Công thức rút gọn |
|---|---|---|
| 01 | Tỷ lệ hoàn tất mở ví | Ví mở thành công / Người bắt đầu đăng ký |
| 02 | Chi phí thu hút khách (CAC) | Chi phí thu hút / Khách kích hoạt mới |
| 03 | Tỷ lệ kích hoạt ngày N | Ví có giao dịch trong N ngày / Ví mở mới |
| 04 | Biên bình quân theo phân khúc | Biên đóng góp phân khúc / Khách hoạt động |
| 05 | Mức gắn kết | DAU bình quân / MAU |
| 06 | Tỷ lệ giữ chân tháng N | Khách còn giao dịch tháng N / Khách ban đầu của nhóm |
| 07 | Tỷ lệ ngủ đông | Khách chuyển sang ngủ đông / Khách đầu kỳ |
| 08 | Số sản phẩm mỗi khách | Tổng sản phẩm đang dùng / Khách hoạt động |
| 09 | LTV/CAC | Biên mỗi tháng × Số tháng gắn bó / CAC |
| 10 | Giá trị thanh toán (TPV) | Khách × Tần suất × Giá trị bình quân |
| 11 | Tỷ lệ thu phí | Doanh thu / Giá trị giao dịch |
| 12 | Biên đóng góp mỗi giao dịch | Doanh thu − Chi phí biến đổi |
| 13 | Chi phí mỗi giao dịch tăng thêm | Chi khuyến mại / Giao dịch tăng thêm |
| 14 | Tỷ lệ đơn vị hoạt động | Đơn vị có từ 5 giao dịch trong 30 ngày / Đơn vị đã ký |
| 15 | Tỷ lệ phê duyệt | Hồ sơ được duyệt / Hồ sơ đã gửi |
| 16 | Tỷ lệ xấu theo nhóm điểm | Khoản quá hạn trên 90 ngày / Khoản giải ngân |
| 17 | Tỷ lệ chuyển nhóm nợ | Dư nợ từ nhóm i sang nhóm j / Dư nợ nhóm i |
| 18 | Tỷ lệ xấu lũy kế theo tuổi | Số tiền từng quá hạn trên 90 ngày / Số tiền giải ngân |
| 19 | Tỷ lệ kiểm soát | 100% − Tỷ lệ trượt nhóm |
| 20 | Tỷ lệ bao phủ nợ xấu | Tổng dự phòng / Dư nợ xấu |
| 21 | Biên sau rủi ro | NIM − Chi phí tín dụng |
| 22 | Chênh lệch định giá | Lợi suất thực thu − Lợi suất tối thiểu |
| 23 | Tỷ lệ thanh khoản | Tài sản thanh khoản cao / Vốn bán buôn |
| 24 | ROA sản phẩm | Lợi nhuận sản phẩm / Tài sản bình quân |
| 25 | Tỷ lệ tổn thất gian lận | Tổn thất gian lận / Giá trị giao dịch |
| 26 | Tỷ lệ hồ sơ đầy đủ | Hồ sơ đủ, còn hiệu lực / Tổng hồ sơ |
| 27 | Tỷ lệ giao dịch thành công | Giao dịch thành công / Lần thử |
| 28 | Số lệch trên một triệu | Giao dịch không khớp / Tổng giao dịch |
| 29 | Chi phí phục vụ mỗi khách | Chi phí phục vụ / Khách hoạt động |
| 30 | Tỷ lệ khiếu nại | Khiếu nại / Khách hoạt động |

## 8. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|---|---|---|
| AML | Anti-Money Laundering | Phòng chống rửa tiền |
| ATM | Automated Teller Machine | Máy rút tiền tự động |
| AUC | Area Under the Curve | Diện tích dưới đường cong, đo khả năng phân biệt |
| CAC | Customer Acquisition Cost | Chi phí thu hút khách hàng |
| CIC | Credit Information Center | Trung tâm Thông tin tín dụng Quốc gia Việt Nam |
| CIR | Cost-to-Income Ratio | Tỷ lệ chi phí trên thu nhập |
| Cohort | Cohort | Nhóm khách vào cùng kỳ, theo dõi cùng nhau |
| CRM | Customer Relationship Management | Quản lý quan hệ khách hàng |
| DAU, MAU | Daily / Monthly Active Users | Người dùng hoạt động theo ngày, theo tháng |
| EAD | Exposure at Default | Dư nợ tại thời điểm vỡ nợ |
| eKYC | electronic Know Your Customer | Định danh khách hàng điện tử |
| ERP | Enterprise Resource Planning | Hoạch định nguồn lực doanh nghiệp |
| GDP | Gross Domestic Product | Tổng sản phẩm trong nước |
| KS | Kolmogorov-Smirnov | Hệ số đo khoảng cách hai phân phối |
| KYC | Know Your Customer | Nhận biết khách hàng |
| LGD | Loss Given Default | Tỷ lệ mất vốn khi vỡ nợ |
| LMS, LOS | Loan Management / Origination System | Hệ thống quản lý, khởi tạo khoản vay |
| LTV | Lifetime Value | Giá trị vòng đời khách hàng |
| NAPAS | National Payment Corporation of Vietnam | Công ty Cổ phần Thanh toán Quốc gia Việt Nam |
| NIM | Net Interest Margin | Biên lãi thuần |
| OTP | One-Time Password | Mã xác thực dùng một lần |
| PD | Probability of Default | Xác suất vỡ nợ |
| POS | Point of Sale | Thiết bị chấp nhận thẻ tại điểm bán |
| QR | Quick Response | Mã phản hồi nhanh |
| ROA | Return on Assets | Tỷ suất lợi nhuận trên tài sản |
| Roll rate | Roll rate | Tỷ lệ trượt sang nhóm quá hạn xấu hơn |
| SIMO | Hệ thống của Ngân hàng Nhà nước | Hỗ trợ quản lý, giám sát, phòng ngừa rủi ro gian lận trong thanh toán |
| Take rate | Take rate | Tỷ lệ thu phí, doanh thu trên giá trị giao dịch |
| TPV | Total Payment Volume | Tổng giá trị thanh toán |
| Vintage | Vintage | Đợt giải ngân, các khoản vay giải ngân cùng kỳ |
