# Khung phân tích, hệ thống dữ liệu, biểu đồ và thuật ngữ

43 phân tích không đứng riêng lẻ. Mỗi phân tích bắt đầu từ một câu hỏi kinh doanh, lấy dữ liệu từ một hệ thống cụ thể ở marketing, bán hàng, nhà máy hay tài chính, đi qua một chỉ số đã thống nhất định nghĩa, và chỉ có ý nghĩa khi được đặt cạnh một mốc so sánh phù hợp.

Mỗi Phần 2 đến 6 mở đầu bằng một **cây chỉ số riêng cho nhóm đó**. Các nhóm còn liên kết chéo: một đợt tăng giá nguyên liệu (nhóm C) kéo giá vốn lên, buộc doanh nghiệp điều chỉnh quy cách và giá (nhóm B), cân nhắc đổi công thức (nhóm A, D) và tính lại ROI khuyến mại (nhóm E).

## 3.1 Dữ liệu doanh nghiệp hàng tiêu dùng nằm ở những hệ thống nào?

Mỗi chỉ số trong tài liệu lấy dữ liệu từ một hoặc vài hệ thống dưới đây; ở doanh nghiệp nhỏ, một số "hệ thống" vẫn là bảng tính hoặc file gửi qua email.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| DMS | Distribution Management System, quản lý phân phối | Đơn hàng bán vào, tuyến bán hàng, điểm bán, tồn kho nhà phân phối |
| Dữ liệu bán ra | File hoặc cổng dữ liệu nhà cung cấp của chuỗi bán lẻ | Bán ra theo cửa hàng, SKU, tuần; tồn kho tại cửa hàng |
| Sàn thương mại điện tử | Trang quản lý người bán của Shopee, TikTok Shop, Lazada | Đơn hàng, lượt xem, tỷ lệ chuyển đổi, phí sàn |
| CRM, CDP | Customer Relationship Management, Customer Data Platform | Thành viên, lịch sử mua, phản hồi |
| Nghiên cứu thị trường | Báo cáo của NielsenIQ, Worldpanel, khảo sát riêng | Thị phần, tỷ lệ hộ mua, tần suất, giá bán lẻ |
| TPM | Trade Promotion Management, quản lý khuyến mại thương mại | Chương trình, ngân sách, chi phí, đối soát |
| ERP | Enterprise Resource Planning, hoạch định nguồn lực | Giá vốn, mua hàng, công nợ, định mức nguyên liệu |
| MES, LIMS | Manufacturing Execution System, Laboratory Information Management System | Sản lượng ca, lỗi, kết quả kiểm nghiệm theo lô |
| WMS, TMS | Warehouse / Transport Management System, kho, vận tải | Tồn kho theo lô, hạn dùng, chuyến xe |
| PLM | Product Lifecycle Management, quản lý vòng đời sản phẩm | Công thức, bao bì, hồ sơ công bố, dự án mới |

*Bảng 3.1. Các hệ thống chứa dữ liệu trong doanh nghiệp hàng tiêu dùng nhanh.*

## 3.2 Quy trình phân tích: bản rút gọn và thực tế

Để 43 phân tích dễ theo dõi, tài liệu trình bày mỗi phân tích theo một trình tự rút gọn gồm năm việc:

1. **Đặt câu hỏi kinh doanh.** Ví dụ: "Vì sao doanh số trà Lúa Xanh ở chuỗi A quý III tăng 8% nhưng lợi nhuận giảm?" thay vì "Làm báo cáo doanh số theo chuỗi".
2. **Thống nhất chỉ số và định nghĩa.** Doanh số tính theo bán vào hay bán ra, trước hay sau chiết khấu; khuyến mại trừ vào doanh thu hay ghi vào chi phí; điểm bán "hoạt động" là điểm có đơn trong 30 hay 90 ngày. Đây là nguồn gốc của phần lớn các cuộc tranh luận "số của ai đúng".
3. **Chuẩn bị dữ liệu** từ DMS, dữ liệu bán ra của chuỗi, sàn thương mại điện tử, TPM và ERP, rồi nối chúng bằng mã SKU, mã điểm bán, mã chương trình.
4. **Tách nhân tố** theo cây chỉ số, so với cùng kỳ, kế hoạch và nhóm tham chiếu.
5. **Diễn giải thành hành động**, có người phụ trách và thời hạn, gắn với lịch kinh doanh (mùa Tết, mùa nắng, các đợt mua sắm trên sàn).

## 3.3 Ba loại so sánh giúp một con số có ý nghĩa

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Doanh số Tết năm nay so với Tết năm trước | So tháng 1 với tháng 1 khi Tết rơi vào hai tháng khác nhau |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Doanh số với chuỗi so với kế hoạch kinh doanh chung | Kế hoạch đặt theo bán vào, thực tế đo theo bán ra |
| Với nhóm tương đồng | Ở mức nào so với thị trường, đối thủ? | Thị phần so với ngành hàng theo NielsenIQ | So số NielsenIQ (điểm bán) với số Worldpanel (hộ gia đình) |

*Bảng 3.2. Ba loại so sánh và bẫy thường gặp.*

## 3.4 Chọn đúng biểu đồ cho đúng câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong tài liệu | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 04, 18, 27, 33, 39 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 17, 23 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 03, 09, 10, 22, 26, 30 |
| Phần nào tạo ra mức tăng, mức giảm, mất đi qua từng bước? | Thác nước, thanh hai chiều, phễu | PT 06, 08, 13, 16, 19, 28, 29, 34, 35, 42 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 01, 14, 36, 41 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 07, 11, 24, 32, 40 |
| Trước và sau, kế hoạch và thực tế? | Quả tạ, khung nhỏ trước và sau | PT 15, 20 |
| So các nhóm trên hai chỉ số? | Cột nhóm | PT 05, 12, 21, 38 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 02, 25, 31, 37, 43 |

*Bảng 3.3. Chọn loại biểu đồ theo câu hỏi.*

## Bảng tra nhanh 43 chỉ số

| PT | Chỉ số chính | Công thức rút gọn |
|--|----------------|----------------------------|
| 01 | Đóng góp doanh thu thương hiệu | Doanh thu thương hiệu / Tổng doanh thu danh mục |
| 02 | Tỷ trọng doanh thu phân khúc | Doanh thu phân khúc / Tổng doanh thu |
| 03 | Tỷ lệ giữ chân | (Khách cuối − Khách mới) / Khách đầu |
| 04 | Lợi nhuận gộp trên mỗi đồng chi | Lợi nhuận gộp tăng thêm / Chi phí hoạt động |
| 05 | Chỉ số phát triển thương hiệu | % doanh số vùng / % dân số vùng |
| 06 | Biên gộp sau đổi công thức | Giá thuần − Chi phí − Thuế phát sinh |
| 07 | NPS | % người giới thiệu − % người không giới thiệu |
| 08 | Tỷ lệ chuyển đổi từng bước | Người ở bước sau / Người ở bước trước |
| 09 | Điểm cảm xúc | (Tích cực − Tiêu cực) / Tổng đề cập |
| 10 | Mức tăng trong chiến dịch | Doanh số chiến dịch / Doanh số nền − 1 |
| 11 | Biên đóng góp theo kênh | Lợi nhuận đóng góp / Doanh thu thuần |
| 12 | Tỷ lệ CLV trên CAC | CLV 12 tháng / CAC |
| 13 | Lợi nhuận gộp tăng thêm | Lợi nhuận gộp khi khuyến mại − Khi không |
| 14 | Biên sau phí | Lợi nhuận sau mọi phí / Doanh thu |
| 15 | Mức hoàn thành kế hoạch chung | Thực tế / Kế hoạch |
| 16 | ROI khuyến mại | (Lợi nhuận gộp tăng thêm − Chi phí) / Chi phí |
| 17 | Tỷ lệ hết hàng | Ngày-SKU hết hàng / Tổng ngày-SKU |
| 18 | Tỷ lệ tuân thủ trưng bày | Cửa hàng đạt tiêu chí / Cửa hàng được kiểm tra |
| 19 | Chênh lệch kệ | Thị phần doanh số − Thị phần mặt kệ |
| 20 | Tỷ lệ mua sau dùng thử | Người mua sau dùng thử / Người dùng thử |
| 21 | Giá trên đơn vị | Giá bán lẻ / Khối lượng × 100 |
| 22 | Mức xói mòn thị phần | Thị phần mất đi / Thị phần kỳ trước |
| 23 | Đóng góp doanh thu lũy kế | Σ Doanh thu SKU xếp hạng / Tổng |
| 24 | Chi phí logistics mỗi thùng | (Vận chuyển + Kho + Bốc xếp) / Số thùng |
| 25 | Tổng chi phí sở hữu gia công | Giá gia công + Vận chuyển + Kiểm tra + Lỗi |
| 26 | Đóng góp vào thay đổi giá vốn | Thay đổi giá × Tỷ trọng trong giá vốn |
| 27 | Độ phủ điểm bán | Điểm bán có hàng / Điểm bán mục tiêu |
| 28 | Tỷ lệ tổn thất hàng ngắn ngày | Hỏng, hủy, trả về / Sản lượng xuất xưởng |
| 29 | Tỷ lệ lô truy xuất đầy đủ | Lô có dữ liệu mọi khâu / Tổng số lô |
| 30 | Số ngày tồn kho | 365 / Vòng quay tồn kho |
| 31 | Tỷ lệ giao đúng hạn, đủ hàng | Đơn đúng hạn, đủ hàng / Tổng số đơn |
| 32 | Biên nhà phân phối | (Giá bán − Giá mua) / Giá bán |
| 33 | Tỷ lệ lỗi | Sản phẩm lỗi / Tổng sản phẩm × 1.000.000 |
| 34 | Tỷ lệ thành công sản phẩm mới | Còn tăng trưởng năm 2 / Đã tung |
| 35 | Tỷ lệ ăn mòn | Doanh số cũ bị mất / Doanh số mới |
| 36 | Tăng trưởng 12 tháng trượt | 12 tháng gần nhất / 12 tháng trước − 1 |
| 37 | Tỷ lệ SKU tuân thủ nhãn | SKU đạt mọi yêu cầu / SKU được kiểm tra |
| 38 | Khoản đóng góp tái chế | R × V × Fs |
| 39 | Tỷ trọng sản phẩm sức khỏe | Doanh thu SKU đạt tiêu chí / Ngành hàng |
| 40 | Chi phí về đến nhà máy | Giá mua + Thuế, phí + Vận chuyển + Lưu kho |
| 41 | Mức phù hợp thương hiệu | Điểm phù hợp bình quân (1-10) |
| 42 | Tỷ lệ chi phí thương mại | Tổng chi phí thương mại / Doanh thu gộp |
| 43 | Biên ròng theo khách hàng | Lợi nhuận ròng / Doanh thu thuần |

## Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|----|------------|------------|
| ABC | Activity-Based Costing | Tính chi phí theo hoạt động |
| AOV | Average Order Value | Giá trị đơn hàng bình quân |
| BDI, CDI | Brand / Category Development Index | Chỉ số phát triển thương hiệu, ngành hàng |
| CAC | Customer Acquisition Cost | Chi phí thu hút một khách hàng |
| CDP | Customer Data Platform | Nền tảng dữ liệu khách hàng |
| CLV | Customer Lifetime Value | Giá trị vòng đời khách hàng |
| CRM | Customer Relationship Management | Quản lý quan hệ khách hàng |
| CRP | Consumer Reach Points | Điểm tiếp cận người tiêu dùng |
| DMS | Distribution Management System | Hệ thống quản lý phân phối |
| DTC | Direct-to-Consumer | Bán trực tiếp đến người tiêu dùng |
| EPR | Extended Producer Responsibility | Trách nhiệm mở rộng của nhà sản xuất |
| ERP | Enterprise Resource Planning | Hoạch định nguồn lực doanh nghiệp |
| FEFO | First Expired First Out | Hết hạn trước xuất trước |
| FMCG | Fast-Moving Consumer Goods | Hàng tiêu dùng nhanh |
| JBP | Joint Business Planning | Kế hoạch kinh doanh chung với nhà bán lẻ |
| KOC | Key Opinion Consumer | Người tiêu dùng có ảnh hưởng |
| LFL | Like-for-like | Doanh thu trên cùng cửa hàng |
| MMM | Marketing Mix Modeling | Mô hình marketing mix |
| NPD | New Product Development | Phát triển sản phẩm mới |
| NPS | Net Promoter Score | Chỉ số sẵn lòng giới thiệu |
| OTIF | On Time In Full | Giao đúng hạn, đủ hàng |
| PLM | Product Lifecycle Management | Quản lý vòng đời sản phẩm |
| POS | Point of Sale | Điểm bán, dữ liệu bán tại quầy |
| ROI | Return on Investment | Tỷ suất hoàn vốn |
| ROMI | Return on Marketing Investment | Tỷ suất hoàn vốn marketing |
| SKU | Stock Keeping Unit | Mã sản phẩm, đơn vị lưu kho |
| SLA | Service Level Agreement | Thỏa thuận mức dịch vụ |
| TPM | Trade Promotion Management | Quản lý khuyến mại thương mại |
| TPO | Trade Promotion Optimization | Tối ưu khuyến mại thương mại |
| TTĐB | Tiêu thụ đặc biệt | Thuế tiêu thụ đặc biệt |
| WMS, TMS | Warehouse / Transport Management System | Hệ thống quản lý kho, vận tải |

*Bảng B.1. Thuật ngữ dùng trong tài liệu.*

## Phương pháp và độ tin cậy

- **Khung phân tích**: 43 phân tích, cấu trúc mỗi phân tích và các bước thực hiện dựa trên Umbrex.[U] MDA biên soạn lại bằng tiếng Việt, viết công thức cho từng phân tích, thay toàn bộ ví dụ bằng ví dụ minh họa theo bối cảnh doanh nghiệp hàng tiêu dùng Việt Nam và bổ sung số liệu có nguồn. Các ví dụ bằng đô la Mỹ trong khung gốc là số giả định nên không được dùng; phân tích "Ethnic and Multicultural Consumer Segment" được điều chỉnh sang phân khúc theo vùng miền, văn hóa và thế hệ cho phù hợp với Việt Nam.
- **Số liệu thị trường**: lấy từ Cục Thống kê, Bộ Công Thương, văn bản pháp luật, báo cáo tài chính doanh nghiệp niêm yết, công ty nghiên cứu thị trường (NielsenIQ, Worldpanel, Metric, YouNet ECI) và tổ chức quốc tế (World Bank, ADB, IMF), tổng hợp qua báo chí khi cần; số liệu năm 2026 là lũy kế đến lần công bố gần nhất.
- **Số liệu khác nhau cho cùng chỉ số**: tăng trưởng hàng tiêu dùng nhanh theo NielsenIQ (đo tại điểm bán) khác Worldpanel (đo tại hộ gia đình) và khác Bain và NielsenIQ (kênh trực tiếp); quy mô thương mại điện tử theo Metric (đồng Việt Nam, dữ liệu đơn hàng) khác YouNet ECI (đô la Mỹ, mô hình ước lượng); sản lượng bia năm 2025 có hai con số 4,53 và trên 4,6 tỷ lít. Tài liệu ghi rõ nguồn mỗi lần dùng và không đặt các số khác phạm vi trên cùng một trục.
- **Số tham chiếu quốc tế**: chi phí khuyến mại thương mại (Promotion Optimization Institute, McKinsey), tỷ lệ khuyến mại không hòa vốn (Nielsen, dữ liệu 2014), tỷ lệ hết hàng (nghiên cứu năm 2002), tỷ lệ thành công sản phẩm mới (NielsenIQ BASES 2023) là số định hướng, không phải số của Việt Nam.
- **Khoảng trống dữ liệu**: đến 12/2026, các chỉ số dưới đây chưa có số liệu công khai đáng tin cậy cho Việt Nam. Tài liệu trình bày chúng như khung đo lường bằng dữ liệu nội bộ, kèm chỉ số thay thế có nguồn khi có.

| Chỉ số | Tình trạng công bố | Chỉ số thay thế có nguồn |
|---|---|---|
| ROI marketing, NPS theo ngành hàng | Không công bố | Tỷ lệ hộ mua, tần suất của Worldpanel (PT 01, 04, 07) |
| Tỷ lệ hết hàng, tuân thủ trưng bày | Không công bố | Số tham chiếu quốc tế (PT 17, 18) |
| ROI khuyến mại, chi phí thương mại | Không công bố | Promotion Optimization Institute, Nielsen (PT 16, 42) |
| Biên nhà phân phối, đại lý | Không công bố | Số điểm bán, nhà phân phối của doanh nghiệp niêm yết (PT 31, 32) |
| Tỷ trọng nhãn riêng của chuỗi | Không công bố | Số cửa hàng, doanh thu của chuỗi niêm yết (PT 22) |
| Số cửa hàng tạp hóa toàn quốc | Chỉ có ước tính trên báo chí | Ước tính 500.000-600.000 (PT 27) |
| Tỷ trọng sản phẩm tốt cho sức khỏe | Không công bố | Khảo sát của NielsenIQ (PT 39) |

*Bảng C.1. Khoảng trống dữ liệu công khai và chỉ số thay thế. Nguồn: tổng hợp của tác giả.*

- **Dự báo và minh họa**: số liệu năm 2027 trở đi là dự báo, có ghi tổ chức dự báo. Các phép tính đơn giản được ghi rõ là tính toán của tác giả. Mọi bảng, biểu đồ "minh họa" dùng số giả định của "Công ty Hàng tiêu dùng Minh Họa" và các thương hiệu giả định của công ty này, không phản ánh doanh nghiệp thật.
- **Pháp lý**: tài liệu không phải tư vấn pháp lý; quy định về thuế tiêu thụ đặc biệt, nhãn hàng hóa, trách nhiệm mở rộng của nhà sản xuất, bảo vệ dữ liệu cá nhân và thuế hộ kinh doanh cần được xác minh tại văn bản gốc trước khi dùng cho quyết định.
