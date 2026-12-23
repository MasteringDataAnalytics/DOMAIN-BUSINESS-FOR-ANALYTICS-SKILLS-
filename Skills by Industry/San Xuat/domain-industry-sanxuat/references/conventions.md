# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Hệ thống chứa dữ liệu · 4 Ba loại so sánh · 5 Chọn biểu đồ · 6 Cấp độ dữ liệu và lộ trình áp dụng · 7 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong nhà máy nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Công suất | Thiết kế, khả dụng (sau bảo trì, ca làm), kế hoạch | Báo so với thiết kế và so với khả dụng; ghi rõ mẫu số | Cùng sản lượng, mức sử dụng chênh nhiều điểm giữa hai mẫu số |
| Thời gian kế hoạch trong OEE | Có hay không trừ nghỉ ca, bảo trì kế hoạch, không có đơn hàng | Trừ nghỉ ca và thời gian không có kế hoạch sản xuất; bảo trì kế hoạch tính là dừng | OEE giữa các nhà máy không so được nếu khác cách trừ |
| Chu kỳ lý tưởng | Chu kỳ thiết kế, chu kỳ tốt nhất đã đạt, chu kỳ định mức | Chu kỳ thiết kế hoặc tốt nhất đã kiểm chứng | Đặt quá thấp làm hiệu suất vượt 100% |
| Sản phẩm đạt | Đạt lần đầu, đạt sau sửa, đạt khi xuất kho | Đạt lần đầu cho FPY và OEE; hàng sửa lại tính riêng | Đếm hàng sửa lại làm chất lượng trông tốt hơn thực tế |
| Giá thành | Thực tế hay định mức; có gồm chi phí chung, khấu hao | Thực tế đầy đủ, kèm chênh lệch so với định mức tách theo lượng và giá | Thiếu chi phí chung thì sản phẩm cỡ lô nhỏ trông lãi hơn thực tế |
| Lead time | Từ lúc nhận đơn, phát lệnh hay bắt đầu gia công; tới lúc xong hay lúc giao | Từ phát lệnh tới nhập kho thành phẩm; ghi riêng lead time với khách | Lẫn hai cách đo làm cam kết giao hàng sai |
| Tồn kho | Theo giá vốn, bình quân đầu cuối hay bình quân tháng; gồm hay không WIP | Theo giá vốn, bình quân tháng, tách nguyên vật liệu, WIP, thành phẩm | Gộp WIP vào thành phẩm che điểm nghẽn |
| Sai số dự báo | MAPE, WAPE, độ lệch có dấu; mức mã hàng hay tổng | WAPE ở mức mã hàng và tháng, báo kèm độ lệch | Sai số ở mức tổng nhỏ hơn nhiều so với mức mã |
| Phát thải | Phạm vi 1, 2, 3; hệ số nào, năm nào | Phạm vi 1 và 2 theo hệ số chính thức năm báo cáo | Dùng hệ số cũ hoặc của nước khác làm sai chi phí CBAM |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Thời gian**: tổng chạy cộng dừng phải bằng thời gian kế hoạch của ca; lệch là dừng ngắn không ghi hoặc ca ghi trùng.
2. **Hiệu suất**: trên 100% nghĩa là chu kỳ lý tưởng sai hoặc sản lượng ghi thừa.
3. **Chất lượng**: số đạt không lớn hơn số đưa vào; hàng sửa lại có cờ riêng.
4. **Mã vật tư, mã sản phẩm**: đổi mã, thay thế vật tư, BOM nhiều phiên bản; nối về phiên bản đúng theo ngày sản xuất.
5. **Nguồn**: sổ ca nhập tay và MES lệch nhau, ERP ghi theo ngày nhập kho, MES theo ngày sản xuất; chốt nguồn chuẩn cho từng chỉ số. Khảo sát CEL cho thấy 71% nhà máy vẫn nhập liệu bằng tay, nên luôn kiểm tra nguồn gốc con số.
6. **Đơn giá theo thời gian**: thuế, giá điện, lương tối thiểu, tỷ giá phải lưu theo ngày hiệu lực.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một lần dừng máy, một dòng cho một ca trên một máy, một dòng cho một lô sản xuất.

## 3. Hệ thống chứa dữ liệu

Người phân tích dữ liệu sản xuất cần biết tên và vai trò của các hệ thống trong nhà máy, vì mỗi chỉ số trong ebook lấy dữ liệu từ một hoặc vài hệ thống dưới đây.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| ERP | Enterprise Resource Planning, hoạch định nguồn lực doanh nghiệp | Đơn hàng, lệnh sản xuất, định mức nguyên vật liệu, tồn kho, giá vốn |
| MES | Manufacturing Execution System, hệ thống điều hành sản xuất | Sản lượng theo ca, thời gian dừng máy, tốc độ, phế phẩm theo công đoạn |
| SCADA, IoT | Giám sát, điều khiển và thu thập dữ liệu; cảm biến kết nối mạng (Internet of Things) | Nhiệt độ, áp suất, rung động, trạng thái chạy dừng theo giây |
| CMMS | Computerized Maintenance Management System, hệ thống quản lý bảo trì | Lệnh bảo trì, lịch sử hỏng hóc, phụ tùng thay thế |
| QMS | Quality Management System, hệ thống quản lý chất lượng | Kết quả kiểm tra, lỗi, khiếu nại, hành động khắc phục |
| WMS | Warehouse Management System, hệ thống quản lý kho | Vị trí lưu kho, nhập xuất, lấy hàng |
| PLM | Product Lifecycle Management, quản lý vòng đời sản phẩm | Bản vẽ, phiên bản thiết kế, định mức kỹ thuật |
| EMS | Energy Management System, hệ thống quản lý năng lượng | Điện, khí, hơi, nước theo khu vực và theo giờ |
| EHS | Environment, Health and Safety, quản lý an toàn, sức khỏe và môi trường | Sự cố, tai nạn, quan trắc, chất thải, hồ sơ tuân thủ |

*Bảng 3.1. Các hệ thống chứa dữ liệu trong nhà máy.*

Ví dụ phần mềm thường gặp theo nhóm hệ thống (chỉ là ví dụ, không phải khuyến nghị; ở doanh nghiệp nhỏ nhiều "hệ thống" vẫn là bảng tính):

| Hệ thống | Ví dụ phần mềm |
|---|---|
| Hoạch định nguồn lực (ERP) | SAP S/4HANA, Oracle, Odoo |
| Điều hành sản xuất (MES) | Siemens Opcenter, AVEVA MES |
| Giám sát máy, cảm biến (SCADA, IoT) | Siemens WinCC, Ignition |
| Quản lý bảo trì (CMMS) | IBM Maximo, Fiix, UpKeep |
| Quản lý chất lượng (QMS) | SAP QM, ETQ, MasterControl |
| Quản lý kho (WMS) | SAP EWM, Manhattan, Odoo Kho |
| Vòng đời sản phẩm (PLM) | Siemens Teamcenter, PTC Windchill |
| Quản lý năng lượng (EMS) | Schneider EcoStruxure, Siemens SENTRON |
| Kế toán | MISA, Fast, Bravo |
| Nhân sự, chấm công | MISA AMIS, Base, 1Office |
| Thu mua | SAP Ariba, mô-đun mua hàng của ERP |
| Vận chuyển, xuất khẩu | GHN, Viettel Post, hãng tàu |
| Khách hàng, dịch vụ (CRM) | Salesforce, HubSpot, Getfly |
| An toàn, môi trường (EHS) | Enablon, Intelex |
| Kế hoạch sản xuất | SAP IBP, Asprova, Excel |
| Dữ liệu thống kê bên ngoài | Cục Thống kê, S&P Global, EVN |
| Hồ sơ, bảng tính nội bộ | Excel, Google Sheets, SharePoint |

## 4. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | OEE tháng này so với trung bình 6 tháng | So tháng có bảo trì lớn với tháng không có |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Sản lượng so với kế hoạch sản xuất chính | Mục tiêu đặt theo công suất thiết kế, không theo thực tế |
| Với nhóm tương đồng | Ở mức nào so với dây chuyền hoặc doanh nghiệp tương tự? | Hai nhà máy cùng sản phẩm; số liệu tham chiếu ngành | So dây chuyền tự động với dây chuyền thủ công |

*Bảng 3.2. Ba loại so sánh và bẫy thường gặp.*

## 5. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong ebook | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 01, 11, 31, 34 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 07, 27 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 06, 08, 12, 17, 20, 28, 47 |
| Phần nào tạo ra mức tăng, mức giảm? | Thác nước | PT 02, 21, 29, 35 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 19, 24, 33, 40 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 04, 18, 25, 32, 41 |
| Trước và sau, kế hoạch và thực tế khác nhau thế nào? | Quả tạ, xếp chồng hoặc khung nhỏ trước và sau | PT 10, 22, 26, 36, 37 |
| Mất đi bao nhiêu qua từng bước? | Phễu | PT 39 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt, thanh đo so với mục tiêu | PT 13, 42 |

*Bảng 3.3. Chọn loại biểu đồ theo câu hỏi.*

## 6. Cấp độ dữ liệu và lộ trình áp dụng

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân cấp độ là nhận định của tác giả, không phải chuẩn ngành.

Không ai cần nắm cả 47 phân tích cùng lúc. Cách hiệu quả nhất là hiểu cách nhà máy tạo ra sản phẩm và tiền trước, bắt đầu từ một nhóm nhỏ chỉ số có tác động lớn, thống nhất định nghĩa với người dùng, rồi mở rộng dần. Phần này là nhận định và khuyến nghị của tác giả.

### Nhà máy của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết nhà máy đang ở cấp độ nào về dữ liệu, vì mỗi cấp cần một nhóm phân tích khác nhau. Khảo sát CEL cho thấy phần lớn nhà máy được hỏi đã có ERP hoặc MES nhưng 71% vẫn nhập và theo dõi dữ liệu bằng tay, nên nhiều nhà máy Việt Nam đang ở giữa cấp 1 và cấp 2.[9]

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Sản lượng, tồn kho, lỗi ghi bằng tay hoặc xuất từ ERP ra bảng tính; mỗi bộ phận một bộ số | PT 01, 02, 06, 07, 32: công suất, OEE, tồn kho, lỗi, cơ cấu giá vốn |
| 2. Chuẩn hóa | Dữ liệu từ MES, CMMS được thu tự động; định nghĩa chỉ số thống nhất; báo cáo hằng ngày | Thêm PT 09, 11, 12, 18, 27, 30, 35: bảo trì, điểm nghẽn, kế hoạch, BOM, dừng máy, năng lượng, vốn lưu động |
| 3. Dự báo và tối ưu | Dữ liệu cảm biến, mô hình dự báo, mô phỏng, AI hỗ trợ quyết định | Thêm PT 08, 17, 24, 28, 34, 41, 46: mở rộng công suất, vùng đệm, tự động hóa, bảo trì dự đoán, ROIC, phát thải, mạng lưới |

*Bảng 4.1. Ba cấp độ trưởng thành phân tích dữ liệu nhà máy. Nguồn: nhận định của tác giả.*

### Kế hoạch 90 ngày để hiểu domain sản xuất

1. **Ngày 1-30: hiểu nhà máy.** Đi một vòng sàn sản xuất theo đường đi của sản phẩm, từ kho nguyên vật liệu tới kho thành phẩm. Vẽ lại cây chỉ số nhóm A cho chính nhà máy mình, ghi rõ mỗi chỉ số lấy từ hệ thống nào. Ngồi cùng một trưởng ca và một kỹ thuật viên bảo trì để hỏi họ nhìn con số nào mỗi sáng và vì sao.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 01, 02, 06, 07, 09, 32), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với sản xuất và kế toán. Đặc biệt thống nhất "thời gian kế hoạch" trong OEE và cách ghi lý do dừng máy.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ sản lượng một dây chuyền không đạt kế hoạch. Đi xuống cây chỉ số để tìm nguyên nhân, trình bày kết luận bằng một câu, kèm biểu đồ và đề xuất hành động.

**Hai vai trò, một ngôn ngữ**

Data Analyst tính đúng con số, Business User ra quyết định từ con số. Ở nhà máy, Business User là quản đốc, trưởng bảo trì, trưởng kế hoạch, giám đốc nhà máy. Hai bên chỉ làm việc hiệu quả khi **dùng chung một định nghĩa chỉ số** và cùng hiểu chỉ số đó nằm ở đâu trên cây chỉ số của nhà máy.

### Vai trò của AI trong phân tích sản xuất

Đến năm 2027, AI có thể hỗ trợ nhà máy ở ba tầng: tự động phát hiện bất thường (máy rung bất thường, tỷ lệ lỗi tăng ở một ca, điện tiêu thụ vượt mức), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao OEE dây chuyền 2 tuần này giảm?"), và đề xuất hành động. Khảo sát CEL ghi nhận 57% nhà máy được hỏi đã dùng AI hoặc phân tích dự đoán ở mức nào đó.[9]

AI chỉ trả lời đúng khi nhà máy đã có định nghĩa chỉ số thống nhất. Nếu sản xuất và bảo trì tính "thời gian dừng máy" theo hai cách, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: thứ tự đúng là tư duy và dữ liệu trước, AI sau. Nhà máy nào đã chuẩn hóa được các phân tích cốt lõi trong ebook này sẽ là nhà máy tận dụng AI nhanh và an toàn nhất.

- Hiểu đường đi của sản phẩm và tiền trong nhà máy trước, rồi bắt đầu từ 8-10 chỉ số cốt lõi.
- Data Analyst và Business User cần thống nhất định nghĩa trước khi làm báo cáo.
- AI hiệu quả nhất khi đứng trên nền dữ liệu và định nghĩa đã chuẩn hóa.

## 7. Thuật ngữ

| Thuật ngữ | Tên đầy đủ | Giải thích |
|----|------------|------------|
| BOM | Bill of Materials | Định mức nguyên vật liệu, linh kiện của sản phẩm |
| CapEx | Capital Expenditure | Chi đầu tư tài sản cố định |
| CBAM | Carbon Border Adjustment Mechanism | Cơ chế điều chỉnh carbon biên giới của EU |
| CCC | Cash Conversion Cycle | Chu kỳ chuyển đổi tiền mặt |
| CMMS | Computerized Maintenance Management System | Phần mềm quản lý bảo trì |
| COGS | Cost of Goods Sold | Giá vốn hàng bán |
| COPQ | Cost of Poor Quality | Chi phí chất lượng kém |
| CRM | Customer Relationship Management | Hệ thống quản lý quan hệ khách hàng |
| CV | Coefficient of Variation | Hệ số biến động |
| DIO | Days Inventory Outstanding | Số ngày tồn kho |
| DPO | Days Payable Outstanding | Số ngày phải trả |
| DSO | Days Sales Outstanding | Số ngày phải thu |
| EHS | Environment, Health and Safety | An toàn, sức khỏe và môi trường |
| EMS | Energy Management System | Hệ thống quản lý năng lượng |
| ERP | Enterprise Resource Planning | Hệ thống hoạch định nguồn lực doanh nghiệp |
| ETS | Emissions Trading System | Hệ thống giao dịch phát thải |
| FDI | Foreign Direct Investment | Đầu tư trực tiếp nước ngoài |
| FPY | First Pass Yield | Tỷ lệ đạt ngay lần đầu |
| IoT | Internet of Things | Cảm biến, thiết bị kết nối mạng |
| IIP | Index of Industrial Production | Chỉ số sản xuất công nghiệp |
| MES | Manufacturing Execution System | Hệ thống điều hành sản xuất |
| MTBF | Mean Time Between Failures | Thời gian bình quân giữa hai lần hỏng |
| MTO | Make-to-Order | Sản xuất theo đơn hàng |
| MTS | Make-to-Stock | Sản xuất để tồn kho |
| MTTR | Mean Time To Repair | Thời gian sửa chữa bình quân |
| NOPAT | Net Operating Profit After Tax | Lợi nhuận hoạt động sau thuế |
| NPI | New Product Introduction | Ra mắt sản phẩm mới |
| NPV | Net Present Value | Giá trị hiện tại ròng |
| OTIF | On-Time In-Full | Giao đúng hạn và đủ hàng |
| OEE | Overall Equipment Effectiveness | Hiệu suất thiết bị tổng thể |
| PdM | Predictive Maintenance | Bảo trì dự đoán |
| PLM | Product Lifecycle Management | Quản lý vòng đời sản phẩm |
| PMI | Purchasing Managers' Index | Chỉ số nhà quản trị mua hàng |
| PPM | Parts Per Million | Số lỗi trên một triệu sản phẩm |
| QMS | Quality Management System | Hệ thống quản lý chất lượng |
| ROI | Return on Investment | Tỷ suất sinh lời trên vốn đầu tư |
| ROIC | Return on Invested Capital | Lợi nhuận trên vốn đầu tư |
| RTY | Rolled Throughput Yield | Hiệu suất thu hồi toàn chuyền |
| SCADA | Supervisory Control and Data Acquisition | Hệ thống giám sát, điều khiển và thu thập dữ liệu |
| SMED | Single-Minute Exchange of Die | Phương pháp đổi khuôn nhanh |
| TRIR | Total Recordable Incident Rate | Tỷ lệ sự cố phải ghi nhận |
| VMI | Vendor-Managed Inventory | Tồn kho do nhà cung cấp quản lý |
| WACC | Weighted Average Cost of Capital | Chi phí vốn bình quân |
| WIP | Work in Process | Bán thành phẩm, hàng đang sản xuất dở |
| WMS | Warehouse Management System | Hệ thống quản lý kho |

*Bảng B.1. Thuật ngữ dùng trong ebook.*

## Nguồn

- [9] [HAWA: Chuyển đổi số sản xuất Việt Nam tiến sâu vào vận hành thực tế (khảo sát CEL)](https://hawa.vn/chuyen-doi-so-san-xuat-viet-nam-tien-sau-vao-van-hanh-thuc-te/)
