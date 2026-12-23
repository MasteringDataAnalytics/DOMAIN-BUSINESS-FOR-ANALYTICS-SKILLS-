# Nhóm D: Tìm nguồn và mua hàng

Câu hỏi của nhóm: Doanh nghiệp đang mua đúng giá, đúng nhà cung cấp và đúng quy trình chưa, và giá trị đang rò rỉ ở khâu nào?

Tìm nhanh bằng `grep -n "^## PT"` rồi chỉ đọc đúng phân tích cần. Số trong ngoặc vuông [n] tra ở `nguon.md`. Mọi con số của "Công ty Tiêu dùng Minh Họa" là số giả định, không dùng làm mốc so sánh.

**Mục lục**

- PT 17. Hiệu quả quy trình mời thầu
- PT 18. Hiệu suất và tuân thủ mua hàng
- PT 19. Hiệu quả đặt mua và chi phí mua
- PT 20. Quan hệ và hiệu suất nhà cung cấp
- PT 21. Bền vững và mua hàng có đạo đức

## Tổng quan nhóm Tìm nguồn và mua hàng

Năm phân tích trong nhóm này đi từ cách chọn nhà cung cấp qua mời thầu, tới kỷ luật mua hàng theo hợp đồng, hiệu quả của từng đơn mua, hiệu suất nhà cung cấp và trách nhiệm môi trường, xã hội của nguồn cung. Theo SCOR DS, cả nhóm thuộc quy trình Source. Với doanh nghiệp sản xuất, chi tiêu mua hàng thường là khoản lớn nhất trong giá vốn, nên một điểm phần trăm ở đây có trọng lượng hơn nhiều điểm ở nơi khác.

## Cây chỉ số nhóm D: Tìm nguồn và mua hàng

```
Tổng chi phí mua hàng (PT 18)
= Chi tiêu theo hợp đồng
    = Khối lượng mua (PT 19) × Giá hợp đồng (PT 10, 17)
+ Chi tiêu ngoài hợp đồng
    + Mua ngoài quy trình (PT 18)
    + Đơn mua khẩn (PT 19)
+ Chi phí do nhà cung cấp gây ra
    + Giao trễ, thiếu (PT 20)
    + Lỗi chất lượng (PT 13, 20)
Yếu tố bao quanh: Rủi ro nguồn cung (PT 20), Bền vững, đạo đức (PT 21), Tuân thủ quy trình (PT 17, 18)
```

### Đọc cây chỉ số này thế nào

Gốc của cây là **tổng chi phí mua hàng**, gồm ba khối cộng lại. Khối thứ nhất là chi tiêu theo hợp đồng, bằng khối lượng mua nhân giá hợp đồng; giá này là kết quả của tìm nguồn và mời thầu (PT 10, PT 17). Khối thứ hai là chi tiêu ngoài hợp đồng, gồm mua ngoài quy trình và đơn mua khẩn (PT 18, PT 19), thường có giá cao hơn. Khối thứ ba là chi phí do nhà cung cấp gây ra khi giao trễ, thiếu hoặc lỗi (PT 20), khoản này hiếm khi nằm trong báo cáo mua hàng nhưng có thật. Ba yếu tố bao quanh là rủi ro nguồn cung, bền vững và tuân thủ quy trình.

**Ví dụ truy vết (minh họa).** Tổng chi phí mua hàng của Công ty Tiêu dùng Minh Họa tăng 96 tỷ đồng, từ 2.004 lên 2.100 tỷ. Đi xuống cây, khối lượng mua tăng 3% làm tăng khoảng 60 tỷ; giá hợp đồng giảm khoảng 1% làm giảm 20 tỷ; chi tiêu ngoài hợp đồng tăng 38 tỷ, trong đó đơn mua khẩn 25 tỷ; chi phí do nhà cung cấp giao trễ và lỗi tăng 18 tỷ. Kết luận: bộ phận mua hàng đã đàm phán được giá tốt hơn, nhưng thành quả đó bị ăn mòn bởi mua khẩn và hiệu suất nhà cung cấp (PT 19, PT 20).

## PT 17. Hiệu quả quy trình mời thầu

Tên tiếng Anh: RFP Process Effectiveness Analysis

### Mục tiêu phân tích

Xác định quy trình mời thầu (RFP, Request for Proposal) có rõ ràng, khách quan, đủ cạnh tranh và hiệu quả hay không, và nhà cung cấp được chọn có thực hiện đúng như đã chào hay không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Chính sách, biểu mẫu, hướng dẫn mời thầu | Theo loại gói | Hồ sơ, pháp chế |
| Hồ sơ gói thầu 12-24 tháng: thư mời, hỏi đáp, hồ sơ chào, bảng chấm | Theo gói, nhà cung cấp | SRM, hồ sơ thầu |
| Tiêu chí, trọng số và đề xuất trao hợp đồng | Theo gói | SRM, hồ sơ thầu |
| Mốc thời gian theo từng giai đoạn | Theo gói, giai đoạn | SRM |
| Hiệu suất và chi phí thực tế của nhà cung cấp sau khi trao | Theo hợp đồng, quý | ERP, QMS |
| Phản hồi của nhà cung cấp thắng, thua và từ chối tham gia | Theo gói | Khảo sát, phỏng vấn |

### Cách tính

- Tỷ lệ phản hồi (%) = Số hồ sơ chào hợp lệ nhận được / Số nhà cung cấp được mời × 100
- Điểm có trọng số = Tổng (Điểm tiêu chí × Trọng số tiêu chí)
- Tỷ lệ tuân thủ quy trình (%) = Số bước bắt buộc đã thực hiện / Tổng số bước bắt buộc × 100
- Độ chính xác của quyết định trao (%) = Số nhà cung cấp đạt mức đã chào sau 12 tháng / Số nhà cung cấp được rà soát × 100

Chọn mẫu gói thầu trải đều theo nhóm hàng và giá trị, gồm ít nhất một gói thất bại hoặc phải làm lại. Tính thời gian từng giai đoạn từ lúc nhu cầu được duyệt tới lúc ký hợp đồng. Tính lại điểm có trọng số và so điểm giữa các người chấm.

### Lưu ý khi phân tích

- **Tiêu chí và trọng số phải được cố định trước khi mở hồ sơ**; kiểm tra dấu thời gian của bảng tiêu chí.
- **Trao cho nhà cung cấp không có điểm cao nhất** mà không có lý do bằng văn bản là rủi ro quản trị.
- **Điểm giá nên tính trên tổng chi phí sở hữu**, không chỉ trên đơn giá chào.
- **Độ chính xác của quyết định trao** là chỉ số nội bộ, cần mẫu đủ lớn; vài gói thầu chưa đủ để kết luận.

### Định dạng kết quả đầu ra

Biểu đồ thanh ngang thời gian bình quân theo giai đoạn của một gói thầu. Kèm bảng tuân thủ của các gói được chọn mẫu và bảng so điểm chấm với hiệu suất thực tế.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Xác định yêu cầu và phê duyệt chiếm hơn nửa thời gian một gói thầu"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): một gói thầu mất bình quân 118 ngày, so với mục tiêu nội bộ 75 ngày. Xác định yêu cầu mất 34 ngày và phê duyệt 29 ngày, cộng lại là 63 ngày, tức 53% tổng thời gian. Bình quân 8 nhà cung cấp được mời thì có 4,2 hồ sơ hợp lệ (tỷ lệ phản hồi 52,5%). Trong 12 nhà cung cấp trúng thầu được rà soát sau 12 tháng, 8 đạt mức đã chào (67%).

Thời gian dài chủ yếu do yêu cầu thay đổi và phê duyệt chậm, không do nhà cung cấp trả lời chậm. Tỷ lệ phản hồi thấp gợi ý yêu cầu chưa rõ, thời hạn chưa hợp lý hoặc nhà cung cấp tin rằng người thắng đã được chọn trước. Điểm chấm cao mà hiệu suất sau đó kém cho thấy tiêu chí chưa đo đúng điều quan trọng.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, mời thầu là một phần của quy trình Source.[28]
- Chưa có số liệu công khai về thời gian và tỷ lệ phản hồi của các gói mời thầu ở khu vực doanh nghiệp tư nhân tại Việt Nam.
- Với hơn 34.000 doanh nghiệp logistics trên thị trường,[5] các gói mời thầu dịch vụ vận tải, kho bãi thường có nhiều nhà cung cấp tiềm năng; vấn đề hay nằm ở đặc tả và dữ liệu sản lượng gửi kèm hồ sơ mời thầu.

### Kỹ thuật nâng cao

Dùng mô hình ngôn ngữ để tóm tắt và đối chiếu hồ sơ chào với yêu cầu theo từng tiêu chí, người chấm duyệt lại trước khi cho điểm. Phân tích độ nhạy của kết quả theo trọng số để biết quyết định trao có vững không.

### Hành động cải thiện chỉ số

1. Chuẩn hóa biểu mẫu, mốc thời gian và cấp phê duyệt theo giá trị và rủi ro; dùng yêu cầu báo giá đơn giản cho gói rủi ro thấp.
2. Xác định tiêu chí, trọng số và hướng dẫn chấm trước khi phát hành.
3. Lập nhóm chấm liên phòng ban, có khai báo xung đột lợi ích.
4. Phản hồi cho nhà cung cấp không trúng và rà soát hiệu suất nhà cung cấp trúng sau 12 tháng.

## PT 18. Hiệu suất và tuân thủ mua hàng

Tên tiếng Anh: Procurement Performance and Compliance Analysis

### Mục tiêu phân tích

Đánh giá bộ phận mua hàng có mang lại tiết kiệm, giá trị hợp đồng, tuân thủ chính sách và kiểm soát rủi ro trên toàn bộ chi tiêu hay không, và giá trị đang rò rỉ ở đâu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Chi tiêu, đơn mua, hóa đơn, thanh toán | Theo dòng, nhà cung cấp | ERP |
| Sổ hợp đồng: giá trị, thời hạn, giá, ngày gia hạn, người phụ trách | Theo hợp đồng | SRM, hợp đồng |
| Phân quyền và hồ sơ phê duyệt | Theo giao dịch | ERP, kiểm toán |
| Tiết kiệm đã được tài chính xác nhận | Theo nhóm hàng, năm | Kế toán, tài chính |
| Nhân sự và chi phí vận hành bộ phận mua hàng | Theo năm | Kế toán, nhân sự |

### Cách tính

- Chi tiêu được quản lý (%) = Chi tiêu do bộ phận mua hàng quản lý / Tổng chi tiêu có thể tác động × 100
- Độ phủ hợp đồng (%) = Chi tiêu theo hợp đồng còn hiệu lực / Tổng chi tiêu có thể tác động × 100
- Rò rỉ giá = Tổng ((Giá trên hóa đơn − Giá hợp đồng) × Số lượng mua), với các dòng cao hơn giá hợp đồng
- Hiệu quả đầu tư của mua hàng = Tiết kiệm năm đã xác nhận / Chi phí vận hành bộ phận mua hàng

Đi từ tổng chi tiêu xuống phần được quản lý, phần theo hợp đồng và phần tuân thủ. Liệt kê hợp đồng tự động gia hạn và hợp đồng hết hạn trong 6-12 tháng tới. Chọn mẫu giao dịch để kiểm tra phê duyệt, chào giá cạnh tranh, phân tách nhiệm vụ và trình tự đơn mua trước hóa đơn.

### Lưu ý khi phân tích

- **Tách giảm chi phí với tránh tăng chi phí**: chỉ khoản đầu hiện trong báo cáo kết quả kinh doanh.
- **Tiết kiệm báo cáo cao mà chi tiêu nhóm hàng không đổi** có thể do sản lượng tăng hoặc đường cơ sở yếu.
- **Chi tiêu ngoài hợp đồng** cần phân biệt chưa có hợp đồng với có hợp đồng mà không dùng; hai nguyên nhân có cách xử lý khác nhau.
- **Đơn mua tạo sau khi hóa đơn về** cho thấy kiểm soát đang bị bỏ qua.

### Định dạng kết quả đầu ra

Biểu đồ thác nước đi từ tổng chi tiêu tới phần được quản lý và phần theo hợp đồng. Kèm lịch hết hạn hợp đồng và bảng tiết kiệm theo nhóm hàng, tách giảm chi phí với tránh tăng chi phí.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Chỉ 55% chi tiêu đi qua hợp đồng còn hiệu lực"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): trong 2.100 tỷ đồng chi tiêu có thể tác động, bộ phận mua hàng quản lý 1.470 tỷ (70%); trong đó 1.160 tỷ đi theo hợp đồng còn hiệu lực (55% tổng chi tiêu) và 310 tỷ mua ngoài hợp đồng (khoảng 15%). Rò rỉ giá trên hóa đơn là 9 tỷ. Tiết kiệm được xác nhận 38 tỷ trên chi phí vận hành 9,5 tỷ, tức hiệu quả đầu tư gấp 4 lần.

Mua ngoài hợp đồng cao cho thấy hợp đồng chưa được biết tới, chưa phù hợp, hoặc khó dùng hơn mua trực tiếp. Rò rỉ giá thường thu hồi được ngay và có thể tài trợ cho các cải tiến khác. 630 tỷ chưa được quản lý là dư địa lớn nhất, nhất là ở các nhóm chi tiêu gián tiếp phân tán.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Source và tác động tới giá vốn hàng bán.[28]
- Chưa có số liệu công khai về tỷ lệ chi tiêu được quản lý hay mua ngoài hợp đồng tại doanh nghiệp Việt Nam.
- Nhận định của tác giả: ở nhiều doanh nghiệp Việt Nam, chi tiêu gián tiếp (dịch vụ, bảo trì, tiếp thị, vận tải thuê ngoài) do từng bộ phận tự mua, nên bước đầu tiên là dựng được bảng chi tiêu sạch theo nhóm hàng.

### Kỹ thuật nâng cao

Tự động đối chiếu ba chiều đơn mua, phiếu nhận hàng và hóa đơn, gắn cờ dòng lệch giá ngay khi hóa đơn về. Dùng học máy phân loại chi tiêu từ mô tả hóa đơn tự do để dựng bảng chi tiêu theo nhóm hàng mà không cần gắn mã thủ công.

### Hành động cải thiện chỉ số

1. Đưa các nhóm chi tiêu chưa quản lý về bộ phận mua hàng, bắt đầu từ nhóm lớn và phân tán nhất.
2. Dùng danh mục điện tử và mua hàng có hướng dẫn để mua đúng quy trình là cách dễ nhất.
3. Tập trung hợp đồng về một nơi, đặt cảnh báo gia hạn và rà soát giá.
4. Kiểm tra hóa đơn theo điều khoản hợp đồng và thu hồi phần tính thừa.

## PT 19. Hiệu quả đặt mua và chi phí mua

Tên tiếng Anh: Buying Efficiency and Purchase Cost Analysis

### Mục tiêu phân tích

Đánh giá các quyết định đặt mua hằng ngày có kịp thời, đủ thông tin và kinh tế hay không, xét trên giá, số lượng đặt, kết quả đàm phán và việc tuân thủ chính sách.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Đơn mua theo mặt hàng, nhà cung cấp, người mua, giá, số lượng | Theo dòng đơn mua | ERP |
| Mốc thời gian: yêu cầu, phê duyệt, đặt hàng, nhận hàng | Theo đơn mua | ERP |
| Giá hợp đồng, giá chuẩn và chỉ số giá thị trường | Theo mặt hàng, tháng | SRM, thị trường |
| Kế hoạch nhu cầu, điểm đặt hàng lại, số lượng đặt tối thiểu | Theo mặt hàng | APS, ERP |
| Đơn mua khẩn và chi phí vận chuyển gấp | Theo đơn | ERP, TMS |

### Cách tính

- Chênh lệch giá mua = (Giá thực tế − Giá chuẩn) × Số lượng thực mua
- Lượng đặt hàng kinh tế = √(2 × Nhu cầu năm × Chi phí một lần đặt / Chi phí lưu giữ một đơn vị một năm)
- Tỷ lệ đơn mua khẩn (%) = Số đơn mua khẩn / Tổng số đơn mua × 100
- Chi phí mỗi đơn mua = Tổng chi phí quy trình đặt mua / Số đơn mua

Lập hồ sơ hoạt động mua theo giá trị, tần suất, nhà cung cấp và người mua để tìm các đơn nhỏ lặp lại cho cùng mặt hàng. Đưa giá thực trả và giá thị trường về cùng một tháng gốc rồi so hai đường để tách kết quả đàm phán khỏi biến động thị trường.

### Lưu ý khi phân tích

- **Lượng đặt hàng kinh tế** giả định nhu cầu đều và biết trước, thời gian đặt hàng cố định, không chiết khấu theo số lượng và không thiếu hàng. Chỉ dùng cho mặt hàng ổn định, mua thường xuyên.
- **Chênh lệch giá có lợi nhờ mua lô lớn** có thể bị bù bởi chi phí lưu giữ và hàng lỗi thời.
- **Chỉ số giá thị trường** phải đúng loại hàng, đúng điều kiện giao và đúng đồng tiền; tách riêng ảnh hưởng tỷ giá.
- **Tỷ lệ đơn mua khẩn cao** thường phản ánh hoạch định, dữ liệu gốc hoặc thời gian đặt hàng, không phải năng lực người mua.

### Định dạng kết quả đầu ra

Biểu đồ đường đặt chỉ số giá mua thực tế cạnh chỉ số giá thị trường. Kèm bảng chênh lệch giá mua theo nhóm hàng, nhà cung cấp, người mua và Pareto đơn nhỏ, đơn khẩn theo nguyên nhân.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Giá mua tăng theo thị trường nhưng không giảm theo"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): trong bốn tháng đầu năm, giá mua một nguyên liệu tăng cùng thị trường lên chỉ số 112. Từ tháng 5, thị trường giảm còn 97 vào tháng 12, nhưng giá mua chỉ giảm còn 106. Tỷ lệ đơn mua khẩn là 11%. Với một mặt hàng có nhu cầu 24.000 đơn vị mỗi năm, chi phí một lần đặt 1,2 triệu đồng và chi phí lưu giữ 8.000 đồng mỗi đơn vị mỗi năm, lượng đặt hàng kinh tế là khoảng 2.700 đơn vị, trong khi công ty đang đặt 800 đơn vị mỗi lần.

Giá tăng theo thị trường nhưng không giảm theo cho thấy điều khoản điều chỉnh giá yếu hoặc không ai theo dõi. Chênh 9 điểm chỉ số ở cuối năm là phần có thể đàm phán lại. Đặt 800 đơn vị mỗi lần tức 30 đơn một năm thay vì khoảng 9, làm chi phí đặt hàng và vận chuyển lẻ tăng.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, đặt mua thuộc quy trình Source.[28] Công thức lượng đặt hàng kinh tế và các giả định của nó có trong các giáo trình quản trị chuỗi cung ứng.[44]
- Năm 2026, giá nhiên liệu và cước vận tải tăng do căng thẳng ở Trung Đông,[16] nên khi so giá mua với thị trường cần tách riêng phần cước vận tải.
- Nhập khẩu 11 tháng năm 2026 đạt 572,49 tỷ USD, tăng 39,5%;[7] với nguyên liệu nhập khẩu, tỷ giá và thuế quan là hai thành phần giá cần theo dõi cùng đơn giá.

### Kỹ thuật nâng cao

Gắn công thức điều chỉnh giá theo chỉ số công bố vào hợp đồng và tự động tính giá nên trả mỗi kỳ. Dùng dự báo giá nguyên liệu ngắn hạn để quyết định thời điểm và khối lượng mua cho các mặt hàng biến động.

### Hành động cải thiện chỉ số

1. Gộp đơn và dùng hợp đồng khung cho các lần mua lặp lại.
2. Tự động bổ sung hàng cho các mặt hàng ổn định, rủi ro thấp.
3. Thêm điều khoản điều chỉnh giá gắn với chỉ số công bố cho nguyên liệu biến động.
4. Xử lý các nguyên nhân hàng đầu của đơn mua khẩn cùng bộ phận hoạch định và vận hành.

## PT 20. Quan hệ và hiệu suất nhà cung cấp

Tên tiếng Anh: Vendor Relationship and Supplier Performance Analysis

### Mục tiêu phân tích

Đánh giá nhà cung cấp thực hiện tốt tới đâu và doanh nghiệp quản lý quan hệ, rủi ro, cải tiến chung với nhà cung cấp hiệu quả thế nào, tập trung vào các nhà cung cấp quan trọng nhất.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Ngày và số lượng thỏa thuận ban đầu, ngày và số lượng nhận | Theo dòng đơn mua | ERP, WMS |
| Lỗi chất lượng đầu vào | Theo lô, nhà cung cấp | QMS |
| Chi tiêu theo nhà cung cấp và nhóm hàng | Theo tháng | ERP |
| Thẻ điểm, biên bản rà soát, kế hoạch cải tiến chung | Theo nhà cung cấp, quý | SRM |
| Thông tin sức khỏe tài chính, tranh chấp, khiếu nại | Theo nhà cung cấp | SRM, tài chính |
| Phản hồi của nhà cung cấp về làm việc với doanh nghiệp | Theo nhà cung cấp | Khảo sát, phỏng vấn |

### Cách tính

- OTIF của nhà cung cấp (%) = Số dòng đơn mua nhận đúng hạn và đủ hàng / Tổng số dòng đơn mua đến hạn × 100
- Độ biến động thời gian giao = Độ lệch chuẩn của thời gian giao thực tế / Thời gian giao thực tế bình quân
- Điểm nhà cung cấp = Tổng (Điểm từng tiêu chí × Trọng số)
- Mức phụ thuộc (%) = Chi tiêu với nhà cung cấp trong nhóm hàng / Tổng chi tiêu của nhóm hàng × 100

Phân đoạn nhà cung cấp thành chiến lược, ưu tiên, giao dịch và có rủi ro, dựa trên chi tiêu, mức trọng yếu và độ khó thay thế. Dựng thẻ điểm gồm chất lượng, giao hàng, chi phí, dịch vụ và đổi mới với trọng số theo phân đoạn, rồi đặt điểm hiệu suất cạnh mức độ quan trọng.

### Lưu ý khi phân tích

- **Đo giao hàng theo ngày và số lượng thỏa thuận ban đầu**, không theo ngày đã dời.
- **Thời gian giao bình quân tốt nhưng biến động cao** vẫn buộc doanh nghiệp giữ tồn kho an toàn lớn (PT 23).
- **Mức phụ thuộc có hai chiều**: doanh nghiệp phụ thuộc nhà cung cấp, và nhà cung cấp phụ thuộc doanh nghiệp. Chiều thứ hai quyết định sức đàm phán và rủi ro khi giảm đơn.
- **Nhà cung cấp phàn nàn về trả chậm hoặc dự báo thất thường** thường chỉ ra nguyên nhân nằm trong chính doanh nghiệp.

### Định dạng kết quả đầu ra

Biểu đồ phân tán bốn ô đặt từng nhà cung cấp theo mức độ quan trọng và điểm hiệu suất. Kèm thẻ điểm có xu hướng của nhà cung cấp chiến lược và kế hoạch phát triển hoặc thay thế.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Nhà cung cấp B quan trọng nhưng điểm hiệu suất chỉ 71"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): nhà cung cấp B có mức độ quan trọng 8 trên 10 nhưng điểm hiệu suất 71, thấp hơn ngưỡng 80. Tỷ lệ OTIF của B là 78%; thời gian giao bình quân 21 ngày với độ lệch chuẩn 7,1 ngày, tức độ biến động 0,34. Công ty mua 62% nhóm hàng này từ B.

Nhà cung cấp trọng yếu, khó thay và thực hiện kém cần cùng cải tiến chứ không phải dọa thay thế. Nhà cung cấp D vừa ít quan trọng vừa điểm thấp thì có thể thay. Dành sự chú ý như nhau cho mọi nhà cung cấp nghĩa là nhà cung cấp chiến lược đang bị quản lý thiếu. Điểm giảm đi cùng sức khỏe tài chính yếu là trường hợp phải báo cáo lên cấp trên ngay.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, hiệu suất nhà cung cấp thuộc quy trình Source; chỉ số cấp 1 là đơn hàng nhà cung cấp hoàn hảo (RL.1.2).[28]
- Trung Quốc là thị trường nhập khẩu lớn nhất của Việt Nam với 186,0 tỷ USD năm 2025;[8] thẻ điểm nhà cung cấp nước ngoài cần tách thời gian sản xuất, thời gian vận chuyển quốc tế và thời gian thông quan.
- Chưa có số liệu công khai về tỷ lệ giao đúng hạn đủ hàng của nhà cung cấp tại Việt Nam.

### Kỹ thuật nâng cao

Chia sẻ dự báo và kế hoạch sản xuất với nhà cung cấp chiến lược qua cổng dữ liệu chung, đồng thời đo độ ổn định của chính dự báo đã gửi. Dùng mô hình cảnh báo sớm kết hợp xu hướng giao hàng, chất lượng và tín hiệu tài chính công khai.

### Hành động cải thiện chỉ số

1. Tập trung quản lý quan hệ vào một số ít nhà cung cấp chiến lược, mỗi nơi có người phụ trách.
2. Rà soát định kỳ với thẻ điểm chung và hành động đã thống nhất.
3. Đưa điều khoản hiệu suất, dịch vụ và chấm dứt vào hợp đồng.
4. Thanh toán đúng hạn đã thỏa thuận và xử lý tranh chấp nhanh.

## PT 21. Bền vững và mua hàng có đạo đức

Tên tiếng Anh: Sustainability and Ethical Sourcing Analysis

### Mục tiêu phân tích

Đánh giá hoạt động mua hàng và chuỗi cung ứng có đáp ứng tiêu chuẩn môi trường và đạo đức của doanh nghiệp hay không, nhận diện nhà cung cấp rủi ro cao và đo tiến độ so với mục tiêu bền vững.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Chính sách bền vững, bộ quy tắc nhà cung cấp, cam kết công bố | Theo văn bản | ESG, hồ sơ |
| Tự đánh giá, báo cáo đánh giá, chứng nhận, hành động khắc phục | Theo nhà cung cấp | SRM, ESG |
| Chi tiêu theo nhà cung cấp, nhóm hàng, nước xuất xứ | Theo năm | ERP |
| Nhiên liệu, điện, bao bì, chất thải, tấn-km vận chuyển | Theo hoạt động, tháng | TMS, đồng hồ điện |
| Hệ số phát thải áp dụng | Theo hoạt động | ESG, phát thải |

### Cách tính

- Phát thải (kg CO₂ tương đương) = Dữ liệu hoạt động × Hệ số phát thải
- Cường độ phát thải = Tổng phát thải / Số tấn giao hoặc doanh thu
- Độ phủ bộ quy tắc (%) = Chi tiêu với nhà cung cấp đã ký bộ quy tắc / Tổng chi tiêu với nhà cung cấp × 100
- Độ phủ đánh giá rủi ro cao (%) = Số nhà cung cấp rủi ro cao được đánh giá trong kỳ / Tổng số nhà cung cấp rủi ro cao × 100

Sàng lọc rủi ro nhà cung cấp theo nước, nhóm hàng, mức thâm dụng lao động và tác động môi trường, không chỉ theo chi tiêu. Tính phát thải cho các hoạt động liên quan nhất, ghi lại giả định và chất lượng dữ liệu, rồi đối chiếu các tuyên bố công khai với bằng chứng còn hiệu lực.

### Lưu ý khi phân tích

- **Phương pháp theo chi tiêu** (nhân số tiền với hệ số bình quân ngành) chỉ giúp tìm điểm nóng, quá thô để chứng minh mức giảm; cần chuyển dần sang dữ liệu hoạt động.
- **Phát thải vận tải** nên tính theo tấn-km và trên toàn bộ vòng đời nhiên liệu, theo khung tính toán thống nhất với ISO 14083.[37]
- **Tổng phát thải giảm trong khi cường độ tăng** có thể chỉ phản ánh sản lượng thấp hơn.
- **Không có phát hiện nào ở nhóm rủi ro cao** có thể là dấu hiệu đánh giá yếu.

### Định dạng kết quả đầu ra

Biểu đồ Pareto phát thải theo hoạt động, kèm ghi chú chất lượng dữ liệu. Bổ sung bản đồ nhiệt rủi ro nhà cung cấp theo nhóm hàng và nước, và bảng độ phủ bộ quy tắc, đánh giá, đóng phát hiện.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Vận tải đường bộ và điện chiếm 75% phát thải đo được"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): phát thải đo được là 11.000 tấn CO₂ tương đương mỗi năm, trong đó vận tải đường bộ 5.200 tấn và điện tại kho, nhà máy 3.100 tấn, cộng lại khoảng 75%. Phạm vi đo ở đây là vận hành và logistics; phát thải của nguyên liệu mua vào được tính ở PT 37. Với 96.000 tấn hàng giao, cường độ là khoảng 115 kg mỗi tấn. Bộ quy tắc phủ 78% chi tiêu, nhưng chỉ 8 trong 20 nhà cung cấp rủi ro cao được đánh giá trong năm (40%).

Độ phủ bộ quy tắc cao đi cùng độ phủ đánh giá thấp cho thấy cam kết có trên giấy nhưng mức bảo đảm còn hạn chế. Hai nguồn phát thải lớn nhất cũng là hai khoản chi phí lớn, nên giảm xe chạy rỗng, tăng tải trọng và tiết kiệm điện vừa giảm phát thải vừa giảm chi phí (PT 14, PT 24).

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Orchestrate và Source; nhóm chỉ số môi trường gồm vật liệu, năng lượng, nước, phát thải khí nhà kính và chất thải.[28]
- Nghị định 119/2025/NĐ-CP, hiệu lực từ 1/8/2025, quy định kiểm kê khí nhà kính với cơ sở thuộc danh mục.[41]
- Quy định chống phá rừng của EU áp dụng từ 30/12/2026 với doanh nghiệp lớn và vừa;[52] nghĩa vụ thẩm định chuỗi cung ứng của EU áp dụng với doanh nghiệp trên 5.000 lao động và trên 1,5 tỷ euro doanh thu từ tháng 7/2029.[39]
- Khoảng 74,7% khối lượng hàng hóa đi đường bộ,[1] nên vận tải đường bộ thường là nguồn phát thải logistics lớn nhất của doanh nghiệp Việt Nam.

### Kỹ thuật nâng cao

Tính phát thải từng chuyến từ dữ liệu hệ thống vận tải (quãng đường, tải trọng, loại xe) thay cho ước lượng theo năm, rồi đưa chỉ số phát thải mỗi tấn-km vào thẻ điểm nhà vận chuyển. Thu thập dữ liệu sơ cấp từ nhóm nhà cung cấp có tác động môi trường lớn nhất.

### Hành động cải thiện chỉ số

1. Đưa tiêu chí bền vững và đạo đức vào chọn nhà cung cấp và thẻ điểm.
2. Ưu tiên đánh giá nhà cung cấp rủi ro cao và hỗ trợ họ khắc phục.
3. Đưa quyền đánh giá, yêu cầu tuân thủ và chấm dứt vào hợp đồng.
4. Báo cáo tiến độ so với mục tiêu, kể cả những mục tiêu chưa đạt.
