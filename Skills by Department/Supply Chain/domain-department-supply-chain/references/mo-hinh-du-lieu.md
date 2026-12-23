# Mô hình dữ liệu chuỗi cung ứng

Dùng khi thiết kế bảng dữ liệu, viết SQL/DAX, kiểm tra dữ liệu người dùng gửi, hoặc trả lời "cần dữ liệu gì, lấy ở đâu". Tên bảng và cột dưới đây là gợi ý, không phải tên trong hệ thống của người dùng: luôn ánh xạ sang tên thật trước khi viết truy vấn.

**Mục lục**: Hệ thống nguồn · Bảng sự kiện · Bảng chiều · Các lỗi nối dữ liệu hay gặp · Kiểm tra dữ liệu trước khi tính · Khi thiếu dữ liệu

## Hệ thống nguồn

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| ERP | Enterprise Resource Planning, hoạch định nguồn lực doanh nghiệp | Mã hàng, đơn mua, đơn bán, giá vốn, công nợ |
| APS | Advanced Planning and Scheduling, hoạch định và lập lịch | Dự báo, kế hoạch cung ứng, kế hoạch sản xuất |
| OMS, CRM | Order Management System, Customer Relationship Management: quản lý đơn hàng và khách hàng | Đơn hàng, ngày yêu cầu, ngày cam kết, khiếu nại |
| WMS | Warehouse Management System, quản lý kho | Tồn kho theo vị trí, giao dịch nhập xuất, soạn hàng |
| TMS | Transportation Management System, quản lý vận tải | Chuyến xe, cước, tải trọng, thời gian giao |
| MES, CMMS | Manufacturing Execution System, Computerized Maintenance Management System: điều hành sản xuất và quản lý bảo trì | Sản lượng ca, dừng máy, lệnh bảo trì |
| QMS | Quality Management System, quản lý chất lượng | Kết quả kiểm tra, lỗi, hành động khắc phục |
| SRM | Supplier Relationship Management, quản lý nhà cung cấp | Hồ sơ thầu, hợp đồng, điểm đánh giá nhà cung cấp |
| HRM, EHS | Human Resource Management, Environment Health and Safety: nhân sự và an toàn | Biên chế, đào tạo, giờ công, tai nạn |
| GRC, ESG | Governance Risk and Compliance, Environmental Social and Governance: rủi ro, tuân thủ và bền vững | Sổ rủi ro, nghĩa vụ, kiểm kê phát thải |
| BMS, ITSM | Building Management System, IT Service Management: quản lý tòa nhà và dịch vụ công nghệ | Điện năng, sự cố hệ thống, thời gian ngừng |

Ở doanh nghiệp nhỏ, một số "hệ thống" vẫn là bảng tính. Phần mềm thường gặp tại Việt Nam: SAP S/4HANA, Oracle, Dynamics 365, Odoo, Bravo (ERP); MISA, Fast (kế toán); DMS.One, Salesforce (bán hàng); phần mềm kho nội bộ hoặc Excel (kho).

## Bảng sự kiện

| Bảng | Một dòng là | Cột cần có | Dùng cho |
|---|---|---|---|
| fact_order_line | Một dòng hàng của một đơn bán | mã đơn, mã hàng, khách, kho, ngày nhận đơn, ngày khách yêu cầu, **ngày cam kết ban đầu**, ngày cam kết hiện tại, số lượng đặt | PT 09, 11, 27 |
| fact_delivery | Một lần giao của một dòng hàng | mã đơn, dòng, chuyến, ngày giao thực, số lượng giao, cờ hư hỏng, cờ chứng từ, lần giao thứ mấy | PT 11, 24, 35 |
| fact_return | Một dòng hàng trả | mã đơn gốc, ngày bán gốc, ngày yêu cầu trả, ngày nhập lại, lý do, hướng xử lý, giá trị thu hồi | PT 12 |
| fact_forecast | Mã hàng × địa điểm × kỳ × **phiên bản** | ngày tạo dự báo, kỳ được dự báo, bước (naive, thống kê, chuyên viên, kinh doanh, đồng thuận), số lượng | PT 02, 03, 36 |
| fact_inventory_snapshot | Mã hàng × địa điểm × ngày | tồn dùng được, tồn bị khóa, đang về, giá vốn, số lô, hạn dùng | PT 23, 28, 31, 34 |
| fact_purchase_line | Một dòng đơn mua | nhà cung cấp, mã hàng, ngày đặt, **ngày hẹn ban đầu**, ngày nhận, số đặt, số nhận, số lỗi, giá hợp đồng, giá hóa đơn, cờ khẩn | PT 18, 19, 20 |
| fact_shipment | Một chuyến hoặc một chặng | nhà vận chuyển, tuyến, tấn, m³, km có tải, km rỗng, sức chở, cước, phụ phí, loại (vào, điều chuyển, ra, gấp) | PT 24, 32 |
| fact_production | Một lệnh × ca × chuyền | kế hoạch, thực tế, đạt lần đầu, thời gian chạy, dừng máy và lý do, chuyển đổi, tốc độ chuẩn | PT 13, 15, 26, 28 |
| fact_warehouse_task | Một nhiệm vụ kho | loại (nhận, cất, soạn, đóng), giờ bắt đầu, kết thúc, giờ công, số dòng, số lỗi | PT 14, 22 |
| fact_incident | Một ca tai nạn hoặc suýt xảy ra | ngày, địa điểm, phân loại, số ngày nghỉ, thâm niên, loại hợp đồng. Giờ công để ở bảng riêng theo tháng × địa điểm | PT 25 |
| fact_cost | Khoản mục × trung tâm chi phí × tháng | số tiền, khối (hoạch định, mua, kho, vận tải, xử lý đơn) | PT 01, 08, 27, 31 |

## Bảng chiều

dim_product (nhóm hàng, đơn vị tính và hệ số quy đổi, ABC, XYZ, hạn dùng, giá vốn), dim_location (nhà máy, kho, cửa hàng, vùng), dim_customer (kênh, phân khúc, điều khoản dịch vụ), dim_supplier (phân đoạn, tầng, nước, vùng), dim_carrier, dim_date (có lịch âm, tuần trước và sau Tết, ngày làm việc). Hai bảng cần **ngày hiệu lực**: thời gian đặt hàng theo mã hàng × nhà cung cấp, và thuế suất theo mã HS × nước × hiệp định. Ghi cứng các số này trong công thức làm báo cáo sai ngay khi chính sách đổi.

## Các lỗi nối dữ liệu hay gặp

- **Nhân dòng khi nối đơn với giao hàng.** Một dòng đơn giao nhiều lần làm số lượng đặt bị cộng lặp. Gom giao hàng về mức dòng đơn trước, rồi mới nối.
- **Cộng tồn kho qua ngày.** Tồn kho là số chụp tại thời điểm: cộng qua mã hàng và kho được, qua thời gian thì lấy bình quân hoặc số cuối kỳ.
- **Bình quân của tỷ lệ.** OTIF, WMAPE, tải trọng phải tính lại từ tử số và mẫu số ở mức cần xem, không lấy trung bình các tỷ lệ của kho hay tuyến.
- **Trễ hạn bị che.** Khi hệ thống ghi đè ngày cam kết, đúng hạn sẽ đẹp giả. Cần nhật ký thay đổi hoặc bản lưu ngày cam kết ban đầu.
- **Đơn chưa giao bị bỏ khỏi mẫu.** Đơn quá hạn mà chưa giao không nằm trong "đơn đã giao"; báo cáo riêng số này bên cạnh tỷ lệ đơn hàng hoàn hảo.
- **Hàng trả sai kỳ.** Nối theo ngày bán gốc, không theo ngày nhận hàng trả.
- **Lệch đơn vị.** Thùng, chai, kg trộn lẫn giữa ERP và WMS; thời gian đặt hàng theo ngày lịch hay ngày làm việc; nhu cầu theo tuần nhưng thời gian đặt hàng theo ngày.
- **Lượng bán thay cho nhu cầu.** Kỳ hết hàng có lượng bán thấp hơn nhu cầu thật; gắn cờ trước khi đo dự báo.

## Kiểm tra dữ liệu trước khi tính

1. Khóa có duy nhất ở đúng mức chi tiết không; tổng trước và sau khi nối có bằng nhau không.
2. Mốc thời gian có đúng thứ tự không (nhận đơn ≤ soạn ≤ xuất ≤ giao); tỷ lệ mốc bị trống là bao nhiêu.
3. Tổng cước, giá vốn, tồn kho có khớp sổ kế toán trong dung sai đã thống nhất không.
4. Tồn kho âm, thời gian đặt hàng bằng 0 hoặc giống hệt nhau ở mọi mã hàng (dấu hiệu giá trị mặc định).
5. Số ngoại lệ: đơn nội bộ, hàng mẫu, chuyển kho, đơn đã hủy có lẫn vào không.

Nêu kết quả kiểm tra cùng với con số, vì người đọc cần biết con số đáng tin tới đâu.

## Khi thiếu dữ liệu

| Thiếu | Làm tạm | Phải ghi rõ |
|---|---|---|
| Ngày cam kết ban đầu | Dùng ngày khách yêu cầu, bắt đầu lưu ngày cam kết từ bây giờ | Kết quả khắt khe hơn định nghĩa chuẩn |
| Các phiên bản dự báo | Đo với dự báo naive, bắt đầu lưu phiên bản | Chưa đo được giá trị từng bước |
| Độ lệch chuẩn thời gian đặt hàng | Tính từ ngày đặt và ngày nhận của đơn mua | Số lần nhận dùng để tính |
| Cờ hư hỏng, chứng từ | Lấy từ khiếu nại và hóa đơn điều chỉnh | Nhiều khả năng thấp hơn thực tế |
| km chạy rỗng | Lấy từ thiết bị giám sát hành trình, hoặc đo mẫu vài tuyến | Phạm vi mẫu |
| Chi phí theo khách hàng | Phân bổ theo số đơn, số dòng, tấn-km thay vì theo doanh thu | Quy tắc phân bổ |
