# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Hệ thống chứa dữ liệu · 4 Ba loại so sánh · 5 Chọn biểu đồ · 6 Cấp độ dữ liệu và lộ trình áp dụng · 7 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong chuỗi bán lẻ nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Tập cửa hàng so sánh (SSSG, LFL) | Mở đủ 12, 13 hay 24 tháng; có tính cửa hàng sửa chữa, đóng tạm, chuyển địa điểm | Mở đủ 12 tháng trở lên ở cả hai kỳ (nhiều chuỗi dùng 13 hoặc 24 tháng); loại cửa hàng đóng trong kỳ, đóng tạm để sửa hoặc đổi diện tích lớn; ghi rõ quy tắc đã dùng | Chuỗi mở mới nhanh có tăng trưởng tổng gấp nhiều lần SSSG |
| Doanh thu | Gộp hay thuần; trước hay sau VAT, chiết khấu, điểm thưởng, hàng hoàn trả | Thuần: sau hoàn trả, chiết khấu, không gồm VAT; điểm thưởng ghi giảm doanh thu khi dùng | Đảo thứ tự xếp hạng cửa hàng có tỷ lệ hoàn trả cao |
| Tăng trưởng | Danh nghĩa hay thực (khử giá) | Báo cả hai khi so nhiều năm | 11 tháng 2026: 13,9% danh nghĩa so với 8,4% thực |
| Lượt khách | Lượt vào cửa (cảm biến) hay số hóa đơn; có tính nhân viên, người giao hàng | Lượt vào cửa đã loại nhân viên; hóa đơn là giao dịch | Dùng hóa đơn làm lượt khách thì tỷ lệ chuyển đổi luôn là 100% |
| Kênh online | Đơn đặt online giao tận nơi, nhận tại cửa hàng, sàn thương mại điện tử | Ghi theo kênh đặt hàng; đơn nhận tại cửa hàng không cộng lại vào doanh số cửa hàng | Ghi trùng làm tổng doanh số các kênh lớn hơn doanh số thật |
| Tồn kho | Theo giá bán hay giá vốn; bình quân đầu cuối hay bình quân tháng | Theo giá vốn, bình quân các tháng | GMROI theo giá bán nhỏ hơn nhiều so với theo giá vốn |
| Hao hụt | Chỉ mất cắp, hay gồm hàng hỏng, hết hạn, sai sót giấy tờ | Tồn kỳ vọng trừ tồn kiểm kê, cùng giá vốn; tách hàng hủy có biên bản | Gộp hàng hủy vào hao hụt làm mất dấu vấn đề đặt hàng |
| Mùa vụ, kỳ so sánh | Tháng dương lịch hay theo số ngày trước Tết | So theo số ngày trước, sau Tết; cùng số ngày cuối tuần | Tháng có Tết so với tháng không Tết lệch hàng chục phần trăm |
| ROI khuyến mại, thành viên, sự kiện | Theo doanh thu hay lợi nhuận gộp tăng thêm | Lợi nhuận gộp tăng thêm, trừ mua dồn, mua ít đi sau và ăn mòn | ROI theo doanh thu gần như luôn dương |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Hóa đơn và lượt khách**: số hóa đơn nhiều hơn lượt khách nghĩa là bộ đếm hỏng hoặc đếm sai giờ; tách cửa hàng đó ra trước khi tính chuyển đổi.
2. **Mã hàng**: mã đổi mã, gộp mã, mã khuyến mại riêng cho cùng sản phẩm; nối về mã gốc trước khi so theo thời gian.
3. **Tồn kho**: tồn âm, tồn cuối kỳ trước khác tồn đầu kỳ này, giá vốn bình quân bị cập nhật hồi tố.
4. **Hoàn trả**: hàng trả ghi ở cửa hàng khác nơi bán, đơn giao thất bại ghi như hàng trả; ghi về đơn gốc khi có thể.
5. **Cửa hàng**: ngày mở, đóng, sửa chữa, đổi diện tích phải có trong bảng danh mục cửa hàng; thiếu thì không tính SSSG đúng được.
6. **Khách hàng**: một khách nhiều số điện thoại, nhiều thẻ thành viên; gộp trước khi tính tần suất và CLV, và chỉ dùng trong phạm vi đã có sự đồng ý.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một dòng hóa đơn, một dòng cho một mã hàng ở một cửa hàng mỗi ngày tồn kho.

## 3. Hệ thống chứa dữ liệu

Ví dụ phần mềm thường gặp theo nhóm hệ thống (chỉ là ví dụ, không phải khuyến nghị; ở doanh nghiệp nhỏ nhiều "hệ thống" vẫn là bảng tính):

| Hệ thống | Ví dụ phần mềm |
|---|---|
| Hệ thống bán hàng (POS) | KiotViet, Sapo, MISA eShop |
| Sàn, hệ thống quản lý đơn | Shopee, TikTok Shop, Haravan |
| Tồn kho, thu mua (ERP) | SAP, Odoo, Oracle NetSuite |
| Kế toán | MISA, Fast, Bravo |
| Khách hàng, thành viên (CRM) | Salesforce, HubSpot, Getfly |
| Marketing, mạng xã hội | Google Analytics, Meta, TikTok |
| Khảo sát | Google Forms, SurveyMonkey |
| Cảm biến, camera | camera AI, bộ đếm người |
| Đơn vị vận chuyển | GHN, GHTK, Viettel Post |
| Nhân sự, chấm công | MISA AMIS, Base, 1Office |
| Bản đồ, phát triển mạng lưới | Google Maps, ArcGIS |
| Dữ liệu thống kê, nghiên cứu | Cục Thống kê, Kantar, NielsenIQ |
| Tài liệu, bảng tính nội bộ | Excel, Google Sheets, SharePoint |
| Kho dữ liệu nội bộ | kho dữ liệu nội bộ, Power BI |

## 4. Ba loại so sánh

Một con số đứng một mình gần như không nói lên điều gì. "Tỷ lệ có hàng 93%" chỉ trở thành thông tin khi người đọc biết nó cao hay thấp so với một mốc nào đó.

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Cùng kỳ năm trước, căn chỉnh lịch âm với mùa Tết | So tháng có Tết với tháng không có Tết |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Tỷ lệ có hàng so với mục tiêu 95% | Mục tiêu đặt theo cảm tính, không theo dữ liệu |
| Với nhóm tương đồng | Ở mức nào so với cửa hàng hoặc doanh nghiệp tương tự? | Cửa hàng cùng định dạng, diện tích, khu vực; số liệu tham chiếu ngành | So cửa hàng trung tâm thương mại với cửa hàng khu dân cư |

*Bảng 3.1. Ba loại so sánh và bẫy thường gặp.*

## 5. Chọn biểu đồ theo câu hỏi

Mỗi phân tích trong ebook có mục **Định dạng kết quả đầu ra** kèm một hình mẫu. Loại biểu đồ được chọn theo câu hỏi mà người xem cần trả lời, không theo sở thích trình bày.

| Câu hỏi của người xem | Loại biểu đồ trong ebook | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng | PT 10, PT 28 |
| Có vượt ngưỡng hoặc đạt mục tiêu không? | Thanh có đường ngưỡng, biểu đồ bullet, biểu đồ điểm | PT 3, PT 11, PT 19, PT 33 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô cho giai đoạn đặc biệt | PT 5, PT 21, PT 30 |
| Phần nào tạo ra mức tăng, mức giảm? | Thanh hai chiều quanh đường 0, thác nước | PT 1, PT 18, PT 20 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô, bong bóng | PT 2, PT 4, PT 17, PT 23 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 12, PT 24, PT 27 |
| Trước và sau thay đổi khác nhau thế nào? | Biểu đồ dốc, quả tạ | PT 9, PT 13, PT 32 |
| Mất đi bao nhiêu qua từng bước? | Phễu | PT 14, PT 25 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 31, PT 35 |

*Bảng 3.2. Chọn loại biểu đồ theo câu hỏi.*

- Mọi chỉ số bán lẻ đều nằm trên một nhánh của cây chỉ số nhóm; đọc cây trước khi đào sâu một con số.
- Thống nhất định nghĩa chỉ số trước khi tính là bước quan trọng nhất.
- Một con số chỉ có ý nghĩa khi được đặt cạnh kỳ trước, kế hoạch hoặc nhóm tương đồng.
- Loại biểu đồ đi theo câu hỏi của người xem, không theo sở thích trình bày.

## 6. Cấp độ dữ liệu và lộ trình áp dụng

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân cấp độ là nhận định của tác giả, không phải chuẩn ngành.

Không ai cần nắm cả 35 phân tích cùng lúc. Cách hiệu quả nhất là hiểu mô hình kinh doanh trước, bắt đầu từ một nhóm nhỏ chỉ số có tác động lớn, thống nhất định nghĩa với người dùng, rồi mở rộng dần. Phần này là nhận định và khuyến nghị của tác giả.

### Doanh nghiệp của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết doanh nghiệp mình đang ở cấp độ nào, vì mỗi cấp cần một nhóm phân tích khác nhau.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Báo cáo doanh số, tồn kho làm bằng tay; mỗi phòng một bộ số | PT 1, 4, 10, 11, 26: doanh số cửa hàng hiện hữu, hiệu quả theo cửa hàng, tồn kho, có hàng, biên ngành hàng |
| 2. Chuẩn hóa | Có kho dữ liệu, định nghĩa chỉ số thống nhất, báo cáo tự động | Thêm PT 2, 5, 15, 16, 21, 33, 34: chuyển đổi, mùa vụ, mặt bằng, nhân sự, khuyến mại, GMROI, hao hụt |
| 3. Dự báo và tối ưu | Mô hình dự báo, thử nghiệm có đối chứng, AI hỗ trợ ra quyết định | Thêm PT 7, 13, 18, 20, 23, 29, 30: CLV, không gian kệ, mở rộng, giá, phân khúc, danh mục, giảm giá xả hàng |

*Bảng 4.1. Ba cấp độ trưởng thành phân tích bán lẻ. Nguồn: nhận định của tác giả.*

**Hình 4.1. Ba cấp độ trưởng thành của phân tích bán lẻ** (Minh họa, nhận định của tác giả). Mỗi cấp mở rộng thêm một nhóm phân tích; không cần làm cả 35 phân tích cùng lúc. *Nguồn: MDA.*

### Kế hoạch 90 ngày để hiểu domain bán lẻ

1. **Ngày 1-30: hiểu mô hình kinh doanh.** Đọc báo cáo thường niên của một chuỗi bán lẻ cùng mô hình với doanh nghiệp bạn. Vẽ lại cây chỉ số của nhóm A và B cho chính doanh nghiệp mình, ghi rõ mỗi chỉ số lấy từ hệ thống nào. Ngồi cùng một quản lý cửa hàng hoặc quản lý ngành hàng để hỏi họ nhìn con số nào mỗi sáng và vì sao.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 1, 2, 4, 10, 11, 26), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với người dùng. Đối chiếu kết quả với số kế toán trước khi đưa vào báo cáo.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ doanh thu một khu vực giảm. Đi xuống cây chỉ số để tìm nguyên nhân, trình bày kết luận bằng một câu, kèm biểu đồ và đề xuất hành động.

**Hai vai trò, một ngôn ngữ**

Data Analyst tính đúng con số, Business User ra quyết định từ con số. Hai bên chỉ làm việc hiệu quả khi **dùng chung một định nghĩa chỉ số** và cùng hiểu chỉ số đó nằm ở đâu trên cây chỉ số của doanh nghiệp.

### Vai trò của AI trong phân tích bán lẻ

Đến năm 2027, AI có thể hỗ trợ ở ba tầng: tự động phát hiện bất thường (cửa hàng có hao hụt tăng đột biến, mã hàng hết hàng lặp lại), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao doanh số khu vực miền Tây tuần này giảm?"), và đề xuất hành động. Báo cáo e-Conomy SEA 2025 ghi nhận Việt Nam dẫn đầu Đông Nam Á về mức độ người tiêu dùng sử dụng AI.[16]

AI chỉ trả lời đúng khi doanh nghiệp đã có định nghĩa chỉ số thống nhất. Nếu hai phòng ban tính "doanh số cửa hàng hiện hữu" theo hai cách, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: thứ tự đúng là tư duy và dữ liệu trước, AI sau. Doanh nghiệp nào đã chuẩn hóa được 35 phân tích trong ebook này sẽ là doanh nghiệp tận dụng AI nhanh và an toàn nhất.

- Hiểu mô hình kinh doanh trước, rồi bắt đầu từ 8-10 chỉ số cốt lõi.
- Data Analyst và Business User cần thống nhất định nghĩa trước khi làm báo cáo.
- AI hiệu quả nhất khi đứng trên nền dữ liệu và định nghĩa đã chuẩn hóa.

## 7. Thuật ngữ

| Thuật ngữ | Tên đầy đủ | Giải thích |
|---|---|---|
| AOV | Average Order Value | Giá trị trung bình mỗi đơn hàng |
| BOPIS | Buy Online, Pick-up In Store | Đặt hàng online, nhận tại cửa hàng |
| CAC | Customer Acquisition Cost | Chi phí có một khách hàng mới |
| CLV | Customer Lifetime Value | Giá trị vòng đời khách hàng |
| COD | Cash on Delivery | Thanh toán khi nhận hàng |
| COGS | Cost of Goods Sold | Giá vốn hàng bán |
| CPI | Consumer Price Index | Chỉ số giá tiêu dùng |
| CRM | Customer Relationship Management | Hệ thống quản lý quan hệ khách hàng |
| CSAT | Customer Satisfaction Score | Điểm hài lòng của khách hàng |
| DIO | Days Inventory Outstanding | Số ngày tồn kho |
| EBITDA | Earnings Before Interest, Taxes, Depreciation and Amortization | Lợi nhuận trước lãi vay, thuế và khấu hao |
| EPR | Extended Producer Responsibility | Trách nhiệm mở rộng của nhà sản xuất |
| ESG | Environmental, Social and Governance | Môi trường, xã hội và quản trị |
| FMCG | Fast-Moving Consumer Goods | Hàng tiêu dùng nhanh |
| GMROI | Gross Margin Return on Investment | Lợi nhuận gộp trên vốn tồn kho |
| GMV | Gross Merchandise Value | Tổng giá trị hàng hóa giao dịch |
| HHI | Herfindahl-Hirschman Index | Chỉ số mức độ tập trung |
| LFL | Like-for-Like | So sánh cùng điều kiện, tương đương SSSG |
| LLM | Large Language Model | Mô hình ngôn ngữ lớn |
| NPS | Net Promoter Score | Chỉ số sẵn sàng giới thiệu |
| OTIF | On-Time In-Full | Giao đúng hạn và đủ hàng |
| POS | Point of Sale | Hệ thống bán hàng tại quầy |
| RFID | Radio Frequency Identification | Nhận dạng bằng sóng vô tuyến |
| RFM | Recency, Frequency, Monetary | Phân khúc theo lần mua gần nhất, tần suất, giá trị |
| ROI | Return on Investment | Tỷ suất lợi nhuận trên chi phí đầu tư |
| SKU | Stock Keeping Unit | Mã hàng |
| SSSG | Same-Store Sales Growth | Tăng trưởng doanh số cửa hàng hiện hữu |

*Bảng B.1. Thuật ngữ dùng trong ebook.*

## Nguồn

- [16] [Vietnam leads Southeast Asia in AI adoption](https://vccinews.com/news/62254/vietnam-leads-southeast-asia-in-ai-adoption.html)
