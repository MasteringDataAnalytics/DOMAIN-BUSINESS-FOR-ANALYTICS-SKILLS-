# Nhóm A: Chiến lược chuỗi cung ứng

Câu hỏi của nhóm: Chuỗi cung ứng đang phục vụ đúng mục tiêu kinh doanh chưa, và có đủ kế hoạch, mạng lưới, con người để chịu được biến động không?

Tìm nhanh bằng `grep -n "^## PT"` rồi chỉ đọc đúng phân tích cần. Số trong ngoặc vuông [n] tra ở `nguon.md`. Mọi con số của "Công ty Tiêu dùng Minh Họa" là số giả định, không dùng làm mốc so sánh.

**Mục lục**

- PT 01. Mức độ liên kết chiến lược chuỗi cung ứng
- PT 02. Độ chính xác và độ lệch dự báo nhu cầu
- PT 03. Hiệu quả hoạch định bán hàng và vận hành
- PT 04. Tối ưu mạng lưới chuỗi cung ứng
- PT 05. Khả năng phục hồi và sẵn sàng ứng phó gián đoạn
- PT 06. Năng lực và nhân tài chuỗi cung ứng
- PT 07. Quản trị rủi ro và tuân thủ
- PT 08. Hiệu quả chương trình cải tiến liên tục

## Tổng quan nhóm Chiến lược chuỗi cung ứng

Tám phân tích trong nhóm này trả lời câu hỏi: chiến lược chuỗi cung ứng có khớp với ưu tiên kinh doanh không, dự báo và kế hoạch có đáng tin không, mạng lưới có hợp lý không, và tổ chức có đủ sức chống chịu, đủ người, đủ kỷ luật cải tiến không. Theo SCOR DS, phần lớn nhóm này thuộc hai quy trình Orchestrate và Plan: đây là nơi quyết định mọi con số vận hành ở các nhóm sau.

## Cây chỉ số nhóm A: Chiến lược chuỗi cung ứng

```
Chi phí chuỗi cung ứng trên doanh thu (PT 01)
= Tổng chi phí
    + Hoạch định, tồn kho (PT 02, 03)
    + Mạng lưới, vận tải (PT 04)
    + Gián đoạn, tuân thủ (PT 05, 07)
÷ Doanh thu
    = Sản lượng bán (PT 03) × Giá bán
Yếu tố bao quanh: Con người (PT 06), Cải tiến liên tục (PT 08), Chu kỳ tiền mặt (PT 01)
```

### Đọc cây chỉ số này thế nào

Gốc của cây là **chi phí chuỗi cung ứng trên doanh thu**, tức tổng chi phí hoạch định, mua hàng, sản xuất liên quan tới điều phối, kho, vận tải và xử lý đơn hàng chia cho doanh thu. Tử số gồm ba khối: chi phí do hoạch định và tồn kho (PT 02, 03), chi phí mạng lưới và vận tải (PT 04), chi phí do gián đoạn và tuân thủ (PT 05, 07). Mẫu số là doanh thu, bằng sản lượng bán nhân giá bán. Ba yếu tố bao quanh, con người, cải tiến liên tục và chu kỳ tiền mặt, không nằm trong công thức nhưng quyết định chi phí sẽ đi lên hay đi xuống khi quy mô tăng.

**Ví dụ truy vết (minh họa).** Chi phí chuỗi cung ứng của Công ty Tiêu dùng Minh Họa tăng từ 9,1% lên 9,6% doanh thu, dù doanh thu tăng từ 3.810 lên 4.000 tỷ đồng. Tổng chi phí tăng khoảng 37 tỷ đồng, từ 347 lên 384 tỷ. Đi xuống cây, khối hoạch định và tồn kho tăng 21 tỷ do dự báo lệch làm phát sinh lưu kho và vận chuyển gấp; khối mạng lưới tăng 9 tỷ; khối gián đoạn tăng 7 tỷ vì một nhà cung cấp hương liệu giao trễ. Kết luận: việc cần làm trước nằm ở dự báo và kế hoạch chung (PT 02, 03), không nằm ở đàm phán cước vận tải.

## PT 01. Mức độ liên kết chiến lược chuỗi cung ứng

Tên tiếng Anh: Overarching Supply Chain Strategy Alignment Analysis

### Mục tiêu phân tích

Kiểm tra chiến lược chuỗi cung ứng có được viết ra, được cấp ngân sách và khớp với ưu tiên kinh doanh hay không, đồng thời đo hai chỉ số tổng hợp nhất của cả chuỗi: tổng chi phí chuỗi cung ứng trên doanh thu và chu kỳ tiền mặt. Kết quả cho biết ngân sách có đi theo ưu tiên không và tiền đang nằm lại ở khâu nào.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Ưu tiên kinh doanh và danh mục sáng kiến chuỗi cung ứng | Theo sáng kiến, năm | Hồ sơ chiến lược, kế hoạch năm |
| Ngân sách và chi thực tế theo sáng kiến | Theo sáng kiến, quý | Kế toán, tài chính |
| Chi phí hoạch định, mua hàng, kho, vận tải, xử lý đơn | Theo khoản mục, tháng | ERP, kế toán |
| Tồn kho, phải thu, phải trả, doanh thu, giá vốn | Theo tháng | ERP, kế toán |
| Bộ chỉ số, người phụ trách, mục tiêu | Theo chỉ số | Hồ sơ, bảng tính nội bộ |

### Cách tính

- Chi phí chuỗi cung ứng trên doanh thu (%) = Tổng chi phí quản trị chuỗi cung ứng / Doanh thu × 100
- Chu kỳ tiền mặt (ngày) = Số ngày tồn kho + Số ngày phải thu − Số ngày phải trả
- Độ phủ chiến lược (%) = Số ưu tiên kinh doanh có ít nhất một sáng kiến được cấp vốn / Tổng số ưu tiên × 100
- Ngân sách đúng ưu tiên (%) = Chi cho sáng kiến hỗ trợ trực tiếp một ưu tiên / Tổng chi cho sáng kiến × 100

Số ngày tồn kho và số ngày phải trả tính trên giá vốn hàng bán; số ngày phải thu tính trên doanh thu. Lập ma trận ưu tiên kinh doanh (cột) và sáng kiến (hàng), đánh dấu hỗ trợ trực tiếp, gián tiếp hoặc không liên quan, rồi so tỷ trọng ngân sách với mức quan trọng của từng ưu tiên.

### Lưu ý khi phân tích

- **Phạm vi chi phí** phải cố định giữa các kỳ: ghi rõ có gồm khấu hao kho, chi phí vốn của tồn kho và công nghệ hay không. Giá vốn hàng bán được theo dõi riêng.
- **Chu kỳ tiền mặt ngắn không phải lúc nào cũng tốt**: kéo dài ngày phải trả có thể làm nhà cung cấp nhỏ suy yếu và quay lại thành rủi ro nguồn cung.
- **Độ phủ chiến lược và ngân sách đúng ưu tiên** là chỉ số nội bộ, không có trong SCOR DS; chỉ dùng để so với chính mình qua các năm.
- **Chỉ số mâu thuẫn giữa các bộ phận** (vận tải đo chi phí mỗi chuyến, kinh doanh cam kết giao ngày hôm sau) thường giải thích kết quả kém nhiều hơn năng lực của từng bộ phận.

### Định dạng kết quả đầu ra

Biểu đồ thác nước tách thay đổi của chu kỳ tiền mặt thành ba thành phần. Kèm ma trận ưu tiên và sáng kiến có ghi ngân sách, và xu hướng chi phí chuỗi cung ứng trên doanh thu theo quý.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Chu kỳ tiền mặt dài thêm 6 ngày, chủ yếu do tồn kho"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): chu kỳ tiền mặt tăng từ 49 lên 55 ngày. Số ngày tồn kho tăng 8 (từ 54 lên 62), số ngày phải thu tăng 1 (từ 40 lên 41), số ngày phải trả tăng 3 (từ 45 lên 48) nên kéo chu kỳ ngắn lại 3 ngày. Công ty có 5 ưu tiên kinh doanh, 4 ưu tiên có sáng kiến được cấp vốn (độ phủ 80%), nhưng chỉ 58% ngân sách sáng kiến đi vào các ưu tiên đó.

Tiền đang nằm lại ở tồn kho, không ở công nợ khách hàng. Độ phủ cao nhưng ngân sách đúng ưu tiên thấp cho thấy chiến lược có trên giấy còn tiền vẫn chạy theo các dự án cũ. Chi phí trên doanh thu tăng không tự động là xấu nếu đó là lựa chọn có chủ đích để nâng dịch vụ; nó là vấn đề khi không ai chỉ ra được lựa chọn nào gây ra mức tăng.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Orchestrate; hai chỉ số cấp 1 tương ứng là tổng chi phí quản trị chuỗi cung ứng (CO.1.1) và chu kỳ tiền mặt (AM.1.1).[28] Công thức chu kỳ tiền mặt đã có từ SCOR phiên bản 11.[46]
- Ở tầm nền kinh tế, chi phí logistics của Việt Nam ước khoảng 16-17% GDP;[1] con số này không dùng để so với tỷ lệ chi phí trên doanh thu của một doanh nghiệp.
- Chưa có số liệu công khai về chi phí chuỗi cung ứng trên doanh thu theo ngành tại Việt Nam.

### Kỹ thuật nâng cao

Phân đoạn chuỗi cung ứng theo nhu cầu của từng nhóm sản phẩm và kênh, một chủ đề được bổ sung trong ấn bản mới của giáo trình Chopra,[44] rồi tính chi phí và chu kỳ tiền mặt riêng cho từng phân đoạn thay vì một con số chung. Bổ sung tỷ suất lợi nhuận trên vốn lưu động để nối chỉ số vận hành với tài chính.

### Hành động cải thiện chỉ số

1. Viết một tuyên bố chiến lược ngắn, nêu rõ đánh đổi giữa chi phí, dịch vụ, tiền mặt và rủi ro.
2. Dừng hoặc hoãn sáng kiến không hỗ trợ ưu tiên nào, chuyển ngân sách sang ưu tiên chưa được cấp vốn.
3. Thay các chỉ số chức năng mâu thuẫn bằng chỉ số xuyên suốt như tỷ lệ đơn hàng hoàn hảo và tổng chi phí đến nơi.
4. Rà soát chiến lược hằng năm với kinh doanh, tài chính, vận hành và sau mỗi biến động lớn của thị trường.

## PT 02. Độ chính xác và độ lệch dự báo nhu cầu

Tên tiếng Anh: Demand Forecasting Accuracy and Bias Analysis

### Mục tiêu phân tích

Đo dự báo nhu cầu sai bao nhiêu và lệch về phía nào, tìm nhóm hàng tập trung sai số, và xác định bước nào trong quy trình dự báo làm kết quả tốt lên hay tệ đi. Kết quả dùng để đặt tồn kho an toàn theo sai số thực và bỏ những bước điều chỉnh không tạo giá trị.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lịch sử dự báo, lưu từng phiên bản | Theo mã hàng, địa điểm, kỳ, bước | APS, bảng tính kế hoạch |
| Nhu cầu thực, hoặc lượng giao đã bù phần hết hàng | Theo mã hàng, địa điểm, kỳ | ERP, OMS |
| Lịch khuyến mãi, thay đổi giá, ra sản phẩm mới | Theo mã hàng, tuần | CRM, bán hàng |
| Thời gian đặt hàng theo mã hàng | Theo mã hàng, nhà cung cấp | ERP |
| Nhật ký điều chỉnh tay và lý do | Theo lần điều chỉnh | APS, bảng tính kế hoạch |

### Cách tính

- WMAPE (%) = Tổng |Thực tế − Dự báo| / Tổng Thực tế × 100
- Độ chính xác dự báo (%) = Lớn nhất của (0; 100 − WMAPE)
- Độ lệch dự báo (%) = Tổng (Dự báo − Thực tế) / Tổng Thực tế × 100
- Giá trị gia tăng của một bước (điểm) = WMAPE của bước trước − WMAPE của bước này

WMAPE (Weighted Mean Absolute Percentage Error) là sai số phần trăm tuyệt đối có trọng số theo sản lượng. So thực tế với bản dự báo có hiệu lực tại thời điểm ra quyết định cung ứng, thường sớm hơn một lần thời gian đặt hàng. Phân nhóm mã hàng theo giá trị (A, B, C) và độ biến động (X, Y, Z) bằng hệ số biến thiên, rồi báo cáo sai số và độ lệch theo từng nhóm.

### Lưu ý khi phân tích

- **WMAPE có thể vượt 100%**, nên độ chính xác phải chặn dưới ở 0, không lấy 100 trừ thẳng.
- **Lượng giao không phải nhu cầu**: khi hết hàng, lượng giao thấp hơn nhu cầu thật; cần gắn cờ kỳ hết hàng trước khi tính.
- **Dự báo sửa sát ngày bán** trông chính xác nhưng vô dụng cho hoạch định; luôn ghi rõ độ trễ đang dùng.
- **Nhu cầu ngắt quãng** (nhiều kỳ bằng 0) làm sai số phần trăm méo; với nhóm này nên dùng MASE và thay chính sách tồn kho thay vì cố dự báo.[30]
- **Ngưỡng phân nhóm X, Y, Z** là quy ước nội bộ, cần ghi rõ.

### Định dạng kết quả đầu ra

Biểu đồ cột bậc thang cho thấy WMAPE sau từng bước của quy trình, bắt đầu từ dự báo naive (lặp lại kỳ trước hoặc cùng kỳ năm trước). Kèm bảng sai số và độ lệch theo nhóm mã hàng và Pareto các mã hàng có sai số tuyệt đối lớn nhất.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Đầu vào từ kinh doanh làm sai số dự báo tăng 4 điểm"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): dự báo naive có WMAPE 38%; mô hình thống kê đưa xuống 29%; chuyên viên hoạch định điều chỉnh còn 27%; sau khi kinh doanh bổ sung, sai số tăng lên 31%; bản đồng thuận cuối là 30%. Độ lệch của bản đồng thuận là +9%, tức dự báo cao hơn thực tế.

Mô hình thống kê tạo giá trị 9 điểm, chuyên viên thêm 2 điểm, còn bước kinh doanh bổ sung làm mất 4 điểm. Độ lệch dương kéo dài thường đi cùng tồn kho thừa và hàng cận hạn; độ lệch âm đi cùng hết hàng và vận chuyển gấp. Độ lệch dễ sửa hơn sai số vì nó thường đến từ chỉ tiêu doanh số và thói quen, không đến từ bất định thật của nhu cầu.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Plan.[28] MASE so sai số của dự báo với sai số của phương pháp naive trên dữ liệu lịch sử; nhỏ hơn 1 nghĩa là tốt hơn naive.[30] Sai số phần trăm chỉ phù hợp khi giá trị thực luôn lớn hơn 0 rõ rệt.[31]
- Chưa có số liệu công khai về độ chính xác dự báo của doanh nghiệp Việt Nam; mốc so sánh nên là dự báo naive và kỳ trước của chính doanh nghiệp.
- Nhu cầu tại Việt Nam chịu ảnh hưởng mạnh của Tết Nguyên đán theo âm lịch, nên so cùng kỳ phải căn theo tuần trước và sau Tết, không theo tháng dương lịch.

### Kỹ thuật nâng cao

Chuyển từ dự báo một con số sang dự báo xác suất: cho ra khoảng giá trị theo phân vị và đo bằng sai số phân vị, để tồn kho an toàn bám theo phân vị thay vì theo công thức gần đúng. Bổ sung tín hiệu theo dõi (tổng sai số tích lũy chia cho sai số tuyệt đối trung bình) để phát hiện lệch hệ thống sớm.

### Hành động cải thiện chỉ số

1. Xem độ lệch hằng tháng với chính những người cung cấp đầu vào và sửa độ lệch trước khi sửa sai số.
2. Bỏ hoặc giới hạn các điều chỉnh tay không cải thiện độ chính xác; yêu cầu ghi lý do cho phần còn lại.
3. Tự động hóa dự báo cho nhóm hàng ổn định, dồn thời gian chuyên viên vào nhóm giá trị cao, biến động.
4. Lập quy trình để kinh doanh và tiếp thị báo khuyến mãi, ra hàng mới trước hạn chốt kế hoạch.

## PT 03. Hiệu quả hoạch định bán hàng và vận hành

Tên tiếng Anh: Sales and Operations Planning (S&OP) Effectiveness Analysis

### Mục tiêu phân tích

Đánh giá quy trình S&OP có tạo ra một kế hoạch duy nhất, đã đối chiếu với tài chính và được cả kinh doanh, vận hành, tài chính cùng dùng hay không, và doanh nghiệp có thực hiện đúng kế hoạch đó không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lịch họp, thành phần dự, biên bản 6-12 chu kỳ | Theo chu kỳ | Hồ sơ, biên bản họp |
| Kế hoạch nhu cầu, cung ứng, tồn kho đã duyệt | Theo nhóm hàng, tháng | APS, bảng tính kế hoạch |
| Kế hoạch tài chính cùng kỳ | Theo nhóm hàng, tháng | Kế toán, tài chính |
| Doanh số, sản lượng, tồn kho thực tế | Theo nhóm hàng, tháng | ERP |
| Sổ quyết định và hành động, người phụ trách, hạn | Theo hành động | Hồ sơ, bảng tính nội bộ |

### Cách tính

- Mức thực hiện kế hoạch (%) = Thực tế / Kế hoạch đã duyệt × 100
- Chênh lệch giữa các kế hoạch (%) = |Kế hoạch vận hành − Kế hoạch tài chính| / Kế hoạch tài chính × 100
- Tỷ lệ đóng hành động đúng hạn (%) = Hành động đóng đúng hạn / Hành động đến hạn × 100
- Tỷ lệ tham dự của người ra quyết định (%) = Số lượt dự / Số lượt cần dự × 100

Vẽ lại quy trình theo các bước: thu thập dữ liệu, rà soát nhu cầu, rà soát cung ứng, họp tiền S&OP, họp điều hành. Đọc biên bản để phân loại mỗi nội dung là quyết định hay cập nhật tình hình, và ước lượng tỷ trọng thời gian dành cho tháng hiện tại so với các tháng xa hơn.

### Lưu ý khi phân tích

- **So với kế hoạch đã duyệt tại cuộc họp điều hành**, không so với kế hoạch đã sửa sau đó.
- **Mức thực hiện tính theo nhóm hàng** rồi mới cộng; bù trừ giữa nhóm vượt và nhóm hụt che mất vấn đề cơ cấu.
- **Các chỉ số quy trình ở đây là chỉ số nội bộ**, không có định nghĩa chuẩn; giữ nguyên cách tính giữa các chu kỳ.
- **Tầm nhìn kế hoạch**: S&OP theo thông lệ nhìn cuốn chiếu ít nhất 18 tháng; việc của tháng hiện tại thuộc về điều hành ngắn hạn.

### Định dạng kết quả đầu ra

Biểu đồ cột nhóm đặt kế hoạch đã duyệt cạnh thực tế theo từng chu kỳ. Kèm bảng quyết định, người phụ trách, tỷ lệ đóng hành động và sơ đồ quy trình có đánh dấu điểm hở.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Thực tế thấp hơn kế hoạch 4-6% trong cả sáu chu kỳ"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): trong sáu chu kỳ, doanh thu thực tế đạt từ 94% đến 96% kế hoạch đã duyệt, chu kỳ nào cũng thấp hơn. Kế hoạch sản lượng của vận hành quy ra doanh thu tháng 6 là 362 tỷ đồng, kế hoạch của tài chính là 338 tỷ, chênh 7,1%. Tỷ lệ đóng hành động đúng hạn là 61%.

Thực tế luôn thấp hơn kế hoạch cùng một phía là dấu hiệu của độ lệch có hệ thống, không phải của thực thi kém; nếu mức thực hiện dao động rộng cả hai phía thì nguyên nhân mới là đầu vào bất ổn. Ba bộ phận dùng ba kế hoạch khác nhau cho thấy cuộc họp đang là họp báo cáo, chưa phải quy trình ra quyết định. Tỷ lệ đóng hành động thấp thường phản ánh thiếu người bảo trợ ở cấp điều hành.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Plan.[28] Mô hình trưởng thành năm giai đoạn của Gartner đặt "một kế hoạch chung" ở giai đoạn Tích hợp.[33]
- Chưa có khảo sát công khai về mức độ áp dụng S&OP tại doanh nghiệp Việt Nam.
- Nhận định của tác giả: ở doanh nghiệp Việt Nam, chỉ tiêu doanh số giao từ trên xuống thường được dùng luôn làm dự báo, nên độ lệch dương của kế hoạch là hiện tượng phổ biến cần đo.

### Kỹ thuật nâng cao

Tách điều hành ngắn hạn (S&OE, Sales and Operations Execution, tầm nhìn 0-12 tuần) khỏi S&OP để cuộc họp tháng không bị cuốn vào xử lý sự vụ. Mở rộng thành hoạch định kinh doanh tích hợp (IBP, Integrated Business Planning) khi kế hoạch sản lượng đã được quy đổi và đối chiếu với kế hoạch tài chính trong mọi chu kỳ. Chuẩn bị sẵn ít nhất hai kịch bản có tác động tới sản lượng, tồn kho và biên lợi nhuận trước cuộc họp điều hành.

### Hành động cải thiện chỉ số

1. Chỉ định một người bảo trợ cấp điều hành và một người chủ trì quy trình có thẩm quyền liên phòng ban.
2. Cố định lịch họp cả năm, yêu cầu người ra quyết định hoặc người được ủy quyền đầy đủ tham dự.
3. Đối chiếu kế hoạch sản lượng với kế hoạch tài chính trong mọi chu kỳ, ghi lại giả định của phần chênh còn lại.
4. Mở đầu mỗi cuộc họp điều hành bằng mức thực hiện kế hoạch, độ lệch và tỷ lệ đóng hành động của chu kỳ trước.

## PT 04. Tối ưu mạng lưới chuỗi cung ứng

Tên tiếng Anh: Supply Chain Network Optimization Analysis

### Mục tiêu phân tích

Xác định số lượng, vị trí và vai trò của nhà máy, trung tâm phân phối và tuyến vận tải có cho mức dịch vụ cần thiết với tổng chi phí thấp nhất hay không, và so sánh các phương án cấu hình khác.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Dữ liệu chuyến hàng: điểm đi, điểm đến, khối lượng, cước | Theo chuyến, 12 tháng | TMS |
| Chi phí cố định, biến đổi và công suất | Theo cơ sở, tháng | Kế toán, tài chính |
| Vị trí khách hàng, nhu cầu, cam kết giao hàng | Theo khách hàng, nhóm hàng | OMS, CRM |
| Tồn kho và chính sách tồn kho an toàn | Theo mã hàng, địa điểm | WMS, ERP |
| Hợp đồng thuê, thuế, thuế quan theo địa điểm | Theo cơ sở | Hợp đồng, hồ sơ |
| Dự báo tăng trưởng theo vùng, kênh | Theo vùng, năm | APS, kế hoạch năm |

### Cách tính

- Tổng chi phí mạng lưới = Chi phí cố định + Chi phí xử lý hàng + Vận tải đầu vào + Vận tải đầu ra + Chi phí lưu giữ tồn kho + Thuế, thuế quan
- Độ phủ dịch vụ (%) = Sản lượng nhu cầu giao được trong thời gian mục tiêu / Tổng sản lượng nhu cầu × 100
- Tồn kho an toàn mới = Tồn kho an toàn hiện tại × √(Số điểm lưu kho mới / Số điểm lưu kho hiện tại)
- Thời gian hoàn vốn (năm) = Chi phí chuyển đổi một lần / Tiết kiệm ròng hằng năm

Dựng mô hình hiện trạng và đối chiếu với sổ kế toán trước khi xét phương án. Xây ít nhất ba kịch bản, so sánh chi phí năm, độ phủ dịch vụ, chi phí chuyển đổi và mức tập trung rủi ro, rồi thử độ nhạy theo giá nhiên liệu, tăng trưởng nhu cầu và chi phí lao động.

### Lưu ý khi phân tích

- **Quy tắc căn bậc hai** chỉ đúng khi nhu cầu giữa các điểm độc lập, cỡ tương đương, cùng mức phục vụ và thời gian đặt hàng. Nhu cầu tương quan dương làm lợi ích gộp kho giảm. Quy tắc áp dụng cho tồn kho an toàn, không cho tổng tồn kho.
- **Không đánh giá phương án** khi mô hình hiện trạng chưa khớp chi phí thực tế.
- **Đường tổng chi phí thường phẳng quanh điểm tối ưu**: vài cấu hình chênh nhau rất ít, nên chọn theo dịch vụ, rủi ro và độ dễ chuyển đổi.
- **Tiết kiệm dựa vào giảm tồn kho** chưa có thật cho tới khi tham số tồn kho an toàn được đổi.

### Định dạng kết quả đầu ra

Biểu đồ thanh chồng so sánh tổng chi phí theo thành phần giữa các phương án, kèm độ phủ dịch vụ. Bổ sung bản đồ cơ sở và luồng hàng, bảng so sánh kịch bản và biểu đồ độ nhạy.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Gộp còn hai trung tâm rẻ hơn 14 tỷ đồng nhưng độ phủ 24 giờ giảm 7 điểm"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): mạng lưới hiện tại gồm ba trung tâm phân phối có tổng chi phí 310 tỷ đồng mỗi năm, độ phủ giao trong 24 giờ đạt 86%. Phương án A gộp còn hai trung tâm: 296 tỷ, độ phủ 79%. Phương án B thêm trung tâm thứ tư: 326 tỷ, độ phủ 93%. Chi phí chuyển đổi của phương án A là 21 tỷ, hoàn vốn sau 1,5 năm.

Gộp kho làm chi phí cố định và chi phí lưu giữ tồn kho giảm (từ 45 xuống khoảng 37 tỷ, với giả định toàn bộ khoản này gắn với tồn kho an toàn nên giảm theo quy tắc căn bậc hai) nhưng vận tải đầu ra tăng 16 tỷ và 7 điểm độ phủ mất đi. Thêm kho thì ngược lại. Lựa chọn phụ thuộc cam kết với khách hàng: nếu kênh siêu thị và thương mại điện tử đòi giao trong 24 giờ, 14 tỷ tiết kiệm của phương án A có thể không bù được doanh thu mất.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, thiết kế mạng lưới thuộc quy trình Orchestrate và Plan, tác động tới chi phí, tốc độ đáp ứng và độ linh hoạt.[28]
- Khoảng 74,7% khối lượng hàng hóa tại Việt Nam đi bằng đường bộ,[1] nên chi phí vận tải đầu ra rất nhạy với khoảng cách và giá nhiên liệu khi gộp kho.
- Cụm cảng Cái Mép và cảng biển Hải Phòng xếp thứ 11 và 13 trong Chỉ số hiệu suất cảng container 2025,[13] là yếu tố cần tính khi đặt kho phục vụ xuất nhập khẩu.

### Kỹ thuật nâng cao

Thêm kịch bản thuế quan, tỷ giá và ràng buộc phát thải vào mô hình để ra tổng chi phí đến nơi thay vì chỉ chi phí logistics. Dựng bản sao số của mạng lưới để chạy lại nhanh khi nhu cầu hoặc chính sách thương mại thay đổi, kèm kịch bản chuyển một phần nguồn cung sang nước thứ hai.

### Hành động cải thiện chỉ số

1. Phân bổ lại khách hàng và nhóm hàng giữa các cơ sở hiện có trước khi mở hay đóng địa điểm.
2. Dùng kho thuê ngoài hoặc kho dùng chung để thử vùng mới trước khi đầu tư.
3. Căn ngày hết hạn hợp đồng thuê theo lộ trình mạng lưới.
4. Chạy lại mô hình 2-3 năm một lần hoặc khi nhu cầu, chính sách thương mại, cơ cấu chi phí thay đổi lớn.

## PT 05. Khả năng phục hồi và sẵn sàng ứng phó gián đoạn

Tên tiếng Anh: Supply Chain Resilience and Disruption Readiness Analysis

### Mục tiêu phân tích

Đánh giá chuỗi cung ứng chịu được và hồi phục sau gián đoạn tới đâu, tìm các điểm phụ thuộc đơn lẻ, và ước lượng doanh thu gặp rủi ro nếu mất một nhà cung cấp, một cơ sở hay một tuyến vận tải then chốt.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh sách nhà cung cấp theo linh kiện, địa điểm, số nguồn | Theo linh kiện, nhà cung cấp | SRM, ERP |
| Định mức nguyên vật liệu nối linh kiện với sản phẩm | Theo sản phẩm | ERP |
| Doanh thu và biên lợi nhuận theo sản phẩm | Theo sản phẩm, tháng | Kế toán, tài chính |
| Tồn kho trong kho và đang trên đường | Theo linh kiện, địa điểm | WMS, ERP |
| Thời gian phục hồi ước tính của từng nút | Theo nhà cung cấp, cơ sở | Khảo sát, hợp đồng |
| Gián đoạn đã xảy ra: phát hiện, xử lý, thiệt hại | Theo sự kiện | GRC, sổ rủi ro |

### Cách tính

- Tỷ lệ phụ thuộc một nguồn (%) = Số linh kiện trọng yếu chỉ có một nguồn đã phê duyệt / Tổng số linh kiện trọng yếu × 100
- Thời gian trụ vững gần đúng (tuần) = Tồn kho dùng được, gồm hàng đang về / Nhu cầu bình quân tuần
- Khoảng hở (tuần) = Thời gian phục hồi − Thời gian trụ vững
- Doanh thu gặp rủi ro = Khoảng hở (nếu dương) × Doanh thu bình quân tuần phụ thuộc vào nút

Thời gian phục hồi (TTR, Time to Recover) là thời gian để một nút khôi phục đầy đủ chức năng sau khi mất hoàn toàn. Thời gian trụ vững (TTS, Time to Survive) là thời gian dài nhất chuỗi còn đáp ứng được nhu cầu sau khi nút đó mất. Lập bản đồ nút, nối tới sản phẩm và doanh thu, mở rộng tới nhà cung cấp tầng hai cho linh kiện trọng yếu.

### Lưu ý khi phân tích

- **Công thức thời gian trụ vững ở trên là cận dưới gần đúng.** Trong phương pháp gốc, chỉ số này được tính bằng mô hình tối ưu có xét nguồn thay thế và phân bổ lại công suất.[32]
- **Hai nhà cung cấp cùng một vùng** hoặc cùng phụ thuộc một nhà cung cấp tầng hai không phải là đa dạng hóa thật.
- **Linh kiện có chi tiêu nhỏ** thường tạo rủi ro doanh thu lớn vì ít được chú ý.
- **Kế hoạch dự phòng chưa từng diễn tập** nên được chấm là "đang xây dựng", không phải "đã có".

### Định dạng kết quả đầu ra

Biểu đồ thanh nối hai điểm đặt thời gian phục hồi cạnh thời gian trụ vững cho từng nút; nút có thời gian phục hồi dài hơn là nút có khoảng hở. Kèm bảng doanh thu gặp rủi ro và danh sách biện pháp giảm thiểu có chi phí.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Hương liệu một nguồn và nhà máy phía Nam có khoảng hở lớn nhất"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): hương liệu chỉ có một nguồn, thời gian phục hồi 10 tuần, thời gian trụ vững 3 tuần, khoảng hở 7 tuần. Với 12 tỷ đồng doanh thu mỗi tuần phụ thuộc vào hương liệu này, doanh thu gặp rủi ro là 84 tỷ. Nhà máy phía Nam có khoảng hở 8 tuần và 35 tỷ doanh thu mỗi tuần, tức 280 tỷ. Trung tâm phân phối phía Bắc không có khoảng hở. Có 9 trong 42 linh kiện trọng yếu chỉ có một nguồn (21,4%).

Hương liệu có giá trị mua hằng năm nhỏ nhưng khoảng hở dương nghĩa là công ty sẽ mất doanh thu nếu nguồn này dừng. Với mặt hàng rẻ và khoảng hở ngắn, tồn kho đệm là biện pháp rẻ nhất; với nhà máy, cần phương án sản xuất thay thế ở nhà máy còn lại.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Orchestrate và đo thuộc tính độ linh hoạt (AG.1.1).[28] Phương pháp thời gian phục hồi và thời gian trụ vững do Simchi-Levi và cộng sự phát triển và áp dụng tại một hãng ô tô lớn.[32]
- Năm 2025, Trung Quốc chiếm khoảng 40,9% kim ngạch nhập khẩu của Việt Nam (tính toán của tác giả),[8] nên rủi ro tập trung theo quốc gia cần được đo riêng, bên cạnh rủi ro theo nhà cung cấp.
- Năm 2026, tàu phải đi vòng qua mũi Hảo Vọng do căng thẳng ở Trung Đông,[16] làm thời gian vận chuyển dài hơn và hàng đang trên đường trở thành một phần đáng kể của thời gian trụ vững.

### Kỹ thuật nâng cao

Lập bản đồ nhà cung cấp nhiều tầng bằng dữ liệu hải quan và khai báo của nhà cung cấp, rồi chạy mô phỏng mất từng nút để xếp hạng theo tác động tới lợi nhuận. Thêm giám sát cảnh báo sớm về sức khỏe tài chính nhà cung cấp, thời tiết và an ninh mạng.

### Hành động cải thiện chỉ số

1. Phê duyệt nguồn thay thế cho các linh kiện có doanh thu gặp rủi ro lớn nhất.
2. Giữ tồn kho đệm chiến lược ở nơi khoảng hở ngắn và mặt hàng rẻ.
3. Đưa cam kết phục hồi, giữ chỗ công suất và nghĩa vụ thông báo vào hợp đồng nhà cung cấp.
4. Diễn tập gián đoạn ít nhất mỗi năm một lần và cập nhật kế hoạch sau mỗi sự cố thật.

## PT 06. Năng lực và nhân tài chuỗi cung ứng

Tên tiếng Anh: Supply Chain Workforce Capability and Talent Analysis

### Mục tiêu phân tích

Đánh giá tổ chức chuỗi cung ứng có đủ người, đủ kỹ năng và đủ người kế nhiệm để thực hiện chiến lược hay không, và nhận diện rủi ro mất người ở các vị trí then chốt.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Sơ đồ tổ chức, mô tả vai trò | Theo vị trí | HRM, hồ sơ |
| Biên chế, vị trí trống, thâm niên, nghỉ việc | Theo vị trí, địa điểm, tháng | HRM, nhân sự |
| Hồ sơ đào tạo và đánh giá kỹ năng | Theo người, kỹ năng | HRM, đào tạo |
| Khối lượng công việc: đơn mua mỗi người, mã hàng mỗi chuyên viên | Theo nhóm, tháng | ERP |
| Kế hoạch kế nhiệm cho vị trí then chốt | Theo vị trí | HRM, hồ sơ |

### Cách tính

- Tỷ lệ nghỉ việc năm (%) = Số người nghỉ trong 12 tháng / Số lao động bình quân × 100
- Chỉ số hụt kỹ năng (%) = Tổng (Mức yêu cầu − Mức hiện tại) của các kỹ năng chưa đạt / Tổng mức yêu cầu × 100
- Thời gian tuyển đủ bình quân (ngày) = Tổng số ngày để trống của các vị trí đã tuyển / Số vị trí đã tuyển
- Độ phủ kế nhiệm (%) = Số vị trí then chốt có ít nhất một người sẵn sàng thay / Tổng số vị trí then chốt × 100

Liệt kê vai trò và đánh dấu vị trí then chốt (trống là ảnh hưởng nhanh tới dịch vụ, chi phí hoặc tuân thủ). Lập ma trận kỹ năng, chấm mức yêu cầu và mức hiện tại theo thang 1-4. Tách nghỉ việc đáng tiếc với không đáng tiếc, rồi đặt dữ liệu nhân sự cạnh tỷ lệ lỗi, năng suất và tai nạn của cùng nhóm.

### Lưu ý khi phân tích

- **Tỷ lệ nghỉ việc tính theo nhóm nhỏ** dao động mạnh; dùng số 12 tháng cuốn chiếu.
- **Lao động thời vụ và thuê ngoài** chiếm tỷ trọng lớn ở kho; cần tính riêng, nếu không tỷ lệ nghỉ việc bị méo.
- **Điểm kỹ năng tự đánh giá** thường cao hơn thực tế; nên có quản lý hoặc bài kiểm tra xác nhận.
- **Khối lượng công việc** phải điều chỉnh theo độ phức tạp trước khi so giữa các nhóm.

### Định dạng kết quả đầu ra

Bản đồ nhiệt theo bộ phận và bốn chỉ tiêu nhân sự, ô đỏ nhạt khi ngoài ngưỡng. Kèm ma trận rủi ro vị trí then chốt theo tác động và khả năng trống.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Kho mất người nhanh nhất, hoạch định hụt kỹ năng nhiều nhất"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): bộ phận kho có tỷ lệ nghỉ việc 31% mỗi năm và chỉ 40% vị trí then chốt có người kế nhiệm; bộ phận hoạch định nghỉ việc thấp (9%) nhưng chỉ số hụt kỹ năng 28% và mất 52 ngày để tuyển đủ. Toàn khối có 13 trong 24 vị trí then chốt có người kế nhiệm (54%).

Hai bộ phận có hai vấn đề khác nhau. Kho mất người nhanh, phần lớn trong năm đầu, thường do tuyển dụng và hội nhập. Hoạch định giữ được người nhưng hụt kỹ năng phân tích và hệ thống, điều này thường giải thích vì sao phần mềm hoạch định bị dùng dưới khả năng. Vị trí then chốt không có người kế nhiệm là rủi ro vận hành, cần có mặt trong sổ rủi ro (PT 07).

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Orchestrate; nhóm chỉ số xã hội của SCOR DS gồm đào tạo, mức lương và đa dạng, hòa nhập.[28]
- Việt Nam có hơn 34.000 doanh nghiệp logistics,[5] cạnh tranh trên cùng một nguồn nhân lực kho, vận tải và hoạch định.
- Chưa có số liệu công khai, cập nhật về tỷ lệ nghỉ việc theo vị trí chuỗi cung ứng tại Việt Nam.

### Kỹ thuật nâng cao

Dùng phân tích sống sót để ước lượng xác suất nghỉ việc theo thâm niên, ca làm và người quản lý, từ đó can thiệp trước mốc rủi ro cao. Bổ sung năng lực làm việc với dữ liệu và AI vào khung kỹ năng của chuyên viên hoạch định, mua hàng.

### Hành động cải thiện chỉ số

1. Làm rõ quyền quyết định cho các quy trình liên phòng ban như S&OP và phê duyệt nhà cung cấp mới.
2. Xây lộ trình học theo vai trò và chứng nhận nhân viên cho các công việc trọng yếu.
3. Đào tạo chéo để bù vắng mặt, mùa cao điểm và giảm phụ thuộc vào cá nhân.
4. Rà soát lương vị trí then chốt so với thị trường địa phương và phỏng vấn giữ chân ở nhóm rủi ro cao.

## PT 07. Quản trị rủi ro và tuân thủ

Tên tiếng Anh: Supply Chain Risk Management and Compliance Analysis

### Mục tiêu phân tích

Đánh giá rủi ro chuỗi cung ứng có được nhận diện, có người chịu trách nhiệm và được giảm thiểu hay không, và doanh nghiệp có đáp ứng các nghĩa vụ về thương mại, môi trường, an toàn, sản phẩm và hợp đồng với bằng chứng còn hiệu lực hay không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Sổ rủi ro, đánh giá, kế hoạch giảm thiểu | Theo rủi ro | GRC, sổ rủi ro |
| Danh mục quy định, tiêu chuẩn, yêu cầu khách hàng | Theo nước, sản phẩm | Pháp chế, tuân thủ |
| Kết quả kiểm toán, đánh giá bên thứ ba | Theo đợt, phát hiện | GRC, kiểm toán nội bộ |
| Vi phạm, tiền phạt, lô hàng bị giữ | Theo sự kiện | Hải quan, hồ sơ |
| Chứng nhận của nhà cung cấp và ngày hết hạn | Theo nhà cung cấp | SRM |

### Cách tính

- Điểm rủi ro = Khả năng xảy ra × Mức tác động (mỗi yếu tố chấm 1-5, trước và sau kiểm soát)
- Tỷ lệ tuân thủ có bằng chứng (%) = Số nghĩa vụ đáp ứng với bằng chứng còn hiệu lực / Số nghĩa vụ áp dụng × 100
- Hiệu lực kiểm soát (%) = Số kiểm soát vận hành đúng thiết kế / Số kiểm soát được thử × 100
- Tỷ lệ đóng phát hiện đúng hạn (%) = Số phát hiện đóng đúng hạn / Số phát hiện đến hạn × 100

Lập sổ nghĩa vụ: mỗi yêu cầu ghi quy trình chịu tác động, người phụ trách và bằng chứng cần có. Kiểm tra sổ rủi ro có phủ đủ rủi ro cung, cầu, vận hành, tài chính, an ninh mạng, pháp lý và địa chính trị không, rồi chọn mẫu kiểm soát để xác minh chúng đã thực sự vận hành.

### Lưu ý khi phân tích

- **Điểm rủi ro là thang thứ bậc**: phép nhân chỉ dùng để xếp hạng, không phải đại lượng tiền tệ.
- **Tỷ lệ tuân thủ không có bằng chứng** phải ghi là "chưa biết", không ghi là "đạt".
- **Rất ít sự cố được ghi nhận** có thể là dấu hiệu báo cáo thiếu; đối chiếu với phát hiện kiểm toán và khiếu nại.
- **Phát hiện lặp lại** cho thấy hành động khắc phục chỉ xử lý triệu chứng.

### Định dạng kết quả đầu ra

Biểu đồ thanh ngang có đường mục tiêu cho tỷ lệ tuân thủ có bằng chứng theo lĩnh vực. Kèm bản đồ nhiệt rủi ro trước và sau kiểm soát, sổ nghĩa vụ có trạng thái và xu hướng đóng phát hiện.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Hải quan và điều khoản khách hàng chưa đạt 90% nghĩa vụ có bằng chứng"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): tỷ lệ tuân thủ có bằng chứng đạt 96% ở an toàn thực phẩm nhưng chỉ 78% ở hải quan, xuất xứ và 72% ở điều khoản của khách hàng. Rủi ro gián đoạn nguồn hương liệu có điểm 15 trước kiểm soát (khả năng 3, tác động 5) và 9 sau kiểm soát. Trong 32 kiểm soát được thử, 25 vận hành đúng thiết kế (78%); tỷ lệ đóng phát hiện đúng hạn là 58%.

Hai lĩnh vực yếu nhất là hai lĩnh vực gắn trực tiếp với doanh thu xuất khẩu và kênh siêu thị. Điểm rủi ro sau kiểm soát còn cao mà không có người phụ trách là lỗi quản trị chứ không chỉ là rủi ro. Sổ rủi ro chỉ được cập nhật trước mỗi đợt kiểm toán cho thấy cách làm bị động.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, quản trị rủi ro và tuân thủ thuộc quy trình Orchestrate.[28]
- Sổ nghĩa vụ của doanh nghiệp xuất khẩu sang EU cần cập nhật: gói Omnibus I nâng ngưỡng áp dụng nghĩa vụ báo cáo bền vững và thẩm định chuỗi cung ứng;[39] quy định chống phá rừng áp dụng từ 30/12/2026 với doanh nghiệp lớn và vừa.[52]
- Trong nước: Nghị định 119/2025/NĐ-CP về kiểm kê khí nhà kính có hiệu lực từ 1/8/2025;[41] Nghị định 417/2026/NĐ-CP về hải quan với hàng xuất nhập khẩu qua thương mại điện tử ban hành ngày 20/11/2026.[7]
- Hoa Kỳ áp thuế bổ sung 12,5% với phần lớn hàng Việt Nam từ ngày 24/7/2026,[48] và đang xem xét mức tối đa 35% trong một vụ điều tra khác;[49] bằng chứng xuất xứ vì vậy có giá trị trực tiếp bằng tiền (PT 33).

### Kỹ thuật nâng cao

Tự động theo dõi ngày hết hạn chứng nhận, giấy phép và hồ sơ nhà cung cấp, kèm cảnh báo. Dùng mô hình ngôn ngữ để đọc văn bản quy định mới, đối chiếu với sổ nghĩa vụ và đề xuất nghĩa vụ cần thêm, với người phụ trách pháp chế duyệt trước khi cập nhật.

### Hành động cải thiện chỉ số

1. Gán người phụ trách, hạn và nhịp rà soát cho từng rủi ro và nghĩa vụ trọng yếu.
2. Đưa rà soát rủi ro vào S&OP, quyết định tìm nguồn và quyết định đầu tư thay vì làm riêng.
3. Yêu cầu phân tích nguyên nhân gốc cho mọi phát hiện lặp lại.
4. Lên lịch kiểm toán nội bộ theo mức rủi ro thay vì theo vòng cố định.

## PT 08. Hiệu quả chương trình cải tiến liên tục

Tên tiếng Anh: Continuous Improvement Program Effectiveness Analysis

### Mục tiêu phân tích

Đánh giá chuỗi cung ứng có một hệ thống vận hành được để tìm, triển khai và duy trì cải tiến hay không, và các dự án đã hoàn thành có mang lại lợi ích đo được về tài chính và vận hành không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục dự án cải tiến 24 tháng: mục tiêu, chi phí, trạng thái | Theo dự án | Hồ sơ, bảng tính nội bộ |
| Lợi ích kế hoạch và lợi ích đã xác nhận | Theo dự án, năm | Kế toán, tài chính |
| Chỉ số trước, ngay sau và 6-12 tháng sau dự án | Theo dự án, tháng | ERP, WMS |
| Ý tưởng của nhân viên: gửi, chấp nhận, triển khai | Theo ý tưởng | Hồ sơ, bảng tính nội bộ |

### Cách tính

- Tỷ lệ hiện thực hóa lợi ích (%) = Lợi ích năm đã được tài chính xác nhận / Lợi ích năm theo kế hoạch × 100
- Tỷ lệ duy trì (%) = Mức cải thiện còn lại sau 6-12 tháng / Mức cải thiện lúc hoàn thành × 100
- Tỷ lệ hoàn thành đúng hạn (%) = Số dự án hoàn thành đúng hạn / Số dự án đến hạn × 100
- Tỷ lệ triển khai ý tưởng (%) = Số ý tưởng được triển khai / Số ý tưởng được gửi × 100

Lập danh mục dự án, phân loại theo ưu tiên hoặc chỉ số mà dự án hỗ trợ, rồi so lợi ích đã xác nhận với hồ sơ ban đầu.

### Lưu ý khi phân tích

- **Chỉ tính lợi ích được tài chính xác nhận** trên đường cơ sở đã khóa từ đầu, tách phần giảm chi phí thật khỏi phần tránh tăng chi phí.
- **Tách tác động của sản lượng**: chi phí giảm vì sản lượng giảm không phải là cải tiến; thành công chỉ ở một địa điểm thường còn phụ thuộc cá nhân.

### Định dạng kết quả đầu ra

Biểu đồ thác nước đi từ lợi ích kế hoạch tới lợi ích đã xác nhận và lợi ích còn duy trì. Kèm bảng danh mục dự án và bảng tham gia, triển khai ý tưởng theo địa điểm.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Chỉ 18 trong 42 tỷ đồng lợi ích kế hoạch còn duy trì sau 12 tháng"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): danh mục dự án có lợi ích kế hoạch 42 tỷ đồng mỗi năm. Trừ 9 tỷ thuộc dự án chưa triển khai và 8 tỷ tài chính không xác nhận, còn 25 tỷ (tỷ lệ hiện thực hóa khoảng 60%). Sau 12 tháng, 7 tỷ mất dần, còn 18 tỷ được duy trì (72%). Có 16 trong 25 dự án hoàn thành đúng hạn; 48 trong 220 ý tưởng được triển khai (khoảng 22%).

Tỷ lệ hoàn thành khá nhưng tỷ lệ duy trì thấp cho thấy cách làm mới chưa được đưa vào quy trình chuẩn và không ai theo dõi sau khi đóng dự án. Tỷ lệ triển khai ý tưởng thấp làm nhân viên ngừng đóng góp.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, cải tiến liên tục thuộc quy trình Orchestrate; kết quả nên được đo trên chính các chỉ số cấp 1 về độ tin cậy, chi phí và tài sản.[28]
- Chưa có số liệu công khai về tỷ lệ hiện thực hóa lợi ích của chương trình cải tiến tại doanh nghiệp Việt Nam.

### Kỹ thuật nâng cao

Đo tác động bằng so sánh có nhóm đối chứng (địa điểm hoặc tuyến chưa áp dụng) và đặt cảnh báo tự động khi chỉ số của dự án đã đóng quay về gần đường cơ sở.

### Hành động cải thiện chỉ số

1. Chọn ít dự án hơn, mỗi dự án gắn với một chỉ số ưu tiên, một người chịu trách nhiệm và đường cơ sở đã thống nhất với tài chính.
2. Coi cập nhật quy trình chuẩn và đào tạo là điều kiện để đóng dự án; kiểm tra lại sau 6 và 12 tháng.
3. Phản hồi mọi ý tưởng của nhân viên trong thời hạn cố định và nhân rộng giải pháp đã chứng minh.
