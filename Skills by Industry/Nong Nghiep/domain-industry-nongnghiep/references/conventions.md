# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu từ ruộng tới đơn hàng · 4 Hệ thống chứa dữ liệu · 5 Ba loại so sánh · 6 Chọn biểu đồ · 7 Cấp độ dữ liệu và lộ trình 90 ngày · 8 Chỗ đã hiệu chỉnh so với ebook · 9 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong doanh nghiệp nông nghiệp nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Sản lượng lúa | Lúa tươi khi cân, lúa khô quy chuẩn, gạo sau xay xát | Quy về độ ẩm 14% | Lúa cân ở độ ẩm 24% nặng hơn lúa chuẩn khoảng 13%; lúa so với gạo lệch khoảng một phần ba |
| Diện tích | Gieo trồng, thu hoạch, cho thu hoạch (cây lâu năm) | Diện tích thu hoạch cho năng suất; ghi riêng diện tích mất trắng | Sầu riêng năm 2026: khoảng 200.000 ha trồng, 129.500 ha cho thu hoạch |
| Vụ | Đông Xuân, Hè Thu, Thu Đông, Mùa; năm dương lịch; niên vụ cà phê (tháng 10 tới tháng 9 năm sau) | So cùng vụ với cùng vụ năm trước | Đông Xuân cao hơn Hè Thu khoảng 11 tạ/ha ngay trong năm bình thường |
| Thất thoát | Từ ruộng hay từ điểm cân; mất khối lượng hay cả giảm cấp | Từ ruộng tới nhập kho, theo chất khô; giảm cấp tính riêng bằng tiền | Không quy đổi độ ẩm thì nước bay hơi bị đếm thành thất thoát |
| Tỷ lệ thu hồi | Trên nguyên liệu tươi hay quy đổi; gạo nguyên hay tổng gạo | Thành phẩm chính trên nguyên liệu quy đổi; tấm ghi riêng | Gộp tấm vào gạo làm mất dấu phần giảm giá trị lớn nhất |
| Chi phí trực tiếp | Có hoặc không tính công gia đình, kiến thiết cơ bản, cán bộ kỹ thuật | Có công gia đình quy đổi và kiến thiết cơ bản phân bổ; nêu rõ | Bỏ qua thì cây lâu năm và vùng hộ gia đình trông lãi hơn thực tế |
| Doanh thu thuần | Trước hoặc sau chiết khấu ngoài hóa đơn, thưởng, phí trưng bày | Sau mọi khoản giảm trừ | Đảo thứ tự lãi lỗ giữa các kênh |
| Bẻ kèo | Mọi phần không giao, hay chỉ phần bán ra ngoài | Chỉ phần bán ra ngoài; mất mùa có xác nhận tách riêng | Dẫn tới phạt nhầm vùng bị thiên tai |
| Truy xuất đầy đủ | Có mã, hay có chuỗi liên kết đủ từ vùng trồng tới đơn hàng | Có chuỗi liên kết đủ, kiểm bằng diễn tập | Cả nước có 840.058 sản phẩm đăng ký nhưng chỉ 161.504 có dữ liệu truy xuất (11/2026) |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Độ ẩm**: mọi phiếu cân có độ ẩm không, có giá trị vô lý không (lúa dưới 10% hoặc trên 35%). Phiếu thiếu độ ẩm thì tách riêng, không tự điền số bình quân.
2. **Đơn vị**: tấn, tạ, kg; ha, công, sào. Công đất ở Đồng bằng sông Cửu Long có nơi tính 1.000 m², có nơi 1.300 m²; sào Bắc Bộ là 360 m², sào Trung Bộ là 500 m². Hỏi lại khi file ghi "công" hoặc "sào".
3. **Cân bằng khối lượng**: đầu vào bằng thành phẩm cộng phụ phẩm cộng hao hụt. Bước sau nặng hơn bước trước nghĩa là sai cân hoặc chưa quy đổi độ ẩm.
4. **Trùng phiếu, trùng lô**: một xe cân hai lần, một lô nhập hai kho.
5. **Diện tích**: lô có sản lượng mà không có diện tích, hoặc năng suất vượt xa tiềm năng giống, thường là hàng mua ngoài ghi vào mã vùng trồng liên kết.
6. **Lệch kỳ**: chi phí vật tư nằm ở vụ này nhưng doanh thu ghi ở quý sau. Ghép theo vụ, không theo tháng kế toán.

## 3. Mã nối dữ liệu từ ruộng tới đơn hàng

Lợi thế không nằm ở có nhiều dữ liệu mà ở nối được các mảnh. Chuỗi khóa tối thiểu:

```text
Mã vùng trồng, mã hộ, mã lô ruộng + vụ
   → Phiếu cân (mã lô ruộng, ngày, độ ẩm, tạp chất, cấp chất lượng)
      → Lô nguyên liệu (gom nhiều phiếu cân)
         → Lệnh sản xuất → Lô thành phẩm (SKU, hạn dùng)
            → Đơn hàng (khách hàng, thị trường, kênh)
```

Chỗ đứt thường gặp nhất là giữa phiếu cân và lô nguyên liệu (gom lô không ghi lại) và hàng mua qua thương lái, đại lý (không có mã vùng trồng). Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một phiếu cân, một dòng cho một ca trên một dây chuyền, một dòng cho một dòng đơn hàng.

## 4. Hệ thống chứa dữ liệu

Ở doanh nghiệp nhỏ, một số "hệ thống" vẫn là sổ giấy hoặc bảng tính.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| FMS | Farm Management System, quản lý nông trại, vùng trồng | Lô ruộng, giống, lịch vụ, vật tư, sản lượng |
| GIS, viễn thám | Geographic Information System, thông tin địa lý | Ranh giới lô, tọa độ, ảnh vệ tinh |
| IoT | Internet of Things, cảm biến, trạm thời tiết | Độ ẩm đất, mực nước, nhiệt độ kho |
| Thu mua, cân | Phần mềm thu mua tại điểm cân | Phiếu cân, độ ẩm, tạp chất, giá mua |
| LIMS | Laboratory Information Management System, kiểm nghiệm | Dư lượng, vi sinh, kim loại nặng |
| MES | Manufacturing Execution System, điều hành sản xuất | Sản lượng ca, hao hụt, dừng máy, năng lượng |
| WMS, TMS | Warehouse / Transport Management System, kho, vận tải | Tồn kho theo lô, nhiệt độ, chuyến xe |
| ERP | Enterprise Resource Planning, hoạch định nguồn lực | Giá vốn, công nợ, vay, tài sản, mua hàng |
| DMS, CRM | Quản lý phân phối, quản lý khách hàng | Đơn hàng, kênh bán, hàng trả về |
| Truy xuất | Mã lô, mã QR, cổng truy xuất quốc gia | Mã vùng trồng, mã cơ sở đóng gói |

## 5. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Năng suất vụ Đông Xuân năm nay so với Đông Xuân năm trước | So vụ Đông Xuân với vụ Hè Thu |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Sản lượng thu mua so với hợp đồng | Kế hoạch đặt theo diện tích, không theo sản lượng thương phẩm |
| Với nhóm tương đồng | Ở mức nào so với vùng, đối thủ? | Năng suất so với bình quân tỉnh cùng vụ | So năng suất lúa Việt Nam tính theo lúa với số liệu nước khác tính theo gạo |

## 6. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 05, 10, 19, 39 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 27, 29 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 09, 13, 21, 32, 36 |
| Phần nào tạo ra mức tăng, mức giảm, mất đi qua từng bước? | Thác nước, thanh hai chiều, phễu | PT 07, 12, 14, 25, 30, 33, 35 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 01, 03, 20, 42 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 11, 18, 23, 38 |
| Trước và sau, kế hoạch và thực tế? | Quả tạ, khung nhỏ trước và sau | PT 06, 15, 16, 17, 28, 40, 41 |
| So các nhóm trên hai chỉ số? | Cột nhóm | PT 04, 24, 37 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 02, 08, 22, 26, 31, 34 |

Mỗi biểu đồ một ý, tiêu đề là câu kết luận. Không đặt hai nguồn khác cách đo trên cùng một trục.

## 7. Cấp độ dữ liệu và lộ trình 90 ngày

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân loại này là nhận định của tác giả, không phải chuẩn ngành.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Sổ nông hộ, phiếu cân giấy, bảng tính; mỗi bộ phận một định nghĩa sản lượng, năng suất, giá thành | PT 01, 07, 12, 13, 25: năng suất, thất thoát, biên gộp theo cây, dòng tiền, thu hồi |
| 2. Chuẩn hóa | Mã vùng trồng và mã lô nối từ ruộng tới nhà máy; định nghĩa chỉ số thống nhất; báo cáo theo vụ và theo tháng | Thêm PT 03, 11, 16, 18, 26, 30, 32, 35: đầu vào, logistics, liên kết, kênh bán, OEE, giá thành SKU, truy xuất, biên SKU |
| 3. Dự báo và tối ưu | Dự báo năng suất bằng ảnh vệ tinh, mô phỏng rủi ro giá và khí hậu, tối ưu thu mua và sản xuất | Thêm PT 14, 15, 22, 23, 34, 40, 42: phòng vệ giá, đầu tư, khí hậu, phát thải, tuân thủ thị trường, nông nghiệp chính xác, sản phẩm mới |

1. **Ngày 1-30: đi theo một tấn nông sản.** Đi cùng cán bộ vùng trồng ra ruộng, đứng ở điểm cân thu mua, theo xe về nhà máy, xem lô hàng được đóng container. Vẽ lại cây chỉ số nhóm A và nhóm B cho chính đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai ghi.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 01, 07, 12, 13, 25, 30), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với vùng nguyên liệu, nhà máy và kế toán. Đặc biệt thống nhất độ ẩm quy đổi, diện tích dùng để tính năng suất và cách phân bổ chi phí chung.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ biên lợi nhuận một mặt hàng giảm trong vụ vừa rồi. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu vùng trồng, thu mua và nhà máy theo mã lô, trình bày kết quả và hành động đề xuất trước vụ tiếp theo.

## 8. Chỗ đã hiệu chỉnh so với ebook

Bảy chỗ dưới đây trong ebook gốc chưa khớp với chính số liệu hoặc định nghĩa của nó, nên file PT đã sửa. Người dùng đối chiếu với bản PDF sẽ thấy khác.

| PT | Ebook ghi | Đã sửa thành | Vì sao |
|---|---|---|---|
| 10 | HHI trên 2.500 là tập trung cao | Nêu cả mốc 1.800 của hướng dẫn năm 2023 | Mốc 2.500 thuộc bản năm 2010 đã được thay |
| 12 | Phân bón lớn nhất sau công lao động | Phân bón là khoản lớn nhất | Ví dụ ghi phân bón 7,8 triệu, công 6,5 triệu đồng/ha |
| 16 | Công thức bẻ kèo lấy toàn bộ phần không giao | Trừ phần mất mùa có xác nhận | Khớp với định nghĩa ngay dưới công thức |
| 24 | Nguồn nước 1,3 triệu m³ và ao đủ 18 ngày | Ghi rõ 1,3 triệu m³ đã gồm ao | 18 ngày dùng khoảng 1,1 triệu m³; nếu tính riêng thì không còn thiếu |
| 28 | Sấy tiêu thụ nhiều năng lượng nhất | Cấp đông có suất tiêu hao cao nhất | Ví dụ: cấp đông 365, sấy 142 kWh/tấn |
| 35 | Tỷ lệ 21% của Masan Consumer làm mốc cho biên gộp | Ghi rõ đó là biên lợi nhuận ròng | 21% tính từ lợi nhuận sau thuế |
| 37 | Độ ổn định bằng hệ số biến thiên | Thêm "càng thấp càng ổn định" | Tên chỉ số và chiều đọc ngược nhau |

## 9. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|----|------------|------------|
| ABC | Activity-Based Costing | Tính chi phí theo hoạt động |
| AWD | Alternate Wetting and Drying | Tưới ướt khô xen kẽ |
| BVTV | Bảo vệ thực vật | Thuốc, biện pháp phòng trừ sâu bệnh |
| DMS | Distribution Management System | Hệ thống quản lý phân phối |
| ERP | Enterprise Resource Planning | Hoạch định nguồn lực doanh nghiệp |
| EUDR | EU Deforestation Regulation | Quy định chống phá rừng của EU |
| FMS | Farm Management System | Hệ thống quản lý nông trại, vùng trồng |
| GIS | Geographic Information System | Hệ thống thông tin địa lý |
| HACCP | Hazard Analysis and Critical Control Points | Phân tích mối nguy và điểm kiểm soát tới hạn |
| HHI | Herfindahl-Hirschman Index | Chỉ số đo mức tập trung |
| IoT | Internet of Things | Internet vạn vật, mạng cảm biến |
| IPCC | Intergovernmental Panel on Climate Change | Ủy ban Liên chính phủ về Biến đổi khí hậu |
| IRR | Internal Rate of Return | Tỷ suất hoàn vốn nội bộ |
| LIMS | Laboratory Information Management System | Hệ thống quản lý phòng kiểm nghiệm |
| MES | Manufacturing Execution System | Hệ thống điều hành sản xuất |
| MRV | Measurement, Reporting and Verification | Đo đạc, báo cáo và thẩm định phát thải |
| MXV | Mercantile Exchange of Vietnam | Sở Giao dịch Hàng hóa Việt Nam |
| NDVI | Normalized Difference Vegetation Index | Chỉ số khác biệt thực vật chuẩn hóa |
| NPV | Net Present Value | Giá trị hiện tại ròng |
| OEE | Overall Equipment Effectiveness | Hiệu suất thiết bị tổng thể |
| R&D | Research and Development | Nghiên cứu và phát triển |
| ROCE | Return on Capital Employed | Tỷ suất lợi nhuận trên vốn sử dụng |
| SKU | Stock Keeping Unit | Mã sản phẩm, đơn vị lưu kho |
| TMS | Transport Management System | Hệ thống quản lý vận tải |
| VaR | Value at Risk | Giá trị chịu rủi ro |
| VietGAP | Vietnamese Good Agricultural Practices | Thực hành sản xuất nông nghiệp tốt của Việt Nam |
| WMS | Warehouse Management System | Hệ thống quản lý kho |
