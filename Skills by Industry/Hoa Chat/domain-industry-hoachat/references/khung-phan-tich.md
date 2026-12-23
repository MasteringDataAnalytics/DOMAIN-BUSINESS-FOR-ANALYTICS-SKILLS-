Chương 3 (hệ thống dữ liệu, quy trình 5 bước, ba loại so sánh, chọn biểu đồ) và Chương 4 (cấp độ trưởng thành, kế hoạch 90 ngày, vai trò AI).

## Mục lục (số dòng)
- Chương 3. Khung phân tích doanh nghiệp hóa chất: từ câu hỏi kinh doanh đến chỉ số: dòng 9-69
- Chương 4. Lộ trình áp dụng cho Data Analyst và Business User: dòng 70-109

# Khung phân tích và lộ trình áp dụng

## Chương 3. Khung phân tích doanh nghiệp hóa chất: từ câu hỏi kinh doanh đến chỉ số

41 phân tích không đứng riêng lẻ. Mỗi phân tích bắt đầu từ một câu hỏi kinh doanh, lấy dữ liệu từ một hệ thống cụ thể trong nhà máy hoặc văn phòng, đi qua một chỉ số đã thống nhất định nghĩa, và chỉ có ý nghĩa khi được đặt cạnh một mốc so sánh phù hợp.

Mỗi tệp nhóm A đến F mở đầu bằng một **cây chỉ số riêng cho nhóm đó**. Các nhóm còn liên kết chéo: một nguồn lưu huỳnh bị gián đoạn (nhóm F) làm nhà máy chạy thấp công suất (nhóm A), đẩy giá thành lên, kéo biên lợi nhuận đi xuống (nhóm B, D) và có thể buộc doanh nghiệp tìm nguyên liệu thay thế (nhóm E).

### 3.1 Dữ liệu doanh nghiệp hóa chất nằm ở những hệ thống nào?

Mỗi chỉ số trong tài liệu này lấy dữ liệu từ một hoặc vài hệ thống dưới đây; ở doanh nghiệp nhỏ, một số "hệ thống" vẫn là sổ giấy hoặc bảng tính.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| DCS, historian | Distributed Control System, điều khiển quá trình và lưu lịch sử tín hiệu | Nhiệt độ, áp suất, lưu lượng, trạng thái chạy dừng |
| LIMS | Laboratory Information Management System, quản lý phòng kiểm nghiệm | Hàm lượng, tạp chất, độ tinh khiết theo lô |
| MES | Manufacturing Execution System, điều hành sản xuất | Sản lượng ca, mẻ, tiêu hao, dừng máy |
| CMMS | Computerized Maintenance Management System, quản lý bảo trì | Phiếu sửa chữa, hỏng hóc, phụ tùng, giờ chạy |
| HSE | Health, Safety and Environment, an toàn, sức khỏe, môi trường | Sự cố, suýt sự cố, giấy phép làm việc, đào tạo |
| Quan trắc | Quan trắc môi trường tự động, sổ chất thải | Nước thải, khí thải, chất thải nguy hại, phát thải |
| Hồ sơ pháp lý, SDS | Safety Data Sheet, bảng dữ liệu an toàn | Đăng ký, khai báo hóa chất, chứng nhận |
| ERP | Enterprise Resource Planning, hoạch định nguồn lực | Giá vốn, mua hàng, tồn kho, công nợ, tài sản |
| WMS, TMS | Warehouse / Transport Management System, kho, vận tải | Tồn kho theo lô, chuyến xe bồn, thời gian giao |
| CRM | Customer Relationship Management, quản lý khách hàng | Đơn hàng, hợp đồng, giá bán, khiếu nại |

*Bảng 3.1. Các hệ thống chứa dữ liệu trong doanh nghiệp hóa chất.*

### 3.2 Quy trình phân tích: bản rút gọn và thực tế

Để 41 phân tích dễ theo dõi, tài liệu này trình bày mỗi phân tích theo một trình tự rút gọn gồm năm việc:

1. **Đặt câu hỏi kinh doanh.** Ví dụ: "Vì sao giá thành mỗi tấn NPK quý này tăng 8% dù giá nguyên liệu không đổi?" thay vì "Làm báo cáo sản lượng".
2. **Thống nhất chỉ số và định nghĩa.** Sản lượng tính theo tấn thương phẩm hay tấn quy đổi 100% hoạt chất, công suất tính theo thiết kế hay theo năng lực thực tế, hiệu suất tính so với lý thuyết hay so với nguyên liệu đưa vào; đây là nguồn gốc của phần lớn các cuộc tranh luận "số của ai đúng".
3. **Chuẩn bị dữ liệu** từ hệ thống điều khiển, phòng kiểm nghiệm, bảo trì, kho và kế toán, rồi nối chúng bằng mã lô, mã thiết bị và mã sản phẩm.
4. **Tách nhân tố** theo cây chỉ số, so với kỳ trước, kế hoạch và nhóm tham chiếu.
5. **Diễn giải thành hành động**, có người phụ trách và thời hạn, gắn với lịch bảo dưỡng và kế hoạch sản xuất.

### 3.3 Ba loại so sánh giúp một con số có ý nghĩa

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Tiêu hao năng lượng mỗi tấn quý này so với cùng quý năm trước | So tháng có bảo dưỡng lớn với tháng chạy liên tục |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Sản lượng so với kế hoạch, giao hàng so với hợp đồng bao tiêu | Kế hoạch đặt theo tấn thương phẩm, thực tế đo theo hoạt chất |
| Với nhóm tương đồng | Ở mức nào so với đối thủ, công nghệ tham chiếu? | Hệ số công suất so với ngành hóa chất châu Âu | So nhà máy công nghệ khác thế hệ hoặc khác nguyên liệu đầu vào |

*Bảng 3.2. Ba loại so sánh và bẫy thường gặp.*

### 3.4 Chọn đúng biểu đồ cho đúng câu hỏi

| Câu hỏi của người xem | Loại biểu đồ | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 01, 23, 32, 38 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 18 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 04, 05, 30, 40 |
| Phần nào tạo ra mức tăng, mức giảm, mất đi qua từng bước? | Thác nước, thanh hai chiều, phễu | PT 03, 11, 14, 15, 21, 35 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 06, 12, 24, 33 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 02, 07, 16, 19, 22, 25, 37, 39 |
| Trước và sau, kế hoạch và thực tế? | Quả tạ | PT 20, 29, 31 |
| So các nhóm trên hai chỉ số? | Cột nhóm, khung nhỏ cạnh nhau | PT 10, 13, 26, 34, 41 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 08, 09, 17, 27, 28, 36 |

*Bảng 3.3. Chọn loại biểu đồ theo câu hỏi.*

## Chương 4. Lộ trình áp dụng cho Data Analyst và Business User

Không ai cần nắm cả 41 phân tích cùng lúc. Cách hiệu quả nhất là hiểu doanh nghiệp tạo ra lợi nhuận và tiêu tốn chi phí ở đâu trên đường đi của một tấn nguyên liệu, từ cảng nhập tới tháp phản ứng, kho thành phẩm và khách hàng, bắt đầu từ một nhóm nhỏ chỉ số có tác động lớn, thống nhất định nghĩa với người dùng, rồi mở rộng dần.

### 4.1 Đơn vị của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết đơn vị mình đang ở cấp độ nào về dữ liệu, vì mỗi cấp cần một nhóm phân tích khác nhau. Doanh nghiệp hóa chất thường có dữ liệu điều khiển quá trình rất chi tiết và dữ liệu tài chính khá tốt, nhưng hai nguồn này hiếm khi được nối với nhau, còn dữ liệu an toàn, môi trường và hồ sơ pháp lý thường nằm trong file rời rạc.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Nhật ký ca ghi tay, bảng tính; mỗi bộ phận một định nghĩa sản lượng, công suất, giá thành | PT 01, 03, 11, 13, 18: công suất, hiệu suất sản phẩm, vốn lưu động, biên theo phân khúc, an toàn |
| 2. Chuẩn hóa | Mã lô, mã thiết bị, mã sản phẩm nối từ DCS, LIMS, CMMS tới ERP; định nghĩa chỉ số thống nhất; báo cáo theo tháng | Thêm PT 02, 06, 12, 14, 16, 21, 24, 38: năng lượng, độ tin cậy, ROI nhà máy, rủi ro giá, phát thải, REACH, danh mục, nhà cung cấp |
| 3. Dự báo và tối ưu | Bảo trì dự đoán, tối ưu điều kiện vận hành, mô phỏng giá và rủi ro, danh mục R&D định lượng | Thêm PT 04, 08, 27, 33, 36, 39, 41: xúc tác, điều kiện phản ứng, mở rộng thị trường, R&D, nguyên liệu thay thế, dòng thương mại, tích hợp dọc |

*Bảng 4.1. Ba cấp độ trưởng thành phân tích dữ liệu doanh nghiệp hóa chất. Nguồn: nhận định của tác giả.*

### 4.2 Kế hoạch 90 ngày để hiểu domain hóa chất

1. **Ngày 1-30: đi theo một tấn nguyên liệu.** Đi cùng kỹ sư vận hành qua phòng điều khiển, phân xưởng phản ứng, phòng kiểm nghiệm và kho thành phẩm; ngồi một buổi với bộ phận an toàn và mua hàng. Vẽ lại cây chỉ số nhóm A và nhóm F cho chính đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai ghi.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 01, 02, 03, 06, 11, 13, 18), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với sản xuất, kỹ thuật, an toàn và kế toán. Đặc biệt thống nhất đơn vị sản lượng (tấn thương phẩm hay quy đổi hoạt chất), công suất dùng làm mẫu số và cách phân bổ chi phí chung.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ giá thành một sản phẩm tăng trong quý vừa rồi. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu vận hành, kiểm nghiệm, bảo trì và kế toán theo mã lô, trình bày kết quả và hành động đề xuất trước kỳ kế hoạch tiếp theo.

> **Hai vai trò, một ngôn ngữ**
>
> Data Analyst tính đúng con số, Business User ra quyết định từ con số. Ở doanh nghiệp hóa chất, Business User là giám đốc nhà máy, trưởng phòng kỹ thuật công nghệ, trưởng phòng an toàn môi trường, trưởng phòng mua hàng, giám đốc kinh doanh, giám đốc tài chính. Hai bên chỉ làm việc hiệu quả khi cùng hiểu một tấn nguyên liệu đi qua những bước nào và mỗi bước để lại dữ liệu gì.

### 4.3 Vai trò của AI trong phân tích hóa chất

Đến năm 2027, AI có thể hỗ trợ doanh nghiệp hóa chất ở ba tầng: tự động phát hiện bất thường (tiêu hao năng lượng tăng, hiệu suất phản ứng lệch đường chuẩn, rung thiết bị bất thường, lô nguyên liệu dao động), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao giá thành NPK quý này cao hơn quý trước?") và hỗ trợ quyết định (lịch thay xúc tác, tỷ lệ khóa giá nguyên liệu, phân bổ khối lượng giữa các nguồn nhập).

AI chỉ trả lời đúng khi doanh nghiệp đã có định nghĩa chỉ số thống nhất. Nếu phân xưởng tính sản lượng theo tấn thương phẩm còn kế toán tính theo tấn quy đổi hoạt chất, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: với doanh nghiệp hóa chất, thứ tự đúng là tư duy, mã dữ liệu chung từ phân xưởng tới lô hàng và định nghĩa chỉ số trước, AI sau. Dữ liệu vận hành và an toàn của nhà máy hóa chất là dữ liệu nhạy cảm, nên một AI Agent hỏi đáp dữ liệu cần được kiểm soát ai được xem dữ liệu nào, không được kết nối trực tiếp vào hệ thống điều khiển, và truy vết được mọi câu trả lời.

- Hiểu đường đi của một tấn nguyên liệu từ cảng nhập tới khách hàng trước, rồi bắt đầu từ 8-10 chỉ số cốt lõi.
- Data Analyst và Business User cần thống nhất đơn vị sản lượng, mẫu số công suất và cách phân bổ chi phí trước khi làm báo cáo.
- AI hiệu quả nhất khi đứng trên nền dữ liệu đã chuẩn hóa, nối được từ hệ thống điều khiển tới kế toán, và được kiểm soát chặt.

# Phụ lục
