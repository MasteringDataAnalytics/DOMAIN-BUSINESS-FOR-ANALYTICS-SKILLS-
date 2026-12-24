# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Hệ thống chứa dữ liệu · 4 Ba loại so sánh · 5 Chọn biểu đồ · 6 Cấp độ dữ liệu và lộ trình áp dụng · 7 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" ở doanh nghiệp bán hàng online nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| GMV | Giá trị đơn đặt theo giá niêm yết hay giá sau giảm; có tính đơn hủy, hoàn | Giá trị đơn đặt sau giảm giá của người bán, trước hủy và hoàn | Tùy nguồn, có nơi gồm cả đơn hủy |
| NMV, doanh thu ròng | Sau hủy và hoàn; sau voucher người bán chịu; sau phí sàn | NMV = GMV trừ hủy, hoàn; doanh thu ròng = NMV trừ voucher người bán chịu và phí sàn | Báo GMV như doanh thu làm lãi trông cao hơn nhiều |
| Đơn hàng | Đơn đặt, đơn đã thanh toán, đơn giao thành công | Đếm cả ba, ghi rõ khi tính chuyển đổi (đơn đặt) và khi tính lãi (đơn giao thành công không bị hoàn) | Tỷ lệ chuyển đổi và lãi mỗi đơn lệch theo tỷ lệ hủy, hoàn |
| Take rate | Theo biểu phí niêm yết hay theo đối soát thực tế; gồm hay không quảng cáo nội sàn, affiliate | Tổng phí sàn trong báo cáo đối soát / GMV cùng kỳ; quảng cáo và affiliate tách riêng | Biểu phí niêm yết thấp hơn chi phí thực |
| ROAS, ACOS | Trên GMV đặt hàng hay doanh thu sau hủy, hoàn; theo mô hình ghi nhận nào | Trên doanh thu sau hủy, hoàn, theo mô hình ghi nhận của sàn, ghi rõ cửa sổ ngày | ROAS trên GMV đặt hàng cao hơn thực tế |
| CAC | Chỉ chi quảng cáo hay gồm KOC, affiliate, voucher khách mới | Toàn bộ chi thu hút khách mới / số khách mua lần đầu | Thiếu voucher và affiliate làm CAC thấp hơn thực tế |
| LTV | Theo GMV hay lãi gộp; bao nhiêu tháng | Lãi gộp sau phí sàn, cộng dồn theo cohort 12 tháng | LTV theo GMV luôn trông cao hơn CAC |
| Chi phí giao hàng mỗi đơn | Chỉ cước chiều đi hay gồm giao thất bại, chiều về, phí COD | Gồm cước đi, cước hoàn, hàng hỏng, phí COD, chia cho đơn giao thành công | Bỏ giao thất bại thì chi phí thấp hơn thực tế |
| Đợt sale | Chỉ ngày đôi hay gồm các ngày trước, sau | Cửa sổ từ 7 ngày trước tới 7 ngày sau, so với cùng cửa sổ không sale | Đo trong ngày thì bỏ sót phần mua dồn |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Đơn trùng**: đơn có ở cả OMS và file xuất từ sàn, đơn tách hoặc gộp kiện; khóa theo mã đơn của sàn.
2. **Trạng thái**: đơn đổi trạng thái sau ngày xuất dữ liệu (hủy muộn, hoàn sau 15 ngày); xuất lại sau khi đóng kỳ đối soát.
3. **Phí và kỳ**: phí sàn và tiền về ghi theo kỳ đối soát, khác kỳ đặt đơn; nối về đơn trước khi tính lãi.
4. **Mã hàng**: cùng sản phẩm có mã khác nhau giữa sàn, website và kho; nối về mã nội bộ.
5. **Phễu**: số ở bước sau không được lớn hơn bước trước trong cùng phiên; lệch là khác nguồn đo (sàn và GA4).
6. **Dữ liệu cá nhân**: ẩn danh tên, số điện thoại, địa chỉ trước khi phân tích, ghi lại mục đích sử dụng.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một dòng hàng trong đơn, một dòng cho một kiện giao, một dòng cho một khoản phí trong đối soát.

## 3. Hệ thống chứa dữ liệu

Mỗi chỉ số trong ebook lấy dữ liệu từ một hoặc vài hệ thống dưới đây; ở doanh nghiệp nhỏ, nhiều "hệ thống" vẫn là file xuất từ sàn và bảng tính.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| Trung tâm người bán | Seller Center của từng sàn | Lượt xem, giỏ hàng, đơn, phí, điểm gian hàng |
| Phân tích web | GA4 (Google Analytics 4), công cụ đo lường website | Phiên truy cập, nguồn khách, sự kiện phễu |
| OMS | Order Management System, quản lý đơn đa kênh | Đơn, trạng thái, mã hàng, khách hàng |
| Quảng cáo | Trình quản lý quảng cáo trên sàn và mạng xã hội | Chi phí, lượt hiển thị, lượt nhấp, đơn quy cho quảng cáo |
| Tiếp thị liên kết, livestream | Nền tảng affiliate, dữ liệu phiên livestream | Hoa hồng, đơn theo nhà sáng tạo, người xem |
| WMS | Warehouse Management System, quản lý kho | Tồn kho, lấy hàng, đóng gói, bàn giao |
| Vận chuyển | Cổng của đơn vị vận chuyển | Trạng thái giao, lần giao, cước, tiền thu hộ |
| CRM | Customer Relationship Management, chăm sóc khách hàng | Hội thoại, khiếu nại, đánh giá, thông tin khách |
| Đối soát | Báo cáo đối soát của sàn, cổng thanh toán | Tiền về, phí đã trừ, ngày thanh toán |
| ERP, kế toán | Enterprise Resource Planning, hoạch định nguồn lực | Giá vốn, hóa đơn, công nợ, thuế |

*Bảng 3.1. Các hệ thống chứa dữ liệu trong doanh nghiệp bán hàng online.*

Ví dụ phần mềm thường gặp theo nhóm hệ thống (chỉ là ví dụ, không phải khuyến nghị; ở doanh nghiệp nhỏ nhiều "hệ thống" vẫn là bảng tính):

| Hệ thống | Ví dụ phần mềm |
|---|---|
| Trung tâm người bán của sàn | Shopee Seller Center, TikTok Shop Seller Center, Lazada Seller Center |
| Phân tích web (GA4) | Google Analytics 4, Meta Pixel, công cụ đo lường của website |
| Quản lý đơn đa kênh (OMS) | Sapo, Haravan, KiotViet, Nhanh.vn, OMS nội bộ |
| Quảng cáo | Quảng cáo Shopee, TikTok Ads Manager, Meta Ads, Google Ads |
| Tiếp thị liên kết, KOC, livestream | TikTok Shop Affiliate, nền tảng tiếp thị liên kết, bảng theo dõi KOC |
| Kho (WMS) | WMS nội bộ, phần mềm kho của OMS, kho hoàn tất đơn của sàn |
| Vận chuyển, giao hàng | cổng đơn vị vận chuyển (GHN, GHTK, J&T, Viettel Post, SPX) |
| Chăm sóc khách hàng (CRM) | CRM, hộp chat sàn, Zalo OA, phần mềm chăm sóc khách hàng |
| Đối soát, thanh toán | báo cáo đối soát của sàn, cổng thanh toán, sao kê ngân hàng |
| Kế toán (ERP) | MISA, Fast, Odoo, hóa đơn điện tử |
| Dữ liệu thị trường | Metric, YouNet ECI, theo dõi giá đối thủ |
| Chính sách, hồ sơ | chính sách sàn, hợp đồng, bảng tính nội bộ |

## 4. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | GMV ngày 11.11 năm nay so với 11.11 năm trước | So ngày siêu sale với ngày thường |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Doanh thu ròng so với kế hoạch tháng | Kế hoạch đặt theo GMV, thực tế báo theo tiền về |
| Với nhóm tương đồng | Ở mức nào so với thị trường, đối thủ? | Tăng trưởng của gian hàng so với ngành hàng trên sàn | So số của mình (đã trừ hoàn) với số thị trường (chưa trừ hoàn) |

*Bảng 3.2. Ba loại so sánh và bẫy thường gặp.*

## 5. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong ebook | Ví dụ |
|---|---|---|
| Mất bao nhiêu ở từng bước? | Phễu | PT 01 |
| Phần nào tạo ra mức tăng, mức giảm? | Thác nước | PT 05, 06, 31, 37 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 03, 08, 22, 29 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 02, 09, 15, 20, 27 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 04, 13, 23, 30 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 10, 16, 21, 28, 35, 36, 40 |
| Nhóm nào vượt ngưỡng? | Thanh ngang có đường ngưỡng | PT 11, 14, 25 |
| So các nhóm trên hai chỉ số, trước và sau? | Cột nhóm, quả tạ | PT 12, 18, 32, 34 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 07, 17, 24, 26, 39 |
| Tác động tăng hay giảm theo từng nhóm? | Thanh hai chiều | PT 19, 33, 38 |

*Bảng 3.3. Chọn loại biểu đồ theo câu hỏi.*

## 6. Cấp độ dữ liệu và lộ trình áp dụng

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân cấp độ là nhận định của tác giả, không phải chuẩn ngành.

Không ai cần làm cả 40 phân tích cùng lúc. Cách hiệu quả nhất là hiểu một đơn hàng đi qua những bước nào và để lại dữ liệu ở đâu, bắt đầu từ một nhóm nhỏ chỉ số có tác động lớn, thống nhất định nghĩa với người dùng, rồi mở rộng dần theo lịch chiến dịch của năm.

### Đơn vị của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết đơn vị mình đang ở cấp độ nào về dữ liệu, vì mỗi cấp cần một nhóm phân tích khác nhau. Người bán trên sàn thường có rất nhiều báo cáo xuất từ từng sàn, nhưng chúng không nối được với nhau theo mã đơn và mã hàng, và không nối được với giá vốn, vận chuyển, tiền về.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | File xuất từ từng sàn, bảng tính; mỗi bộ phận một định nghĩa GMV, doanh thu, lãi | PT 01, 05, 17, 25, 37: phễu, cầu nối GMV, take rate, chi phí giao hàng, lãi mỗi đơn |
| 2. Chuẩn hóa | Mã đơn, mã hàng nối từ sàn tới kho, vận chuyển, đối soát; định nghĩa thống nhất; báo cáo tuần và tháng | Thêm PT 03, 06, 09, 13, 15, 26, 30, 39: bỏ giỏ, phân rã GMV, cohort, ROAS, nhà sáng tạo, giao thất bại, hoàn trả, dòng tiền |
| 3. Dự báo và tối ưu | Dự báo nhu cầu, đo hiệu quả tăng thêm bằng thử nghiệm, tối ưu ngân sách, chọn hãng tự động | Thêm PT 11, 19, 27, 33, 34, 35, 36, 40: LTV, mô phỏng phí, chọn hãng, co giãn giá, voucher, ngày đôi, dự báo, thuế đa kênh |

*Bảng 4.1. Ba cấp độ trưởng thành phân tích dữ liệu thương mại điện tử. Nguồn: nhận định của tác giả.*

### Kế hoạch 90 ngày để hiểu thương mại điện tử

1. **Ngày 1-30: đi theo một đơn hàng.** Đặt thử một đơn trên mỗi sàn, theo dõi đơn đó trong trung tâm người bán, xuống kho xem lấy hàng và đóng gói, theo dõi trên cổng của hãng vận chuyển, rồi tìm đúng dòng tiền của đơn trong báo cáo đối soát. Vẽ lại cây chỉ số nhóm A, B và J cho chính đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 01, 05, 17, 25, 26, 30, 37, 39), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với bộ phận sàn, marketing, kho vận và tài chính. Đặc biệt thống nhất GMV trước hay sau voucher, cách phân bổ quảng cáo và chi phí hoàn.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ GMV tháng vừa rồi tăng nhưng tiền về không tăng. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu sàn, quảng cáo, vận chuyển và đối soát theo mã đơn, trình bày kết quả và hành động đề xuất trước chiến dịch tiếp theo.

**Hai vai trò, một ngôn ngữ**

Data Analyst tính đúng con số, Business User ra quyết định từ con số. Ở doanh nghiệp bán hàng online, Business User là trưởng kênh sàn, trưởng marketing, người phụ trách livestream, quản lý kho vận, trưởng chăm sóc khách hàng, giám đốc tài chính. Hai bên chỉ làm việc hiệu quả khi cùng hiểu một đơn hàng đi qua những bước nào và mỗi bước để lại dữ liệu gì.

### Vai trò của AI trong phân tích thương mại điện tử

Đến năm 2027, AI có thể hỗ trợ người bán ở ba tầng: tự động phát hiện bất thường (tỷ lệ chuyển đổi một bước tụt mạnh, phí sàn trên một đơn lạ, tỷ lệ hoàn một mã tăng đột ngột), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao lãi mỗi đơn trên TikTok Shop tuần này thấp hơn tuần trước?") và hỗ trợ quyết định (đề xuất phân bổ ngân sách quảng cáo, chọn hãng cho từng đơn, lượng nhập hàng cho mùa sale).

AI chỉ trả lời đúng khi doanh nghiệp đã có định nghĩa chỉ số thống nhất. Nếu đội sàn báo GMV trước voucher còn tài chính báo doanh thu sau phí, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: với doanh nghiệp thương mại điện tử, thứ tự đúng là tư duy, mã đơn và mã hàng chung từ sàn tới tiền về, định nghĩa chỉ số trước, AI sau. Dữ liệu đơn hàng chứa thông tin khách hàng và dữ liệu thuế, nên một AI Agent hỏi đáp dữ liệu bán hàng cần được kiểm soát ai được xem dữ liệu nào và truy vết được mọi câu trả lời.

- Đi theo một đơn hàng từ sàn tới tiền về trước, rồi bắt đầu từ 8-10 chỉ số cốt lõi.
- Data Analyst và Business User cần thống nhất GMV, doanh thu ròng, cách phân bổ quảng cáo và chi phí hoàn trước khi làm báo cáo.
- AI hiệu quả nhất khi đứng trên nền dữ liệu đã chuẩn hóa, nối được từ lượt xem tới tiền về.

## 7. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|----|------------|------------|
| ABC | Activity-Based Costing | Tính chi phí theo hoạt động |
| ACOS | Advertising Cost of Sales | Chi phí quảng cáo trên doanh thu |
| AOV | Average Order Value | Giá trị đơn bình quân |
| CAC | Customer Acquisition Cost | Chi phí có được một khách hàng |
| COD | Cash on Delivery | Thanh toán khi nhận hàng |
| CR | Conversion Rate | Tỷ lệ chuyển đổi |
| CRM | Customer Relationship Management | Quản lý quan hệ khách hàng |
| CTR | Click-Through Rate | Tỷ lệ nhấp |
| ERP | Enterprise Resource Planning | Hoạch định nguồn lực doanh nghiệp |
| GA4 | Google Analytics 4 | Công cụ phân tích website của Google |
| GMV | Gross Merchandise Value | Tổng giá trị hàng hóa giao dịch |
| KOC | Key Opinion Consumer | Người tiêu dùng có ảnh hưởng |
| KOL | Key Opinion Leader | Người có ảnh hưởng, người nổi tiếng |
| LTV | Lifetime Value | Giá trị vòng đời khách hàng |
| MAPE | Mean Absolute Percentage Error | Sai số tuyệt đối bình quân theo phần trăm |
| MMM | Marketing Mix Modeling | Mô hình đo đóng góp của các kênh marketing |
| NMV | Net Merchandise Value | Giá trị hàng hóa ròng sau hủy, hoàn |
| OMS | Order Management System | Hệ thống quản lý đơn hàng |
| RFM | Recency, Frequency, Monetary | Gần đây, tần suất, giá trị mua |
| ROAS | Return on Ad Spend | Doanh thu trên chi phí quảng cáo |
| SKU | Stock Keeping Unit | Mã hàng, đơn vị lưu kho |
| VECOM | Vietnam E-commerce Association | Hiệp hội Thương mại điện tử Việt Nam |
| WMS | Warehouse Management System | Hệ thống quản lý kho |

*Bảng B.1. Thuật ngữ dùng trong ebook.*
