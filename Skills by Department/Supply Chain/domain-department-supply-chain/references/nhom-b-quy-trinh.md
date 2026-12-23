# Nhóm B: Quản lý quy trình

Câu hỏi của nhóm: Từ lúc khách đặt hàng tới lúc hàng được nhận, trả lại hay khiếu nại, quy trình nào đang làm chậm, làm sai và làm tốn tiền?

Tìm nhanh bằng `grep -n "^## PT"` rồi chỉ đọc đúng phân tích cần. Số trong ngoặc vuông [n] tra ở `nguon.md`. Mọi con số của "Công ty Tiêu dùng Minh Họa" là số giả định, không dùng làm mốc so sánh.

**Mục lục**

- PT 09. Hiệu quả và độ chính xác xử lý đơn hàng
- PT 10. Hiệu quả quy trình tìm nguồn cung ứng
- PT 11. Hiệu suất đáp ứng đơn hàng
- PT 12. Hàng trả về và logistics ngược
- PT 13. Hiệu quả kiểm soát chất lượng

## Tổng quan nhóm Quản lý quy trình

Năm phân tích trong nhóm này đi theo đường đi của một đơn hàng: được nhận và xử lý thế nào, nguồn hàng được chọn ra sao, đơn có được giao hoàn hảo không, hàng trả về được xử lý ra sao và chất lượng được kiểm soát ở đâu. Theo SCOR DS, nhóm này trải trên các quy trình Order, Source, Fulfill, Return và Transform, và chỉ số trung tâm là tỷ lệ đơn hàng hoàn hảo.

## Cây chỉ số nhóm B: Quản lý quy trình

```
Đơn hàng hoàn hảo (PT 11)
= Tổng đơn đã giao (PT 09)
− Đơn có ít nhất một lỗi (loại trùng trước khi cộng)
    + Trễ hạn (PT 09, nhóm E)
    + Thiếu hàng (PT 10, 23)
    + Hư hỏng, lỗi (PT 13)
    + Sai chứng từ (PT 09)
Yếu tố bao quanh: Hàng trả về (PT 12), Chi phí chất lượng (PT 13), Chi phí xử lý đơn (PT 09)
```

### Đọc cây chỉ số này thế nào

Gốc của cây là **số đơn hàng hoàn hảo**, bằng tổng số đơn đã giao trừ đi số đơn có ít nhất một lỗi. Một đơn có lỗi khi trễ so với ngày cam kết, thiếu số lượng, hàng hư hỏng hoặc không đạt chất lượng, hoặc sai chứng từ. Bốn loại lỗi được cộng lại sau khi loại trùng, vì một đơn có thể vừa trễ vừa thiếu. Mỗi nhánh dẫn tới phân tích tìm nguyên nhân: xử lý đơn (PT 09), nguồn cung và tồn kho (PT 10, PT 23), chất lượng (PT 13). Ba yếu tố bao quanh, hàng trả về, chi phí chất lượng và chi phí xử lý đơn, là hệ quả tài chính của các lỗi này.

**Ví dụ truy vết (minh họa).** Tỷ lệ đơn hàng hoàn hảo của Công ty Tiêu dùng Minh Họa giảm từ 87,0% xuống 84,1% trên 10.000 đơn mỗi tháng, tức số đơn có lỗi tăng từ 1.300 lên 1.590. Đi xuống cây, trong 290 đơn lỗi tăng thêm có 210 đơn thiếu hàng, 60 đơn trễ hạn và 20 đơn hư hỏng; lỗi chứng từ không đổi. Tách tiếp nhánh thiếu hàng theo mã hàng, hơn một nửa thuộc nhóm hàng dùng chung một loại hương liệu bị giao trễ. Kết luận: việc cần làm nằm ở nguồn cung và tồn kho an toàn của nguyên liệu (PT 10, PT 23), không nằm ở khâu soạn hàng.

## PT 09. Hiệu quả và độ chính xác xử lý đơn hàng

Tên tiếng Anh: Order Process Efficiency and Accuracy Analysis

### Mục tiêu phân tích

Đo đơn hàng được tiếp nhận, xác nhận và chuyển xuống kho nhanh, đúng và rẻ tới đâu, và tìm các bước thủ công, các lỗi làm đơn bị giữ lại hoặc khiến khách phàn nàn.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Đơn hàng với mốc thời gian: nhận, nhập, duyệt tín dụng, xác nhận, soạn, giao, xuất hóa đơn | Theo đơn, dòng hàng | OMS, ERP |
| Lỗi nhập đơn, thay đổi, hủy đơn, hóa đơn điều chỉnh | Theo đơn, loại lỗi | OMS, ERP |
| Sản lượng đơn theo kênh: điện tử, sàn, email, điện thoại | Theo kênh, ngày | OMS, thương mại điện tử |
| Đơn bị giữ và lý do | Theo đơn, lý do | ERP, kế toán |
| Nhân sự và chi phí bộ phận xử lý đơn | Theo tháng | Kế toán, nhân sự |
| Cuộc gọi hỏi tình trạng đơn | Theo cuộc gọi | CRM |

### Cách tính

- Thời gian chu kỳ đơn hàng = Thời điểm khách nhận hàng − Thời điểm nhận đơn
- Tỷ lệ đơn không chạm (%) = Số đơn được xử lý không cần can thiệp thủ công / Tổng số đơn × 100
- Tỷ lệ lỗi nhập đơn (%) = Số đơn có ít nhất một lỗi nhập / Tổng số đơn đã nhập × 100
- Chi phí mỗi đơn = Tổng chi phí xử lý đơn hàng / Số đơn đã xử lý

Vẽ quy trình từ nhận đơn tới chuyển xuống kho, đánh dấu chỗ nhập lại dữ liệu và chỗ chờ. Tách thời gian chu kỳ theo từng chặng, báo cáo trung vị và phân vị thứ 90 vì số trung bình che mất những đơn trễ mà khách nhớ lâu. Phân loại đơn bị giữ theo nguyên nhân và đo số ngày mỗi nguyên nhân cộng thêm.

### Lưu ý khi phân tích

- **Định nghĩa đơn vị đếm**: đơn hay dòng hàng. Tỷ lệ lỗi theo đơn luôn cao hơn theo dòng.
- **Múi giờ và giờ chốt đơn**: đơn nhận sau giờ chốt nên tính từ ngày làm việc kế tiếp, và phải ghi rõ quy ước này.
- **Đơn sửa nhiều lần** có nhiều mốc thời gian; thống nhất dùng mốc nhận đơn đầu tiên.
- **So sánh tuần cao điểm với tuần thường** để biết quy trình có chịu được tăng tải không.

### Định dạng kết quả đầu ra

Biểu đồ Pareto các nguyên nhân làm đơn bị giữ. Kèm sơ đồ quy trình có thời gian và tỷ lệ lỗi ở từng bước, và bảng so sánh thời gian chu kỳ, tỷ lệ đơn không chạm, chi phí mỗi đơn theo kênh.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Sai lệch giá và hạn mức tín dụng gây ra 70% số đơn bị giữ"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): trong 10.000 đơn mỗi tháng có 1.000 đơn bị giữ (10%). Sai lệch giá gây ra 410 đơn và hạn mức tín dụng 290 đơn, cộng lại là 70%. Thời gian từ nhận đơn tới chuyển xuống kho có trung vị 2,1 ngày nhưng phân vị thứ 90 là 6,5 ngày. Tỷ lệ đơn không chạm là 46% dù 80% đơn đến qua kênh điện tử.

Trung vị chấp nhận được còn phân vị thứ 90 dài cho thấy đây là vấn đề xử lý ngoại lệ chứ không phải tốc độ chung. Tỷ lệ đơn không chạm thấp trong khi đơn điện tử nhiều thường chỉ về dữ liệu gốc giá, mã hàng hoặc khách hàng chưa sạch (PT 16). Lỗi tập trung ở một kênh hay một nhóm khách hàng thường sửa được tại nguồn.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Order; chỉ số cấp 1 tương ứng là thời gian chu kỳ đáp ứng đơn hàng (RS.1.1), tính từ lúc nhận đơn tới lúc khách nhận hàng.[28]
- Thương mại điện tử Việt Nam đạt khoảng 31 tỷ USD năm 2025, tăng 25,5%,[18] làm số đơn nhỏ tăng nhanh hơn doanh thu và đẩy chi phí mỗi đơn thành chỉ số cần theo dõi riêng theo kênh.
- Chưa có số liệu công khai về tỷ lệ đơn không chạm hay chi phí mỗi đơn tại doanh nghiệp Việt Nam.

### Kỹ thuật nâng cao

Dùng khai phá quy trình trên nhật ký sự kiện của hệ thống đơn hàng để dựng lại đường đi thực tế của từng đơn và tìm các vòng lặp sửa đơn. Dùng mô hình ngôn ngữ để đọc đơn gửi qua email hoặc tệp đính kèm thành đơn có cấu trúc, với bước kiểm tra tự động trước khi ghi nhận.

### Hành động cải thiện chỉ số

1. Chuyển khách hàng có sản lượng lớn sang trao đổi dữ liệu điện tử, cổng đặt hàng hoặc tiếp nhận đơn tự động.
2. Sửa dữ liệu gốc gây ra nhiều ngoại lệ về giá và mã hàng nhất, giao người chịu trách nhiệm.
3. Đặt quy tắc tự động giải phóng đơn với sai lệch giá và tín dụng nhỏ, rủi ro thấp.
4. Cho khách tự xem tình trạng đơn và gửi thông báo chủ động khi xác nhận, giao hàng hoặc chậm trễ.

## PT 10. Hiệu quả quy trình tìm nguồn cung ứng

Tên tiếng Anh: Sourcing Process Effectiveness Analysis

### Mục tiêu phân tích

Đánh giá các quyết định tìm nguồn có được lập kế hoạch, dựa trên hiểu biết thị trường, thống nhất với bộ phận sử dụng và thực hiện theo một quy trình nhất quán tạo ra giá trị đo được hay không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Chi tiêu 12 tháng theo nhóm hàng, nhà cung cấp, đơn vị | Theo dòng đơn mua | ERP |
| Chiến lược nhóm hàng và lịch tìm nguồn | Theo nhóm hàng | SRM, hồ sơ |
| Hồ sơ từng đợt tìm nguồn: ngày bắt đầu, ngày trao, số hồ sơ chào | Theo đợt | SRM, hồ sơ thầu |
| Tiết kiệm đàm phán và đường cơ sở | Theo hợp đồng | Mua hàng, tài chính |
| Giá thực trả sau khi trao hợp đồng | Theo dòng đơn mua | ERP |

### Cách tính

- Độ phủ tìm nguồn (%) = Chi tiêu được trao qua quy trình tìm nguồn chính thức / Tổng chi tiêu có thể tác động × 100
- Số hồ sơ chào đủ điều kiện bình quân = Tổng số hồ sơ chào đủ điều kiện / Số đợt tìm nguồn
- Thời gian chu kỳ tìm nguồn (ngày) = Tổng (Ngày trao − Ngày yêu cầu) / Số đợt tìm nguồn
- Tỷ lệ hiện thực hóa tiết kiệm (%) = Tiết kiệm xác nhận trên giá thực trả / Tiết kiệm đã đàm phán × 100

Làm sạch và phân loại chi tiêu, rồi đặt từng nhóm hàng lên ma trận hai trục: tác động tới lợi nhuận và rủi ro nguồn cung. Bốn ô của ma trận là thông thường, đòn bẩy, nút thắt và chiến lược; mỗi ô cần một cách tiếp cận riêng.

### Lưu ý khi phân tích

- **Chi tiêu có thể tác động** phải loại thuế, lương và các khoản không thể đàm phán; ghi rõ phạm vi.
- **Tiết kiệm** chỉ tính khi thấy trên giá thực trả của đơn mua, đã tách thay đổi sản lượng và cơ cấu.
- **Ít hồ sơ chào** có thể do đặc tả quá hẹp hoặc nghiên cứu thị trường chưa đủ, không hẳn do thị trường ít nhà cung cấp.
- **Điểm trên hai trục của ma trận** là đánh giá định tính; cần ghi tiêu chí chấm để lần sau chấm lại nhất quán.

### Định dạng kết quả đầu ra

Biểu đồ phân tán bốn ô đặt từng nhóm hàng theo rủi ro nguồn cung và tác động lợi nhuận. Kèm bảng các đợt tìm nguồn với thời gian chu kỳ, số hồ sơ chào và tiết kiệm đã hiện thực hóa.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Hương liệu và phụ tùng thuộc nhóm nút thắt, không hợp với đấu giá cạnh tranh"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): độ phủ tìm nguồn là 54%; mỗi đợt có bình quân 2,3 hồ sơ chào đủ điều kiện; thời gian chu kỳ 96 ngày. Tiết kiệm đàm phán 30 tỷ đồng, xác nhận trên giá thực trả 19 tỷ (63%). Trên ma trận, sữa bột thuộc ô chiến lược, bao bì giấy và vận tải thuộc ô đòn bẩy, hương liệu và phụ tùng thuộc ô nút thắt.

Gần một nửa chi tiêu đang được gia hạn theo thói quen, và đây thường là nguồn cơ hội lớn nhất. Khoảng cách giữa tiết kiệm đàm phán và tiết kiệm xác nhận chỉ về mua ngoài hợp đồng hoặc triển khai hợp đồng yếu (PT 18). Với nhóm nút thắt, đấu giá cạnh tranh có thể làm hại an ninh nguồn cung để đổi lấy khoản tiết kiệm nhỏ.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Source.[28] Ma trận hai trục tác động lợi nhuận và rủi ro nguồn cung là mô hình phân loại danh mục mua hàng kinh điển của Kraljic, được dùng trong các giáo trình mua hàng hiện hành.
- Trung Quốc chiếm khoảng 40,9% kim ngạch nhập khẩu của Việt Nam năm 2025 (tính toán của tác giả),[8] nên trục rủi ro nguồn cung cần có tiêu chí về tập trung theo quốc gia.
- Thuế bổ sung của Hoa Kỳ với hàng Việt Nam ở mức 12,5% từ ngày 24/7/2026,[48] cùng quy tắc xuất xứ của các hiệp định thương mại, khiến xuất xứ nguyên liệu trở thành một tiêu chí tìm nguồn (PT 33).

### Kỹ thuật nâng cao

Chấm hồ sơ chào theo tổng chi phí sở hữu (TCO, Total Cost of Ownership) gồm giá, vận tải, thuế quan, tồn kho và chi phí chất lượng, thay cho giá đơn vị. Dùng mô hình chi phí nên có để ước lượng giá hợp lý từ giá nguyên liệu, năng lượng và nhân công trước khi đàm phán.

### Hành động cải thiện chỉ số

1. Giao quản lý ngành hàng cho các nhóm chi tiêu lớn nhất và công bố lịch tìm nguồn 12-24 tháng.
2. Chuẩn hóa quy trình với biểu mẫu, cổng phê duyệt và mục tiêu thời gian theo giá trị, rủi ro.
3. Gộp nhu cầu giữa các bộ phận, địa điểm khi đặc tả tương tự.
4. Thống nhất định nghĩa tiết kiệm với tài chính và theo dõi hiện thực hóa sau khi trao hợp đồng.

## PT 11. Hiệu suất đáp ứng đơn hàng

Tên tiếng Anh: Order Fulfillment Performance Analysis

### Mục tiêu phân tích

Đo đơn hàng được soạn, đóng gói, vận chuyển và giao đúng cam kết tới đâu với chi phí bao nhiêu, và tìm nguyên nhân của các lần giao trễ, thiếu, sai hoặc hư hỏng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Ngày khách yêu cầu, ngày cam kết ban đầu, ngày xuất, ngày giao | Theo đơn, dòng hàng | OMS, TMS |
| Số lượng đặt, xuất, giao | Theo dòng hàng | ERP, WMS |
| Lỗi soạn, đóng gói, chứng từ; khiếu nại hư hỏng | Theo đơn, loại lỗi | WMS, CRM |
| Tồn kho khả dụng tại thời điểm đặt hàng | Theo mã hàng, địa điểm | WMS |
| Chi phí soạn, đóng gói, vận chuyển | Theo đơn, kênh | Kế toán, TMS |
| Cam kết dịch vụ trong hợp đồng, tiền phạt | Theo khách hàng | Hợp đồng, CRM |

### Cách tính

- Tỷ lệ đơn hàng hoàn hảo (%) = Số đơn đạt đồng thời đúng ngày cam kết, đủ số lượng, không hư hỏng, đúng chứng từ / Tổng số đơn đã giao × 100
- OTIF (%) = Số đơn giao đúng hạn và đủ hàng / Tổng số đơn đã giao × 100
- Tỷ lệ đáp ứng theo dòng (%) = Số dòng hàng xuất đủ ngay lần đầu / Tổng số dòng hàng × 100
- Chi phí đáp ứng mỗi đơn = (Soạn + Đóng gói + Vận chuyển + Chi phí chung) / Số đơn đã giao

OTIF (On Time In Full) là tỷ lệ giao đúng hạn, đủ hàng. Trước khi tính, thống nhất thế nào là đúng hạn (ngày nào, dung sai bao nhiêu) và thế nào là đủ (theo đơn, dòng hay đơn vị). Gắn bốn cờ đạt hoặc không đạt cho từng dòng hàng; một đơn hoàn hảo khi mọi dòng đều đạt cả bốn cờ. Gán cho mỗi đơn lỗi một nguyên nhân chính: tồn kho, kế hoạch, kho, nhà vận chuyển, khách hàng hoặc dữ liệu.

### Lưu ý khi phân tích

- **Không nhân bốn tỷ lệ thành phần với nhau.** Phép nhân chỉ đúng khi các loại lỗi độc lập; chuẩn SCOR DS yêu cầu đếm số đơn đạt mọi điều kiện.[29]
- **Đo theo ngày cam kết ban đầu**, đồng thời báo cáo thêm theo ngày khách yêu cầu; đo theo ngày cam kết đã sửa sẽ che dịch vụ kém.
- **Tỷ lệ đáp ứng có ba mức**: theo đơn vị, theo dòng và theo đơn. Ba con số khác nhau, phải ghi rõ đang dùng mức nào.
- **Khác biệt dịch vụ giữa các khách hàng** có thể là chủ đích; cần đối chiếu với giá trị khách hàng và hợp đồng.

### Định dạng kết quả đầu ra

Biểu đồ phễu cho thấy số đơn còn lại sau từng điều kiện. Kèm Pareto đơn lỗi theo nguyên nhân chính và bản đồ nhiệt dịch vụ theo khách hàng, địa điểm, nhóm hàng.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Chỉ 84 trong 100 đơn hoàn hảo dù từng thành phần đều từ 93% trở lên"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): trong 10.000 đơn đã giao, 9.300 đơn đúng ngày cam kết; 8.960 đơn vừa đúng hạn vừa đủ hàng (OTIF 89,6%); 8.410 đơn đạt cả bốn điều kiện (84,1%). Các tỷ lệ thành phần riêng lẻ là 93% đúng hạn, 95% đủ hàng, 96% không hư hỏng và 97% đúng chứng từ; nếu nhân lại sẽ ra 82,3%, thấp hơn con số đếm thực 1,8 điểm vì nhiều đơn mắc cùng lúc hai lỗi.

Từng thành phần đều trông ổn, nhưng cứ 100 đơn thì gần 16 đơn có ít nhất một lỗi. Tỷ lệ đáp ứng cao mà đúng hạn thấp thì nguyên nhân ở kho hoặc nhà vận chuyển; tỷ lệ đáp ứng thấp thì nguyên nhân ở kế hoạch hoặc tồn kho. Dịch vụ tốt đi kèm chi phí mỗi đơn tăng có thể là vận chuyển gấp đang che vấn đề hoạch định.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, đây là quy trình Fulfill; chỉ số cấp 1 là đơn hàng khách hàng hoàn hảo (RL.1.1), với bốn thành phần giao đủ, đúng ngày cam kết, chứng từ chính xác và tình trạng hoàn hảo.[29]
- Chưa có khảo sát công khai về tỷ lệ OTIF hay đơn hàng hoàn hảo của doanh nghiệp Việt Nam; mốc so sánh là cam kết trong hợp đồng và kỳ trước.
- Khoảng 74,7% khối lượng hàng đi đường bộ,[1] nên tắc đường, cấm tải theo giờ và thời gian chờ tại điểm giao là nguyên nhân trễ hạn cần có mã riêng khi phân loại.

### Kỹ thuật nâng cao

Dự báo xác suất trễ của từng đơn ngay khi xác nhận, dựa trên tồn kho, tuyến, nhà vận chuyển và ngày trong tuần, để can thiệp trước khi lỗi xảy ra. Ghép dữ liệu định vị chuyến xe để tách thời gian chờ tại điểm giao khỏi thời gian vận chuyển.

### Hành động cải thiện chỉ số

1. Họp liên phòng ban hằng tuần về đơn lỗi theo nguyên nhân chính.
2. Sửa tham số tồn kho của các mã hàng gây thiếu hàng nhiều nhất.
3. Thiết kế lại bước soạn, đóng gói, kiểm tra để chặn lỗi tại nguồn, ví dụ quét mã vạch xác nhận.
4. Phân biệt mức dịch vụ theo phân khúc khách hàng và nhóm hàng thay vì một cam kết chung.

## PT 12. Hàng trả về và logistics ngược

Tên tiếng Anh: Return Process and Reverse Logistics Analysis

### Mục tiêu phân tích

Đo khối lượng, nguyên nhân, chi phí và tốc độ xử lý hàng trả về, từ đó ngăn các lần trả về tránh được, cải thiện trải nghiệm khách hàng và thu hồi nhiều giá trị hơn từ hàng trả.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Hàng trả theo mã hàng, khách hàng, kênh, mã lý do, tình trạng | Theo dòng trả | OMS, WMS |
| Doanh số cùng sản phẩm, cùng kỳ bán gốc | Theo mã hàng, kênh, tháng | ERP |
| Mốc thời gian: yêu cầu trả, nhận, kiểm tra, hoàn tiền, nhập lại | Theo phiếu trả | WMS, kế toán |
| Chi phí: vận chuyển về, nhân công, đóng gói lại, xóa sổ | Theo tháng | Kế toán, TMS |
| Hướng xử lý: nhập lại, tân trang, thanh lý, tái chế, hủy | Theo dòng trả | WMS |

### Cách tính

- Tỷ lệ hàng trả (%) = Số đơn vị trả về / Số đơn vị đã bán của cùng kỳ bán gốc × 100
- Thời gian chu kỳ trả hàng (ngày) = Ngày hoàn tiền hoặc nhập lại − Ngày yêu cầu trả
- Chi phí mỗi lần trả = (Vận chuyển về + Xử lý + Kiểm tra + Tân trang + Giảm giá trị) / Số đơn vị trả về
- Tỷ lệ thu hồi giá trị (%) = Giá trị thu hồi được từ hàng trả / Giá trị gốc của hàng trả × 100

Gom lý do trả thành lỗi sản phẩm, giao sai, hư hỏng, giao trễ, khách đổi ý và lạm dụng chính sách. Kiểm tra một mẫu vì mã lý do thường không đáng tin. Xếp các cặp mã hàng và lý do theo tổng chi phí, tách phần ngăn được với phần không ngăn được.

### Lưu ý khi phân tích

- **Khớp hàng trả với kỳ bán gốc**, không khớp với doanh số của tháng nhận hàng trả.
- **Trả về do giao sai và hư hỏng là lỗi đáp ứng đơn**, nên tính chi phí cho quy trình gây ra lỗi.
- **Tỷ lệ trả thấp chưa chắc tốt**: có thể do chính sách quá chặt làm giảm doanh số.
- **Chi phí ẩn**: tồn kho bị khóa trong khu chờ kiểm tra và chiết khấu khi bán lại thường không nằm trong tài khoản chi phí trả hàng.

### Định dạng kết quả đầu ra

Biểu đồ Pareto chi phí hàng trả theo lý do. Kèm sơ đồ quy trình có thời gian từng chặng và bảng tỷ lệ trả, chi phí mỗi lần trả, tỷ lệ thu hồi theo kênh.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Hư hỏng khi vận chuyển và giao sai mã chiếm 65% chi phí hàng trả"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): tỷ lệ hàng trả là 2,8% theo đơn vị; tổng chi phí hàng trả 8,5 tỷ đồng mỗi năm. Hư hỏng khi vận chuyển chiếm 3,6 tỷ và giao sai mã hàng 1,9 tỷ, cộng lại là 65%. Thời gian chu kỳ trả hàng bình quân 19 ngày; tỷ lệ thu hồi giá trị 41%.

Hai nguyên nhân lớn nhất đều là lỗi của doanh nghiệp chứ không phải của khách, nên có thể ngăn được bằng đóng gói và kiểm tra khi soạn hàng. Thời gian nhập lại dài phá hủy giá trị với hàng có hạn dùng ngắn. Tỷ lệ thu hồi thấp trong khi nhiều hàng trả còn tốt cho thấy quyết định hướng xử lý chưa tốt.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, đây là quy trình Return; chỉ số cấp 1 là đơn hoàn trả hoàn hảo (RL.1.3).[28]
- Năm 2025, thị trường bưu chính Việt Nam đạt khoảng 4,1 tỷ bưu gửi, hơn 90% là hàng hóa;[50] dòng hàng trả của thương mại điện tử đi qua chính mạng lưới này.
- Chưa có số liệu chính thức về tỷ lệ hàng trả theo kênh tại Việt Nam.

### Kỹ thuật nâng cao

Đặt quy tắc hướng xử lý ngay tại thời điểm khách yêu cầu trả, dựa trên giá trị, hạn dùng và chi phí vận chuyển về, gồm cả hoàn tiền không thu hồi khi chi phí xử lý cao hơn giá trị hàng. Dùng ảnh khách gửi kèm để phân loại tình trạng tự động trước khi nhận hàng.

### Hành động cải thiện chỉ số

1. Sửa lỗi sản phẩm, bao bì hoặc nội dung mô tả đứng sau các lý do trả tốn kém nhất.
2. Cho khách tự tạo yêu cầu trả với mã lý do chuẩn và ảnh chụp.
3. Lập khu xử lý hàng trả riêng, có tiêu chuẩn kiểm tra và mục tiêu thời gian.
4. Gửi dữ liệu hàng trả hằng tháng cho chất lượng, sản phẩm và mua hàng.

## PT 13. Hiệu quả kiểm soát chất lượng

Tên tiếng Anh: Quality Control Performance Analysis

### Mục tiêu phân tích

Đánh giá tiêu chuẩn, kiểm tra và kiểm soát quy trình có ngăn được lỗi tới tay khách hàng hay không, và lượng hóa tổng chi phí chất lượng trong sản xuất và giao hàng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Kết quả kiểm tra, thử nghiệm | Theo sản phẩm, chuyền, ca, nhà cung cấp | QMS, kiểm nghiệm |
| Phế phẩm, làm lại, hạ cấp | Theo chuyền, ca | MES |
| Khiếu nại, hàng trả, bảo hành | Theo sản phẩm, lô | CRM, QMS |
| Số đo đặc tính chất lượng trọng yếu và giới hạn kỹ thuật | Theo mẫu, lô | QMS, kiểm nghiệm |
| Chi phí phòng ngừa, thẩm định, sai hỏng | Theo tháng | Kế toán, tài chính |

### Cách tính

- Tỷ lệ đạt lần đầu (%) = Số đơn vị đạt ngay lần đầu, không làm lại / Số đơn vị đưa vào công đoạn × 100
- Tỷ lệ đạt xuyên suốt (%) = Tích các tỷ lệ đạt lần đầu của mọi công đoạn × 100
- Cpk = Nhỏ nhất của ((Giới hạn trên − Trung bình) / (3 × Độ lệch chuẩn trong nhóm); (Trung bình − Giới hạn dưới) / (3 × Độ lệch chuẩn trong nhóm))
- Chi phí chất lượng = Phòng ngừa + Thẩm định + Sai hỏng bên trong + Sai hỏng bên ngoài

Lập bản đồ điểm kiểm tra: lỗi sinh ra ở đâu, bị phát hiện ở đâu và chỗ nào chưa có kiểm soát. Tính lỗi tới tay khách hàng và lỗi của nhà cung cấp theo phần triệu (số đơn vị lỗi chia số đơn vị giao hoặc nhận, nhân 1.000.000). Xếp loại lỗi theo chi phí và tác động tới khách hàng.

### Lưu ý khi phân tích

- **Cpk và Ppk là hai chỉ số khác nhau.** Cpk dùng độ lệch chuẩn trong nhóm mẫu, phản ánh năng lực ngắn hạn; Ppk dùng độ lệch chuẩn của toàn bộ dữ liệu, phản ánh hiệu suất dài hạn. Cả hai chỉ có nghĩa khi quy trình ổn định và dữ liệu gần phân phối chuẩn.[34]
- **Tỷ lệ đạt cuối cùng cao mà tỷ lệ đạt lần đầu thấp** nghĩa là làm lại đang che vấn đề và ngốn công suất.
- **Chi phí chất lượng kém** chỉ gồm hai khoản sai hỏng; muốn thấy đánh đổi phải nhìn cả bốn khoản.
- **Hệ thống đo** phải được kiểm tra trước; thiết bị đo sai làm mọi chỉ số năng lực vô nghĩa.

### Định dạng kết quả đầu ra

Biểu đồ thanh chồng chia chi phí chất lượng thành bốn khoản theo nhà máy. Kèm Pareto loại lỗi theo chi phí và biểu đồ kiểm soát cho các đặc tính trọng yếu.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Nhà máy phía Nam chi ít cho phòng ngừa nhưng trả nhiều hơn cho sai hỏng"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): nhà máy phía Nam chi 3 tỷ đồng cho phòng ngừa, 6 tỷ thẩm định, 14 tỷ sai hỏng bên trong và 9 tỷ sai hỏng bên ngoài, tổng 32 tỷ. Nhà máy phía Bắc lần lượt là 5, 7, 8 và 4 tỷ, tổng 24 tỷ. Ở chuyền chiết rót phía Nam, ba công đoạn có tỷ lệ đạt lần đầu 97%, 96% và 98%, nên tỷ lệ đạt xuyên suốt là 91,3% dù tỷ lệ đạt cuối cùng là 98,5%. Thể tích chiết có Cpk 1,12 và Ppk 0,96.

Nhà máy phía Nam chi ít hơn 2 tỷ cho phòng ngừa nhưng trả nhiều hơn 11 tỷ cho sai hỏng. Khoảng cách giữa 91,3% và 98,5% là phần sản lượng phải làm lại. Ppk dưới 1,0 trong khi Cpk trên 1,0 cho thấy quy trình đủ năng lực trong từng ca nhưng trôi dạt giữa các ca, thường do cài đặt máy hoặc nguyên liệu khác lô.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, kiểm soát chất lượng thuộc quy trình Transform và Source, đo thuộc tính độ tin cậy.[28]
- Theo sổ tay phê duyệt chi tiết sản xuất của Nhóm Hành động Công nghiệp Ô tô (AIAG): Ppk trên 1,67 là đạt cho nghiên cứu ban đầu, từ 1,33 đến 1,67 cần khách hàng chấp thuận; Cpk từ 1,33 trở lên là mức tối thiểu thường dùng cho sản xuất ổn định; dưới 1,0 là không đủ năng lực.[34] Yêu cầu riêng của từng khách hàng có thể chặt hơn.
- Chưa có số liệu công khai về chi phí chất lượng theo ngành tại Việt Nam.

### Kỹ thuật nâng cao

Dùng kiểm tra bằng thị giác máy tính tại chuyền để phát hiện lỗi ngay khi phát sinh thay vì lấy mẫu cuối chuyền. Nối dữ liệu lô nguyên liệu với kết quả chất lượng thành phẩm để tìm nhà cung cấp và lô gây biến động.

### Hành động cải thiện chỉ số

1. Chuyển kiểm soát về thượng nguồn, tới điểm lỗi được tạo ra.
2. Áp dụng chống sai lỗi và kiểm soát quy trình bằng thống kê cho các đặc tính trọng yếu.
3. Làm việc với nhà cung cấp gây nhiều lỗi nhất bằng hành động khắc phục chung và thỏa thuận chất lượng đầu vào.
4. Xem chi phí chất lượng hằng tháng với vận hành và tài chính, theo cả bốn khoản.
