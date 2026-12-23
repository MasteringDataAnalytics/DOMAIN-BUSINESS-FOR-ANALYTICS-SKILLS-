# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Hệ thống chứa dữ liệu · 4 Ba loại so sánh · 5 Chọn biểu đồ · 6 Cấp độ dữ liệu và lộ trình áp dụng · 7 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong nhà mạng nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Thuê bao | Đăng ký, hoạt động 30 ngày, hoạt động 90 ngày; có tính SIM máy móc (IoT), SIM dữ liệu | Hoạt động có phát sinh cước trong 30 ngày; tách trả trước, trả sau, IoT | Số đăng ký trả trước cao hơn nhiều so với số hoạt động |
| Doanh thu | Hợp nhất, thuần, dịch vụ viễn thông | Doanh thu dịch vụ cho ARPU; ghi rõ khi dùng số hợp nhất | Cùng doanh nghiệp, các số chênh nhau hàng nghìn tỷ đồng |
| ARPU | Trên thuê bao đăng ký hay hoạt động; gồm hay không doanh thu thiết bị, kết nối | Doanh thu dịch vụ tháng / thuê bao hoạt động bình quân | Dùng thuê bao đăng ký làm ARPU thấp hơn thực tế |
| Rời mạng | Chủ động (chuyển mạng, hủy), thụ động (hết hạn không nạp); theo tháng hay năm | Rời mạng tháng trên thuê bao hoạt động bình quân; quy năm bằng 1 − (1 − tháng)^12 | Nhân rời mạng tháng với 12 làm sai khi tỷ lệ cao |
| Vùng phủ | Theo diện tích, theo dân số; mô phỏng hay đo kiểm; ngoài trời hay trong nhà | Phủ dân số theo ngưỡng tín hiệu đã ghi rõ, kèm đo kiểm | Phủ ngoài trời và trong nhà chênh nhiều điểm |
| Tốc độ | Trung vị đo chủ động (Ookla), trải nghiệm thụ động (Opensignal), đo kiểm nội bộ | Báo nguồn, kỳ và phương pháp; xem xu hướng nhiều tháng | Các bộ số chênh nhau nhiều lần |
| Địa bàn | Địa giới cũ hay 34 tỉnh, thành phố mới | Quy đổi mọi chuỗi về địa giới mới trước khi so | Xu hướng theo tỉnh bị gãy tại thời điểm sáp nhập |
| Chi phí phổ tần | Tiền trúng đấu giá một lần hay phân bổ theo năm giấy phép | Phân bổ theo số năm giấy phép cộng phí sử dụng hằng năm; ghi rõ là tính toán của tác giả | Ghi một lần làm lợi nhuận năm đấu giá lệch mạnh |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Số dư thuê bao**: đầu kỳ cộng mới trừ rời phải bằng cuối kỳ; lệch là thuê bao chuyển trạng thái (tạm khóa, chuyển gói, chuyển loại) chưa được tính.
2. **Nhiều SIM một người**: gộp theo người dùng khi phân tích khách hàng, trong phạm vi được phép theo mục đích và sự đồng ý.
3. **Thời gian đo**: chỉ số mạng ở giờ cao điểm, không lấy bình quân cả ngày; đo kiểm ghi rõ giờ, địa điểm, thiết bị.
4. **Địa bàn**: mã trạm, mã ô phủ sóng nối được về địa giới mới.
5. **Cước và đối soát**: bản ghi cuộc gọi, phiên dữ liệu giữa hệ thống tính cước, đối soát và kế toán phải khớp về tổng; lệch nhiều ở cuối kỳ và chuyển vùng.
6. **Dữ liệu cá nhân**: ẩn danh mã thuê bao trước khi phân tích, ghi lại mục đích sử dụng.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một thuê bao mỗi ngày, một dòng cho một ô mỗi giờ, một dòng cho một lệnh công việc.

## 3. Hệ thống chứa dữ liệu

Người phân tích dữ liệu viễn thông cần biết tên và vai trò của các hệ thống trong nhà mạng, vì mỗi chỉ số trong ebook lấy dữ liệu từ một hoặc vài hệ thống dưới đây.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| OSS, NMS | Operations Support System, hệ thống hỗ trợ vận hành; Network Management System, hệ thống quản lý mạng | Chỉ số hiệu năng trạm theo giờ, cảnh báo, sự cố, cấu hình, dung lượng |
| BSS | Business Support System, hệ thống hỗ trợ kinh doanh, gồm tính cước và đối soát | Bản ghi cuộc gọi, phiên dữ liệu (CDR), gói cước, hóa đơn, nạp tiền |
| CRM | Customer Relationship Management, quản lý quan hệ khách hàng | Hồ sơ thuê bao, kênh bán, khiếu nại, tương tác tổng đài |
| Đo kiểm trải nghiệm | Đo kiểm bằng xe chạy (drive test), đo từ thiết bị người dùng (crowdsource) | Tốc độ, độ trễ, tỷ lệ rớt cuộc gọi theo vị trí |
| GIS | Geographic Information System, hệ thống thông tin địa lý | Vị trí trạm, vùng phủ, dân số theo ô lưới, đường cáp |
| ERP | Enterprise Resource Planning, hoạch định nguồn lực doanh nghiệp | Dự án đầu tư, tài sản, mua sắm, kho vật tư, nhà cung cấp |
| FSM | Field Service Management, quản lý dịch vụ hiện trường | Lệnh công việc, kỹ thuật viên, thời gian xử lý, vật tư dùng |
| SIEM, SOC | Security Information and Event Management; Security Operations Center, trung tâm điều hành an ninh mạng | Nhật ký truy cập, cảnh báo an ninh, sự cố, lỗ hổng |

*Bảng 3.1. Các hệ thống chứa dữ liệu trong nhà mạng.*

Ví dụ phần mềm thường gặp theo nhóm hệ thống (chỉ là ví dụ, không phải khuyến nghị; ở doanh nghiệp nhỏ nhiều "hệ thống" vẫn là bảng tính):

| Hệ thống | Ví dụ phần mềm |
|---|---|
| Quản lý mạng (OSS, NMS) | Ericsson ENM, Huawei iMaster, Nokia NetAct |
| Tính cước, kinh doanh (BSS) | Amdocs, Ericsson Charging, Oracle BRM |
| Khách hàng (CRM, tổng đài) | Salesforce, Oracle Siebel, CRM nội bộ |
| Đo kiểm trải nghiệm | Ookla, Opensignal, TEMS, i-Speed |
| Bản đồ, quy hoạch (GIS) | Esri ArcGIS, QGIS, Atoll |
| Phổ tần, giấy phép | Hồ sơ giấy phép, cơ sở dữ liệu tần số |
| Tài sản, mua sắm (ERP) | SAP S/4HANA, Oracle ERP |
| Kế toán, tài chính | SAP FI, Oracle Financials, MISA |
| Kỹ thuật hiện trường (FSM) | ServiceNow FSM, Salesforce Field Service |
| Trung tâm dữ liệu, CDN, cloud | Akamai, Cloudflare, nền tảng cloud của nhà mạng |
| An ninh mạng (SOC, SIEM) | Splunk, IBM QRadar, Google Chronicle |
| Đối soát kết nối, chuyển vùng | Syniverse, BICS, hệ thống đối soát nội bộ |
| Nhân sự, đào tạo | SAP SuccessFactors, MISA AMIS, Base |
| Năng lượng trạm | Giám sát nguồn điện trạm, đồng hồ điện thông minh |
| Dữ liệu bên ngoài | Cục Viễn thông, Ookla, GSMA, GlobalData |
| Mobile Money, thanh toán | Nền tảng Mobile Money, cổng thanh toán |
| Pháp chế, tuân thủ | Hồ sơ pháp chế, công cụ quản lý tuân thủ |
| Hồ sơ, bảng tính nội bộ | Excel, Google Sheets, hồ sơ nội bộ |

## 4. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Rời mạng tháng này so với 6 tháng | So tháng có Tết với tháng thường |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Thuê bao 5G so với kế hoạch | Mục tiêu theo số trạm, không theo trải nghiệm |
| Với nhóm tương đồng | Ở mức nào so với vùng, đối thủ? | Tốc độ so với đối thủ cùng tỉnh | So trả trước Việt Nam với trả sau ở Mỹ |

*Bảng 3.2. Ba loại so sánh và bẫy thường gặp.*

## 5. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong ebook | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 06, 27, 37, 44 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 23, 29 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 03, 07, 14, 22, 24, 43, 46 |
| Phần nào tạo ra mức tăng, mức giảm? | Thác nước, thanh hai chiều | PT 09, 17, 25, 28, 36 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 04, 10, 15, 19, 34, 42 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 08, 21, 35, 40 |
| Trước và sau, kế hoạch và thực tế? | Quả tạ, khung nhỏ trước và sau | PT 12, 16, 18, 32, 41, 45 |
| So các nhóm trên hai chỉ số? | Cột nhóm | PT 11, 26, 30, 38 |
| Mất đi bao nhiêu qua từng bước? | Phễu | PT 13, 20 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt, thanh đo so với mục tiêu | PT 01, 02, 05, 31, 33, 39 |

*Bảng 3.3. Chọn loại biểu đồ theo câu hỏi.*

## 6. Cấp độ dữ liệu và lộ trình áp dụng

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân cấp độ là nhận định của tác giả, không phải chuẩn ngành.

Không ai cần nắm cả 46 phân tích cùng lúc. Cách hiệu quả nhất là hiểu nhà mạng tạo ra doanh thu và tiêu tốn chi phí ở đâu trước, bắt đầu từ một nhóm nhỏ chỉ số có tác động lớn, thống nhất định nghĩa với người dùng, rồi mở rộng dần. Phần này là nhận định và khuyến nghị của tác giả.

### Đơn vị của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết đơn vị mình đang ở cấp độ nào về dữ liệu, vì mỗi cấp cần một nhóm phân tích khác nhau. Nhà mạng thường có rất nhiều dữ liệu, nhưng dữ liệu mạng, dữ liệu cước và dữ liệu khách hàng thường nằm ở các hệ thống riêng với định nghĩa riêng.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Báo cáo xuất từ BSS, OSS, CRM ra bảng tính; mỗi bộ phận một định nghĩa thuê bao, rời mạng, ARPU | PT 01, 05, 24, 25, 26: vùng phủ, tốc độ, rời mạng, ARPU, thuê bao |
| 2. Chuẩn hóa | Dữ liệu mạng, cước, khách hàng được ghép theo thuê bao và vị trí; định nghĩa chỉ số thống nhất; báo cáo hằng ngày | Thêm PT 03, 04, 07, 18, 21, 27, 28, 33: 5G, hiệu quả đầu tư, lưu lượng, giá cước, phân khúc, SAC và LTV, NPS, hiện trường |
| 3. Dự báo và tối ưu | Mô hình dự báo rời mạng, dung lượng, mô phỏng sự cố, AI hỗ trợ quyết định | Thêm PT 02, 09, 14, 32, 37, 39, 42, 46: phổ tần, chia sẻ hạ tầng, cáp biển, kinh doanh liên tục, định giá phổ, an ninh, quốc tế, năng lượng |

*Bảng 4.1. Ba cấp độ trưởng thành phân tích dữ liệu nhà mạng. Nguồn: nhận định của tác giả.*

### Kế hoạch 90 ngày để hiểu domain viễn thông

1. **Ngày 1-30: hiểu nhà mạng.** Đi theo đường đi của một thuê bao: hòa mạng ở cửa hàng, dùng dữ liệu qua một trạm, phát sinh bản ghi cước, nạp tiền, gọi tổng đài khiếu nại. Vẽ lại cây chỉ số nhóm C cho chính đơn vị mình, ghi rõ mỗi chỉ số lấy từ hệ thống nào. Ngồi cùng một kỹ sư tối ưu mạng và một trưởng nhóm chăm sóc khách hàng để hỏi họ nhìn con số nào mỗi sáng và vì sao.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 01, 05, 07, 24, 25, 26), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với mạng lưới, kinh doanh và kế toán. Đặc biệt thống nhất "thuê bao hoạt động" và "rời mạng" cho thuê bao trả trước.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ rời mạng tăng ở một tỉnh. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu khiếu nại với chất lượng mạng tại vị trí, trình bày kết luận bằng một câu, kèm biểu đồ và đề xuất hành động.

**Hai vai trò, một ngôn ngữ**

Data Analyst tính đúng con số, Business User ra quyết định từ con số. Ở nhà mạng, Business User là kỹ sư quy hoạch mạng, trưởng kênh bán, trưởng chăm sóc khách hàng, giám đốc chi nhánh tỉnh, giám đốc tài chính. Hai bên chỉ làm việc hiệu quả khi **dùng chung một định nghĩa chỉ số** và cùng hiểu chỉ số đó nằm ở đâu trên cây chỉ số của nhà mạng.

### Vai trò của AI trong phân tích viễn thông

Đến năm 2027, AI có thể hỗ trợ nhà mạng ở ba tầng: tự động phát hiện bất thường (trạm xuống cấp, lưu lượng kết nối gian lận, rời mạng tăng ở một vùng), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao ARPU trả trước ở miền Trung tháng này giảm?"), và đề xuất hành động. Ericsson đã ghi nhận lưu lượng của ứng dụng AI tạo sinh tăng năm lần trong 18 tháng tại một nhà mạng, cho thấy AI vừa là công cụ vừa là nhu cầu mới đối với mạng lưới.[50]

AI chỉ trả lời đúng khi nhà mạng đã có định nghĩa chỉ số thống nhất. Nếu kinh doanh và tài chính tính "thuê bao hoạt động" theo hai cách, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: với nhà mạng, thứ tự đúng là tư duy, dữ liệu và quyền sử dụng dữ liệu trước, AI sau. Khi Luật Bảo vệ dữ liệu cá nhân đã có hiệu lực, một AI Agent hỏi đáp dữ liệu khách hàng cần được kiểm soát ai được hỏi gì và dữ liệu nào được dùng. Nhà mạng nào đã chuẩn hóa được các phân tích cốt lõi trong ebook này sẽ là nhà mạng tận dụng AI nhanh và an toàn nhất.

- Hiểu đường đi của thuê bao, lưu lượng và tiền trong nhà mạng trước, rồi bắt đầu từ 8-10 chỉ số cốt lõi.
- Data Analyst và Business User cần thống nhất định nghĩa thuê bao, rời mạng và ARPU trước khi làm báo cáo.
- AI hiệu quả nhất khi đứng trên nền dữ liệu đã chuẩn hóa và quyền sử dụng dữ liệu đã rõ ràng.

## 7. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|----|------------|------------|
| ARPU | Average Revenue Per User | Doanh thu bình quân trên mỗi thuê bao |
| BSS | Business Support System | Hệ thống hỗ trợ kinh doanh, gồm tính cước |
| CapEx | Capital Expenditure | Chi đầu tư |
| CDN | Content Delivery Network | Mạng phân phối nội dung |
| CDR | Call Detail Record | Bản ghi chi tiết cuộc gọi, phiên dữ liệu |
| CPE | Customer Premises Equipment | Thiết bị đầu cuối tại nhà khách hàng |
| CRM | Customer Relationship Management | Quản lý quan hệ khách hàng |
| EBITDA | Earnings Before Interest, Taxes, Depreciation and Amortization | Lợi nhuận trước lãi vay, thuế và khấu hao |
| ERP | Enterprise Resource Planning | Hoạch định nguồn lực doanh nghiệp |
| FSM | Field Service Management | Quản lý dịch vụ kỹ thuật hiện trường |
| GIS | Geographic Information System | Hệ thống thông tin địa lý |
| LTV | Lifetime Value | Giá trị vòng đời khách hàng |
| MEC | Multi-Access Edge Computing | Điện toán biên đa truy nhập |
| MTTD | Mean Time To Detect | Thời gian phát hiện sự cố bình quân |
| MTTR | Mean Time To Respond | Thời gian xử lý sự cố bình quân |
| MVNO | Mobile Virtual Network Operator | Nhà mạng di động ảo |
| NMS | Network Management System | Hệ thống quản lý mạng |
| NPS | Net Promoter Score | Chỉ số sẵn sàng giới thiệu |
| NPV | Net Present Value | Giá trị hiện tại ròng |
| OSS | Operations Support System | Hệ thống hỗ trợ vận hành |
| OTT | Over-the-Top | Dịch vụ nội dung, liên lạc trên Internet |
| PRB | Physical Resource Block | Khối tài nguyên vô tuyến |
| ROIC | Return on Invested Capital | Lợi nhuận trên vốn đầu tư |
| RPO | Recovery Point Objective | Lượng dữ liệu tối đa được phép mất khi có sự cố |
| RSRP | Reference Signal Received Power | Công suất tín hiệu tham chiếu thu được |
| RTO | Recovery Time Objective | Thời gian gián đoạn tối đa được phép |
| SA | Standalone | 5G độc lập, có mạng lõi 5G riêng |
| SAC | Subscriber Acquisition Cost | Chi phí thu hút một thuê bao mới |
| SIEM | Security Information and Event Management | Hệ thống quản lý thông tin và sự kiện an ninh |
| SINR | Signal to Interference plus Noise Ratio | Tỷ số tín hiệu trên nhiễu cộng tạp âm |
| SOC | Security Operations Center | Trung tâm điều hành an ninh mạng |
| VAS | Value-Added Services | Dịch vụ giá trị gia tăng |

*Bảng B.1. Thuật ngữ dùng trong ebook.*

## Nguồn

- [50] [Advanced Television: GenAI data traffic up five-fold in 18 months (Ericsson Mobility Report)](https://www.advanced-television.com/2026/11/30/report-genai-data-traffic-up-five-fold-in-18-months/)
