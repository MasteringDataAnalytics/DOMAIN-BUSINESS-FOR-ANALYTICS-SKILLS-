# Nhóm F: Liên kết toàn chuỗi

Câu hỏi của nhóm: Khi nhìn chuỗi cung ứng như một dòng chảy từ nguyên liệu tới kệ hàng, tiền, thuế, dữ liệu và trách nhiệm đang mắc lại ở đâu?

Tìm nhanh bằng `grep -n "^## PT"` rồi chỉ đọc đúng phân tích cần. Số trong ngoặc vuông [n] tra ở `nguon.md`. Mọi con số của "Công ty Tiêu dùng Minh Họa" là số giả định, không dùng làm mốc so sánh.

**Mục lục**

- PT 28. Hoạch định cung ứng và nguyên vật liệu
- PT 29. Độ linh hoạt và hiệu ứng khuếch đại nhu cầu
- PT 30. Độ phức tạp của danh mục mã hàng
- PT 31. Vốn lưu động và lợi nhuận chuỗi cung ứng
- PT 32. Tổng chi phí đến nơi và logistics quốc tế
- PT 33. Tuân thủ thương mại và xuất xứ
- PT 34. Truy xuất nguồn gốc, hạn dùng và thu hồi
- PT 35. Giao hàng chặng cuối và thương mại điện tử
- PT 36. Cộng tác với đối tác và sẵn hàng trên kệ
- PT 37. Phát thải chuỗi giá trị và tuần hoàn

## Tổng quan nhóm Liên kết toàn chuỗi

Mười phân tích trong nhóm này do MDA bổ sung ngoài khung 27 phân tích gốc. Chúng nối các bộ phận với nhau và nối doanh nghiệp với bên ngoài: nguyên vật liệu có kịp cho sản xuất không, biến động nhu cầu bị khuếch đại ở đâu, danh mục mã hàng có quá rộng không, vốn sinh lời ra sao, hàng nhập và xuất gánh những khoản nào, lô hàng có truy được không, và chuỗi để lại bao nhiêu phát thải. Theo SCOR DS, nhóm này trải trên Orchestrate, Plan, Source và Fulfill.

## Cây chỉ số nhóm F: Liên kết toàn chuỗi

```
Lợi nhuận chuỗi cung ứng trên vốn lưu động (PT 31)
= Lợi nhuận chuỗi cung ứng
    + Doanh thu giữ được (PT 30, 36)
    − Giá vốn tới kho (PT 32, 33)
    − Phục vụ, chặng cuối (PT 27, 35)
÷ Vốn lưu động
    + Tồn kho (PT 28, 30)
    + Phải thu khách hàng (PT 31)
    − Phải trả nhà cung cấp (PT 31)
Yếu tố bao quanh: Độ linh hoạt (PT 29), Truy xuất, thu hồi (PT 34), Phát thải, tuần hoàn (PT 37)
```

### Đọc cây chỉ số này thế nào

Gốc của cây là **lợi nhuận chuỗi cung ứng trên vốn lưu động**, tức mỗi đồng vốn nằm trong hàng và công nợ tạo ra bao nhiêu lợi nhuận sau khi trừ giá vốn và chi phí chuỗi cung ứng (PT 31). Tử số bằng doanh thu giữ được nhờ có đúng hàng trên kệ (PT 30, 36), trừ giá vốn tính đến tận kho gồm cả cước quốc tế và thuế (PT 32, 33), trừ chi phí phục vụ và giao hàng (PT 27, 35). Mẫu số gồm tồn kho (PT 28, 30) cộng phải thu, trừ phải trả. Ba yếu tố bao quanh, độ linh hoạt, khả năng truy xuất và phát thải, quyết định doanh nghiệp có giữ được kết quả đó khi thị trường hoặc quy định thay đổi hay không.

**Ví dụ truy vết (minh họa).** Lợi nhuận chuỗi cung ứng trên vốn lưu động của Công ty Tiêu dùng Minh Họa giảm từ khoảng 165% xuống 146%, dù lợi nhuận sau chi phí chuỗi cung ứng tăng từ 796 lên 816 tỷ đồng. Đi xuống mẫu số, vốn lưu động tăng 74 tỷ, từ 483 lên 557 tỷ: tồn kho tăng 81 tỷ, phải thu tăng 32 tỷ, phải trả tăng 39 tỷ. Tách tiếp nhánh tồn kho, phần lớn mức tăng nằm ở nhóm hàng ăn liền và các mã hàng bán chậm. Kết luận: việc cần làm nằm ở danh mục mã hàng và kế hoạch nguyên vật liệu (PT 28, PT 30), không nằm ở kéo dài thêm ngày phải trả.

## PT 28. Hoạch định cung ứng và nguyên vật liệu

Tên tiếng Anh: Supply Planning and Material Availability Analysis

### Mục tiêu phân tích

Kiểm tra kế hoạch cung ứng có bảo đảm đủ mọi nguyên vật liệu trước ngày sản xuất hay không, tìm các vật tư hay làm lệnh sản xuất phải chờ, và phân biệt thiếu vì đặt muộn, vì tham số sai hay vì nhà cung cấp giao trễ.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Kế hoạch sản xuất đã chốt | Theo mã hàng, ngày | APS, MES |
| Định mức nguyên vật liệu và tỷ lệ hao hụt | Theo sản phẩm | ERP |
| Tồn kho nguyên vật liệu dùng được, đang giữ chờ kiểm | Theo vật tư, lô | WMS, ERP |
| Đơn mua đang mở và ngày hẹn giao | Theo dòng đơn mua | ERP, SRM |
| Thời gian đặt hàng, cỡ lô, số lượng đặt tối thiểu | Theo vật tư, nhà cung cấp | ERP |

### Cách tính

- Nhu cầu ròng = Nhu cầu gộp + Tồn kho an toàn − Tồn kho dùng được − Lượng đang về theo lịch
- Tỷ lệ lệnh đủ vật tư (%) = Số lệnh sản xuất đủ mọi vật tư trước ngày bắt đầu / Tổng số lệnh × 100
- Số ngày phủ = Tồn kho dùng được / Nhu cầu bình quân ngày theo kế hoạch
- Tỷ lệ cảnh báo đổi lịch (%) = Số đơn mở bị hệ thống đề nghị dời ngày / Tổng số đơn mở × 100

Nổ định mức nguyên vật liệu từ kế hoạch sản xuất ra nhu cầu từng vật tư theo ngày, trừ tồn kho và hàng đang về, rồi lùi lại một lần thời gian đặt hàng để biết ngày phải đặt. Với mỗi lệnh thiếu, ghi vật tư về sau cùng và nguyên nhân.

### Lưu ý khi phân tích

- **Một lệnh chỉ đủ khi mọi vật tư đều đủ**: 20 vật tư, mỗi vật tư sẵn sàng 99%, thì chỉ khoảng 82% lệnh đủ cả bộ nếu các vật tư độc lập nhau.
- **Tồn kho trên hệ thống không phải tồn kho dùng được**: phải trừ hàng chờ kiểm, hàng cận hạn và hàng đã giữ chỗ.
- **Cảnh báo đổi lịch quá nhiều** làm người lập kế hoạch bỏ qua tất cả; nguyên nhân thường là kế hoạch thay đổi liên tục trong giai đoạn đã chốt (PT 26).
- **Cỡ lô và số lượng đặt tối thiểu** biến nhu cầu ròng nhỏ thành tồn kho lớn; cần báo cáo riêng phần dư do cỡ lô.

### Định dạng kết quả đầu ra

Biểu đồ Pareto số lệnh sản xuất phải chờ theo vật tư gây thiếu. Kèm bảng số ngày phủ so với thời gian đặt hàng cho từng vật tư trọng yếu và danh sách đơn mua cần đẩy sớm.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Hương liệu và bao bì màng làm chờ hai phần ba số lệnh thiếu vật tư"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): trong 160 lệnh sản xuất của tháng, 128 lệnh đủ vật tư trước ngày bắt đầu (80%). Hương liệu làm chờ 14 lệnh và bao bì màng 7 lệnh, cộng lại là 66% số lệnh thiếu. Với hương liệu, nhu cầu gộp tháng tới là 12.000 kg, tồn kho an toàn 1.500 kg, đang có 4.200 kg và 3.000 kg đang về, nên nhu cầu ròng là 6.300 kg. Nhà cung cấp chỉ bán theo lô 5.000 kg, công ty phải đặt 10.000 kg và dư 3.700 kg.

Tồn kho hương liệu hiện phủ 10,5 ngày trong khi thời gian đặt hàng là 21 ngày: nếu lô đang về trễ, sản xuất sẽ dừng. Thiếu tập trung ở hai vật tư nghĩa là không cần tăng tồn kho cho cả kho nguyên liệu. Tỷ lệ cảnh báo đổi lịch 37% cho thấy vấn đề còn nằm ở kế hoạch sản xuất chưa ổn định.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Plan.[28] Logic nhu cầu gộp, nhu cầu ròng và lùi theo thời gian đặt hàng là phần nền của hoạch định nhu cầu vật tư (MRP, Material Requirements Planning) trong giáo trình quản trị vận hành.
- Nhập khẩu 11 tháng năm 2026 đạt 572,49 tỷ USD, tăng 39,5%;[7] với nguyên liệu nhập, thời gian đặt hàng phải gồm cả vận chuyển quốc tế và thông quan.
- Chưa có số liệu công khai về tỷ lệ lệnh sản xuất đủ vật tư tại doanh nghiệp Việt Nam.

### Kỹ thuật nâng cao

Đặt đệm tồn kho tại vài điểm được chọn trong định mức nguyên vật liệu và bổ sung theo nhu cầu thực, thay vì tính lại nhu cầu cho mọi vật tư theo dự báo; cách làm này gọi là hoạch định vật tư theo nhu cầu. Mô phỏng ngày thiếu của từng lệnh dựa trên phân phối thời gian giao thực tế thay cho một ngày hẹn cố định.

### Hành động cải thiện chỉ số

1. Kiểm tra đủ vật tư 1-2 tuần trước khi chốt lịch và chỉ phát hành lệnh đã đủ.
2. Cập nhật thời gian đặt hàng và số lượng đặt tối thiểu theo dữ liệu nhận hàng thực tế.
3. Phê duyệt vật tư thay thế cho các vật tư gây chờ nhiều nhất.
4. Thỏa thuận cỡ lô nhỏ hơn hoặc giữ hàng tại nhà cung cấp cho vật tư giá trị cao.

## PT 29. Độ linh hoạt và hiệu ứng khuếch đại nhu cầu

Tên tiếng Anh: Supply Chain Agility and Bullwhip Effect Analysis

### Mục tiêu phân tích

Đo biến động nhu cầu bị khuếch đại bao nhiêu khi đi ngược từ điểm bán về nhà máy và nhà cung cấp, chỉ ra tầng nào khuếch đại nhiều nhất, và xác định chuỗi có thể tăng hoặc giảm sản lượng nhanh tới đâu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Số bán ra cho người tiêu dùng | Theo mã hàng, điểm bán, tuần | Dữ liệu bán lẻ của khách hàng, OMS |
| Đơn đặt của nhà bán lẻ và nhà phân phối | Theo mã hàng, khách hàng, tuần | OMS, ERP |
| Lệnh sản xuất và đơn mua nguyên liệu | Theo mã hàng, tuần | APS, ERP |
| Lịch khuyến mãi, chốt doanh số, thay đổi giá | Theo tuần | CRM, bán hàng |
| Công suất có thể tăng thêm và thời gian cần | Theo công đoạn, nhà cung cấp | MES, SRM |

### Cách tính

- Tỷ số khuếch đại = Phương sai của lượng đặt lên tầng trên / Phương sai của nhu cầu tầng dưới
- Tỷ số khuếch đại chuẩn hóa = (Hệ số biến thiên của lượng đặt / Hệ số biến thiên của nhu cầu)²
- Khả năng tăng của một khâu (%) = Sản lượng tăng thêm khâu đó đạt và giữ được trong 30 ngày / Sản lượng hiện tại × 100
- Khả năng tăng của cả chuỗi (%) = Nhỏ nhất trong khả năng tăng của các khâu

Hệ số biến thiên bằng độ lệch chuẩn chia cho bình quân. Đưa mọi tầng về cùng mã hàng, cùng đơn vị và cùng kỳ tuần, tính hệ số biến thiên của từng tầng rồi so tầng trên với tầng dưới. Tỷ số lớn hơn 1 là có khuếch đại; nhân tỷ số chuẩn hóa của các tầng ra mức khuếch đại toàn chuỗi.

### Lưu ý khi phân tích

- **Bỏ xu hướng và mùa vụ trước khi tính**, nếu không Tết và khuyến mãi sẽ bị tính thành khuếch đại.
- **Gộp theo tháng che mất hiện tượng**: khuếch đại thường thấy rõ ở mức tuần và mức mã hàng.
- **Tỷ số dưới 1** không phải lúc nào cũng tốt; có thể do sản xuất được san đều bằng tồn kho lớn.
- **Khả năng tăng tính riêng từng khâu** dễ gây lạc quan; cả chuỗi chỉ nhanh bằng khâu chậm nhất.

### Định dạng kết quả đầu ra

Biểu đồ cột hệ số biến thiên theo từng tầng, từ điểm bán tới đơn mua nguyên liệu. Kèm bảng khả năng tăng và giảm sản lượng theo khâu và lịch các đợt khuyến mãi, chốt doanh số.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Càng xa người mua, đơn đặt hàng càng biến động mạnh"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): hệ số biến thiên theo tuần của một nhóm hàng là 0,12 ở điểm bán, 0,16 ở đơn của nhà bán lẻ, 0,21 ở đơn của nhà phân phối, 0,24 ở lệnh sản xuất và 0,30 ở đơn mua nguyên liệu. Tỷ số khuếch đại chuẩn hóa toàn chuỗi là 6,3 lần; hai bước đầu, từ điểm bán tới nhà bán lẻ và từ nhà bán lẻ tới nhà phân phối, khuếch đại 1,8 và 1,7 lần. Về khả năng tăng trong 30 ngày, đội xe tăng được 30%, nhân công kho 25%, hương liệu 12% nhưng chiết rót chỉ 5%.

Người tiêu dùng mua khá đều, phần lớn dao động do chính cách đặt hàng trong chuỗi tạo ra: gom đơn, chờ khuyến mãi và chạy doanh số cuối tháng. Nhà máy đang phải giữ tồn kho và công suất dự phòng cho một biến động không có thật. Khả năng tăng của cả chuỗi chỉ là 5% vì vướng chiết rót, đúng điểm nghẽn ở PT 26, nên thuê thêm xe hay kho không làm chuỗi linh hoạt hơn.

### Tham chiếu và bối cảnh Việt Nam

- Nghiên cứu kinh điển của Lee, Padmanabhan và Whang mô tả hiện tượng đơn đặt hàng biến động hơn doanh số và càng lên thượng nguồn càng méo, với bốn nguồn gốc: xử lý tín hiệu nhu cầu, phân bổ khi khan hàng, gom đơn và biến động giá.[60] Chen và cộng sự lượng hóa hiện tượng này theo dự báo và thời gian đặt hàng, và cho thấy chia sẻ dữ liệu nhu cầu làm giảm nhưng không xóa hết khuếch đại.[59]
- Theo SCOR DS, độ linh hoạt là một thuộc tính hiệu suất cấp 1 (AG.1.1).[28]
- Nhận định của tác giả: ở kênh truyền thống Việt Nam, chỉ tiêu doanh số theo tháng và chiết khấu theo lượng khiến nhà phân phối ôm hàng cuối tháng; đây là nguồn khuếch đại cần đo đầu tiên.

### Kỹ thuật nâng cao

Ước lượng nhu cầu thật từ số bán ra và tồn kho tại nhà phân phối thay vì từ đơn đặt, rồi dùng nó làm đầu vào dự báo. Mô phỏng chính sách đặt hàng khác nhau trên dữ liệu quá khứ để biết phần khuếch đại nào biến mất khi đổi lịch đặt hàng.

### Hành động cải thiện chỉ số

1. Lấy số bán ra và tồn kho hằng tuần từ các nhà phân phối lớn nhất.
2. Chuyển thưởng doanh số từ lượng nhập vào sang lượng bán ra.
3. Giảm cỡ lô và tăng tần suất đặt hàng, gom tải theo tuyến để không tăng cước.
4. Ưu tiên mở rộng khâu có khả năng tăng thấp nhất trước các khâu khác.

## PT 30. Độ phức tạp của danh mục mã hàng

Tên tiếng Anh: SKU Complexity and Portfolio Rationalization Analysis

### Mục tiêu phân tích

Xác định mã hàng nào tạo ra doanh thu và lợi nhuận, mã hàng nào chủ yếu tạo ra tồn kho, chuyển đổi sản xuất và công xử lý, rồi quyết định giữ, gộp hay ngừng dựa trên lợi nhuận sau chi phí phức tạp.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Doanh thu, sản lượng, lãi gộp 12 tháng | Theo mã hàng, kênh | ERP, kế toán |
| Tồn kho, tuổi tồn, hàng hủy | Theo mã hàng, địa điểm | WMS, ERP |
| Số lần và giờ chuyển đổi sản xuất | Theo mã hàng, chuyền | MES |
| Số dòng đơn, số lần soạn, hàng trả | Theo mã hàng | WMS, OMS |
| Ngày ra mắt, kế hoạch và thực tế của mã mới | Theo mã hàng, tháng | Kế hoạch sản phẩm, ERP |

### Cách tính

- Tỷ trọng nhóm đuôi (%) = Doanh thu của nửa số mã hàng bán ít nhất / Tổng doanh thu × 100
- Lợi nhuận sau chi phí phức tạp = Lãi gộp − Chi phí chuyển đổi, lưu kho, xử lý, hàng hủy phân bổ theo hoạt động
- Lợi ích ròng khi ngừng mã hàng = Chi phí phức tạp tiết kiệm được − Lãi gộp của doanh số không chuyển sang mã khác
- Tỷ lệ mã mới đạt kế hoạch (%) = Số mã mới đạt ít nhất 80% sản lượng kế hoạch sau 6 tháng / Số mã mới ra mắt × 100

Xếp mã hàng theo doanh thu, chia ba nhóm (đầu 20%, giữa 30%, đuôi 50% số mã), rồi so tỷ trọng doanh thu với tỷ trọng tồn kho và giờ chuyển đổi. Phân bổ chi phí theo số lần chuyển đổi, số dòng soạn và diện tích lưu trữ, không theo doanh thu.

### Lưu ý khi phân tích

- **Phân bổ theo doanh thu** làm mã bán ít trông có lãi vì gánh rất ít chi phí chung.
- **Chi phí tiết kiệm được chỉ là phần biến mất thật**; khấu hao và mặt bằng không giảm khi bỏ vài mã.
- **Mã hàng bán ít có thể giữ khách lớn**: kiểm tra khách hàng nào mua kèm trước khi ngừng.
- **Mã mới cần thời gian**: tách riêng mã dưới 12 tháng khỏi nhóm đuôi.

### Định dạng kết quả đầu ra

Biểu đồ thanh chồng so sánh tỷ trọng số mã, doanh thu, tồn kho và giờ chuyển đổi của ba nhóm mã hàng. Kèm danh sách mã đề xuất giữ, gộp, ngừng với lợi ích ròng và mức chuyển dịch nhu cầu giả định.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Nửa số mã hàng chỉ tạo 5% doanh thu nhưng chiếm 19% tồn kho"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): 600 mã hàng ở nhóm đuôi (50% số mã) chỉ tạo 200 tỷ đồng doanh thu (5%) nhưng giữ 90 tỷ tồn kho (19%) và 31% giờ chuyển đổi. Lãi gộp của nhóm này là 60 tỷ, chi phí phức tạp 71 tỷ, tức lỗ 11 tỷ. Phương án ngừng 250 mã có doanh số 60 tỷ: giả định 65% doanh số chuyển sang mã còn lại, công ty mất 21 tỷ doanh thu, tương đương 6,3 tỷ lãi gộp, và tiết kiệm 17 tỷ chi phí phức tạp, lợi ích ròng 10,7 tỷ mỗi năm. Trong 40 mã mới năm qua, 22 mã đạt kế hoạch (55%).

Nhìn lãi gộp thì nhóm đuôi vẫn có lãi, nên quyết định ngừng mã thường bị kinh doanh phản đối. Nhìn lợi nhuận sau chi phí phức tạp, bức tranh đảo chiều. Kết quả phụ thuộc nhiều vào tỷ lệ chuyển dịch 65%: nếu chỉ 10% chuyển sang mã khác thì lợi ích gần bằng không, nên cần thử ở một vùng trước. Mỗi mã mới ra mắt mà không đi kèm một mã ngừng sẽ kéo dài thêm phần đuôi.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, quản lý danh mục thuộc quy trình Plan và ảnh hưởng tới tài sản và chi phí.[28] Phân nhóm mã hàng theo giá trị và độ biến động có trong giáo trình quản trị chuỗi cung ứng hiện hành.[44]
- Nhận định của tác giả: ở doanh nghiệp tiêu dùng Việt Nam, quy cách riêng cho từng kênh và gói quà Tết làm số mã hàng tăng nhanh; nên gắn cờ mã theo mùa để không tính chung với nhóm đuôi thường xuyên.
- Chưa có số liệu công khai về số mã hàng và tỷ trọng nhóm đuôi theo ngành tại Việt Nam.

### Kỹ thuật nâng cao

Ước lượng tỷ lệ chuyển dịch nhu cầu bằng dữ liệu những lần hết hàng trong quá khứ: khi một mã hết hàng, doanh số các mã gần giống tăng bao nhiêu. Dùng mô hình phân cụm theo thành phần, quy cách và khách hàng để tìm các mã gần trùng có thể gộp.

### Hành động cải thiện chỉ số

1. Rà danh mục hai lần mỗi năm với kinh doanh, tài chính và vận hành trên cùng một bảng lợi nhuận.
2. Áp dụng quy tắc ra một mã mới phải ngừng một mã cũ trong cùng nhóm.
3. Dùng chung bao bì, nguyên liệu cho nhiều mã và cá biệt hóa ở bước cuối.
4. Đặt số lượng đặt tối thiểu hoặc phụ phí cho quy cách riêng của từng khách hàng.

## PT 31. Vốn lưu động và lợi nhuận chuỗi cung ứng

Tên tiếng Anh: Working Capital and Supply Chain Profitability Analysis

### Mục tiêu phân tích

Đo mỗi đồng vốn nằm trong tồn kho và công nợ tạo ra bao nhiêu lợi nhuận, nhóm hàng nào dùng vốn kém hiệu quả, và quy đổi mỗi ngày tồn kho, phải thu, phải trả thành tiền để ưu tiên hành động.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Doanh thu, giá vốn, lãi gộp | Theo nhóm hàng, khách hàng, tháng | Kế toán, tài chính |
| Tồn kho bình quân theo giá vốn | Theo nhóm hàng, tháng | ERP, WMS |
| Phải thu, phải trả và điều khoản thanh toán | Theo khách hàng, nhà cung cấp | Kế toán, tài chính |
| Chi phí chuỗi cung ứng | Theo khoản mục, nhóm hàng | Kế toán, tài chính |
| Lãi suất vay ngắn hạn, hạn mức tín dụng | Theo tháng | Kế toán, tài chính |

### Cách tính

- Vốn lưu động chuỗi cung ứng = Tồn kho + Phải thu khách hàng − Phải trả nhà cung cấp
- Lợi nhuận trên vốn lưu động (%) = (Doanh thu − Giá vốn − Chi phí chuỗi cung ứng) / Vốn lưu động chuỗi cung ứng × 100
- GMROI = Lãi gộp / Tồn kho bình quân theo giá vốn
- Giá trị một ngày tồn kho = Giá vốn hàng bán năm / 365

GMROI (Gross Margin Return on Inventory Investment) là lãi gộp trên mỗi đồng vốn tồn kho. Tính các chỉ số cho toàn công ty rồi theo nhóm hàng, kênh, khách hàng. Quy đổi cải thiện số ngày thành tiền để so trực tiếp với các dự án khác.

### Lưu ý khi phân tích

- **Dùng số dư bình quân nhiều tháng**, không dùng số cuối năm, vì cuối kỳ thường được làm đẹp.
- **Lãi gộp cao không bù được vòng quay quá chậm**; GMROI giúp thấy cả hai cùng lúc.
- **Kéo dài phải trả** làm chỉ số đẹp lên nhưng có thể đẩy chi phí sang nhà cung cấp nhỏ rồi quay lại trong giá.
- **Định nghĩa vốn lưu động ở đây hẹp hơn kế toán**: chỉ gồm tồn kho và công nợ thương mại.

### Định dạng kết quả đầu ra

Biểu đồ thanh ngang GMROI theo nhóm hàng, có đường bình quân toàn công ty. Kèm bảng giá trị một ngày của tồn kho, phải thu, phải trả và danh sách cơ hội giải phóng vốn.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Hàng ăn liền chỉ tạo 1,3 đồng lãi gộp trên mỗi đồng tồn kho"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): doanh thu 4.000 tỷ đồng, giá vốn 2.800 tỷ, chi phí chuỗi cung ứng 384 tỷ, còn 816 tỷ. Vốn lưu động gồm tồn kho 476 tỷ, phải thu 449 tỷ, trừ phải trả 368 tỷ, bằng 557 tỷ; lợi nhuận trên vốn lưu động khoảng 146%. GMROI toàn công ty là 2,5. Nhóm hàng ăn liền chiếm 120 tỷ tồn kho (25%) nhưng chỉ tạo 150 tỷ lãi gộp (12,5%), GMROI 1,3. Một ngày tồn kho trị giá 7,7 tỷ, một ngày phải thu 11,0 tỷ.

Nếu nhóm ăn liền đạt mức bình quân 2,5, tồn kho cần có chỉ khoảng 60 tỷ, tức một nửa hiện tại. Rút ngắn phải thu một ngày giải phóng nhiều tiền hơn rút ngắn tồn kho một ngày, nhưng tồn kho còn kéo theo chi phí lưu kho và hàng hủy. So sánh theo tiền giúp ba bộ phận kinh doanh, kho vận và mua hàng cùng nhìn một mục tiêu thay vì mỗi bên một số ngày.

### Tham chiếu và bối cảnh Việt Nam

- SCOR DS có hai thuộc tính tài chính là lợi nhuận và tài sản, bên cạnh chi phí;[28] hiệu quả vốn lưu động và chu kỳ tiền mặt đã có trong SCOR phiên bản 11.[46] Công thức ở trên là dạng rút gọn, cần đối chiếu định nghĩa gốc trước khi so với bên ngoài.
- Báo cáo tài chính của doanh nghiệp niêm yết đủ để tính tồn kho, phải thu, phải trả theo ngày, nên đây là một trong số ít phân tích có thể so sánh với đối thủ trong nước.
- Chi phí chuỗi cung ứng hiếm khi được tách riêng trong báo cáo công khai; phần này chỉ so được với chính mình.

### Kỹ thuật nâng cao

Đưa chi phí vốn vào từng quyết định đặt hàng để hệ thống tự cân bằng giữa chiết khấu theo lượng và tiền nằm lại. Mô phỏng dòng tiền 13 tuần từ kế hoạch mua hàng, sản xuất và thu tiền để thấy trước tuần thiếu vốn.

### Hành động cải thiện chỉ số

1. Đặt mục tiêu GMROI theo nhóm hàng và đưa vào kỳ rà danh mục (PT 30).
2. Gắn điều khoản thanh toán của khách hàng với mức dịch vụ và chi phí phục vụ.
3. Đàm phán điều khoản với nhà cung cấp lớn, giữ thanh toán đúng hạn với nhà cung cấp nhỏ.
4. Xem xét tài trợ chuỗi cung ứng qua ngân hàng để nhà cung cấp nhận tiền sớm mà doanh nghiệp không phải trả trước hạn.

## PT 32. Tổng chi phí đến nơi và logistics quốc tế

Tên tiếng Anh: Total Landed Cost and International Logistics Analysis

### Mục tiêu phân tích

Tính đủ chi phí để đưa một đơn vị hàng nhập khẩu từ nhà cung cấp về tới kho, so sánh các nguồn theo cùng một thước đo, và tìm các khoản phát sinh tránh được như lưu container, lưu bãi, vận chuyển gấp.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Giá mua, điều kiện giao hàng, đồng tiền | Theo dòng đơn mua | ERP |
| Cước quốc tế, bảo hiểm, phụ phí | Theo lô hàng, container | TMS, hãng vận chuyển |
| Thuế nhập khẩu, phí hải quan, mã phân loại hàng | Theo tờ khai | Hải quan, kế toán |
| Mốc thời gian: tàu rời, tàu đến, thông quan, lấy hàng, trả vỏ | Theo container | TMS, hãng vận chuyển |
| Phí lưu container, lưu bãi | Theo container | Kế toán, TMS |

### Cách tính

- Tổng chi phí đến nơi mỗi đơn vị = (Giá mua + Cước, bảo hiểm + Thuế + Phí cảng, nội địa + Chi phí vốn + Phí phát sinh) / Số lượng nhận được
- Chi phí vốn của hàng đang đi đường = Giá trị lô × Lãi suất năm × Số ngày / 365
- Phí lưu container = Tổng của (Số ngày vượt miễn phí × Đơn giá ngày) từng container
- Tỷ lệ container phát sinh phí (%) = Số container bị tính phí lưu / Tổng số container × 100

Quy mọi khoản về cùng đồng tiền và cùng đơn vị nhận được, không phải đơn vị đặt mua. Tách thời gian từ lúc tàu rời tới lúc nhập kho thành từng chặng, báo cáo trung vị và phân vị thứ 90 cho mỗi tuyến.

### Lưu ý khi phân tích

- **Điều kiện giao hàng khác nhau** thì giá không so trực tiếp được: giá tại cảng đi chưa gồm cước, giá tại cảng đến đã gồm.
- **Thuế suất phải lưu kèm ngày hiệu lực**; thuế và biện pháp phòng vệ thương mại có thể đổi giữa lúc đặt và lúc hàng về.
- **Hai loại phí lưu container dễ lẫn**: DEM (Demurrage, giữ container trong cảng quá hạn) và DET (Detention, giữ vỏ container ngoài cảng quá hạn). Thời gian miễn phí thường tính cả ngày nghỉ.[66]
- **Thời gian vận chuyển dài** kéo theo tồn kho an toàn; nên cộng phần này vào chi phí của nguồn xa.

### Định dạng kết quả đầu ra

Biểu đồ thanh chồng các khoản cộng thêm ngoài giá mua cho từng nguồn cung, kèm tổng chi phí đến nơi. Bổ sung bảng thời gian theo chặng và Pareto phí phát sinh theo nguyên nhân.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Nguồn A rẻ hơn khi mua nhưng đắt hơn 6 nghìn đồng mỗi kg khi về tới kho"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): một nguyên liệu có thể mua từ nguồn A ở xa với giá 100 nghìn đồng mỗi kg hoặc nguồn B trong khu vực với giá 108 nghìn. Các khoản cộng thêm của nguồn A là 23,5 nghìn (cước, bảo hiểm 9; thuế 5,5; cảng và nội địa 4; vốn và tồn kho an toàn 3,5; phí phát sinh 1,5), của nguồn B là 9,5 nghìn nhờ thuế ưu đãi 0% và thời gian vận chuyển 8 ngày thay vì 35 ngày. Tổng chi phí đến nơi là 123,5 và 117,5 nghìn đồng. Trong quý, 14 trong 64 container (22%) bị tính phí lưu, bình quân vượt 3,2 ngày.

Nguồn A rẻ hơn 8 nghìn khi nhìn đơn giá nhưng đắt hơn 6 nghìn khi hàng về tới kho. Quyết định chọn nguồn dựa trên đơn giá vì vậy sẽ chọn sai. Phí lưu container nhỏ so với tổng chi phí, nhưng là tín hiệu của chứng từ về chậm hoặc kho không kịp nhận, và cùng nguyên nhân đó đang kéo dài thời gian đặt hàng.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, phân tích này thuộc quy trình Source và ảnh hưởng tới giá vốn.[28]
- Mô hình thông quan tập trung thí điểm tại Hải Phòng từ tháng 6/2026 giảm thời gian thông quan trung bình từ 1.971 xuống 1.662 phút mỗi tờ khai sau hơn hai tháng, khoảng 16%.[65]
- Năm 2026, tàu phải đi vòng qua mũi Hảo Vọng do căng thẳng ở Trung Đông,[16] làm cả cước lẫn số ngày vốn nằm trên biển tăng.
- Với hàng xuất sang Hoa Kỳ, khách mua cũng tính chi phí đến nơi theo cách này, trong đó có thuế bổ sung 12,5%.[48]

### Kỹ thuật nâng cao

Dựng máy tính chi phí đến nơi theo kịch bản: đổi thuế suất, tỷ giá, cước, thời gian vận chuyển và xem nguồn nào còn rẻ nhất, kèm điểm hòa vốn. Nối dữ liệu theo dõi tàu để dự báo ngày hàng về và cảnh báo container sắp hết thời gian miễn phí.

### Hành động cải thiện chỉ số

1. Bắt buộc so sánh nguồn cung theo tổng chi phí đến nơi trong mọi hồ sơ tìm nguồn.
2. Chuẩn bị chứng từ và khai hải quan trước khi tàu cập cảng.
3. Đàm phán thời gian miễn phí lưu container trong hợp đồng cước năm.
4. Hẹn lịch nhận container với kho và trả vỏ ngay sau khi rút hàng.

## PT 33. Tuân thủ thương mại và xuất xứ

Tên tiếng Anh: Trade Compliance and Rules of Origin Analysis

### Mục tiêu phân tích

Đánh giá doanh nghiệp có tận dụng được ưu đãi thuế của các hiệp định thương mại tự do (FTA, Free Trade Agreement) và chứng minh được xuất xứ hay không, đồng thời đo độ chính xác khai báo để tránh truy thu, phạt và lô hàng bị giữ.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Tờ khai xuất nhập khẩu, mã phân loại hàng, trị giá | Theo dòng tờ khai | Hải quan, kế toán |
| Giấy chứng nhận xuất xứ đã cấp, đã dùng | Theo lô, thị trường | Hồ sơ xuất nhập khẩu |
| Định mức nguyên vật liệu, xuất xứ từng nguyên liệu | Theo sản phẩm | ERP, SRM |
| Thuế suất thường, ưu đãi, bổ sung theo ngày hiệu lực | Theo mã hàng, thị trường | Hải quan, hiệp hội |
| Sửa tờ khai, truy thu, lô bị giữ | Theo sự kiện | Hải quan, pháp chế |

### Cách tính

- Hàm lượng giá trị khu vực (%) = (Giá FOB − Trị giá nguyên liệu không có xuất xứ) / Giá FOB × 100
- Tỷ lệ tận dụng ưu đãi (%) = Kim ngạch có giấy chứng nhận xuất xứ ưu đãi / Kim ngạch sang thị trường có hiệp định × 100
- Thuế bỏ lỡ = Kim ngạch không dùng ưu đãi × (Thuế suất thường − Thuế suất ưu đãi)
- Tỷ lệ tờ khai đúng ngay lần đầu (%) = Số tờ khai không phải sửa / Tổng số tờ khai × 100

FOB (Free On Board) là giá giao hàng lên tàu tại cảng đi. Công thức trên là cách tính gián tiếp; ngưỡng đạt và cách tính trực tiếp khác nhau theo hiệp định và theo mã hàng, một số mặt hàng dùng tiêu chí chuyển đổi mã hoặc công đoạn sản xuất. Giấy chứng nhận xuất xứ thường được viết tắt là C/O (Certificate of Origin).

### Lưu ý khi phân tích

- **Không dùng ưu đãi chưa chắc là bỏ lỡ**: khi thuế thường đã bằng 0 hoặc chênh lệch nhỏ hơn chi phí làm hồ sơ thì không đáng.
- **Hàm lượng sát ngưỡng là rủi ro**: giá nguyên liệu nhập tăng vài phần trăm có thể làm sản phẩm mất xuất xứ.
- **Xuất xứ khác nước gửi hàng**: nguyên liệu mua từ thương nhân trong nước vẫn có thể không có xuất xứ Việt Nam.
- **Lưu bằng chứng đủ số năm quy định**: cơ quan nhập khẩu có thể xác minh sau khi hàng đã bán.

### Định dạng kết quả đầu ra

Biểu đồ thanh ngang tỷ lệ tận dụng ưu đãi theo thị trường có đường mục tiêu. Kèm bảng hàm lượng giá trị khu vực theo sản phẩm so với ngưỡng và danh sách lỗi khai báo theo nguyên nhân.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Đông Nam Á là thị trường bỏ lỡ ưu đãi thuế nhiều nhất"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): công ty xuất 400 tỷ đồng sang các thị trường có hiệp định, trong đó 248 tỷ có giấy chứng nhận xuất xứ ưu đãi (62%). Phần 152 tỷ còn lại chịu thuế cao hơn bình quân 6 điểm phần trăm, tức khoảng 9,1 tỷ đồng khách hàng phải trả thêm. Thị trường Đông Nam Á chỉ đạt 34%. Một sản phẩm có giá FOB 50 nghìn đồng và 27 nghìn nguyên liệu không có xuất xứ, hàm lượng giá trị khu vực 46%, trên ngưỡng giả định 40%. Tỷ lệ tờ khai đúng ngay lần đầu là 93%.

Nếu giá nguyên liệu nhập tăng 10%, hàm lượng của sản phẩm trên giảm còn 40,6%, chỉ cách ngưỡng 0,6 điểm; đây là sản phẩm phải theo dõi hằng tháng. Tỷ lệ tận dụng thấp ở một thị trường thường do nguyên liệu không đáp ứng quy tắc hoặc do khách không yêu cầu hồ sơ, hai nguyên nhân cần hai cách xử lý khác nhau.

### Tham chiếu và bối cảnh Việt Nam

- Năm 2025, kim ngạch xuất khẩu của Việt Nam dùng ưu đãi theo các hiệp định đạt khoảng 95,06 tỷ USD;[53] cứ khoảng 5 USD xuất khẩu thì 1 USD được hưởng ưu đãi.[54] Tỷ lệ tận dụng khác nhau nhiều giữa các thị trường: 62,7% với Liên minh Kinh tế Á - Âu, 56,6% với Ấn Độ.[53]
- Hàng Việt Nam vào Hoa Kỳ chịu thuế bổ sung 12,5% từ ngày 24/7/2026, trừ các mặt hàng được miễn;[48] mức tối đa 35% đang được đề xuất trong một vụ điều tra khác và chưa có hiệu lực.[49]
- Theo SCOR DS, tuân thủ thuộc quy trình Orchestrate.[28]

### Kỹ thuật nâng cao

Tính hàm lượng giá trị khu vực tự động từ định mức nguyên vật liệu mỗi khi giá hoặc nguồn nguyên liệu thay đổi, kèm cảnh báo khi còn cách ngưỡng dưới 3 điểm. Dùng mô hình ngôn ngữ để gợi ý mã phân loại hàng từ mô tả sản phẩm, chuyên viên duyệt trước khi khai.

### Hành động cải thiện chỉ số

1. Lập bảng sản phẩm, thị trường, hiệp định, thuế suất và quy tắc xuất xứ, có người phụ trách cập nhật.
2. Thu bằng chứng xuất xứ từ nhà cung cấp ngay khi phê duyệt nguyên liệu.
3. Ưu tiên nguồn nguyên liệu được cộng gộp xuất xứ cho sản phẩm sát ngưỡng.
4. Kiểm tra mẫu tờ khai hằng quý và sửa lỗi lặp lại tại dữ liệu gốc.

## PT 34. Truy xuất nguồn gốc, hạn dùng và thu hồi

Tên tiếng Anh: Traceability, Shelf Life and Recall Readiness Analysis

### Mục tiêu phân tích

Kiểm tra khi có sự cố, doanh nghiệp mất bao lâu để biết lô hàng nào liên quan, đã đi tới đâu và thu lại được bao nhiêu; đồng thời đo phần tồn kho đang mất giá vì hạn dùng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lô nguyên liệu dùng cho từng lô thành phẩm | Theo lô | MES, ERP |
| Lô hàng xuất cho từng khách hàng, điểm giao | Theo lô, đơn hàng | WMS, OMS |
| Ngày sản xuất, hạn dùng, tồn kho theo lô | Theo lô, địa điểm | WMS |
| Yêu cầu hạn dùng còn lại của khách hàng | Theo khách hàng | Hợp đồng, CRM |
| Hồ sơ diễn tập, thu hồi, khiếu nại | Theo sự kiện | QMS |

### Cách tính

- Thời gian truy xuất (giờ) = Thời điểm xác định đủ mọi nơi nhận − Thời điểm bắt đầu yêu cầu
- Tỷ lệ truy được (%) = Số lượng xác định được vị trí hoặc người nhận / Tổng số lượng của lô × 100
- Hạn dùng còn lại (%) = Số ngày còn tới hạn / Tổng số ngày hạn dùng × 100
- Tỷ lệ hủy do hết hạn (%) = Giá vốn hàng hủy vì hết hạn / Giá vốn hàng bán × 100

Chọn ngẫu nhiên một lô thành phẩm rồi truy hai chiều: ngược về lô nguyên liệu và xuôi tới khách hàng, bấm giờ và đếm phần không truy được. Song song, chia tồn kho theo hạn dùng còn lại và so với ngưỡng nhận hàng của từng khách hàng.

### Lưu ý khi phân tích

- **Truy tới nhà phân phối chưa phải là truy hết**: phần đi tiếp tới cửa hàng thường không có dữ liệu.
- **Ghi lô ở mọi điểm giao nhận**, gồm cả khi đóng lại thùng và gộp pallet; mất dấu thường xảy ra ở đây.
- **Xuất theo hạn dùng gần nhất trước** (FEFO, First Expired First Out) khác với nhập trước xuất trước khi hàng nhập kho không theo thứ tự hạn dùng.
- **Diễn tập có báo trước** cho kết quả đẹp hơn thực tế; nên làm không báo trước, ngoài giờ hành chính.

### Định dạng kết quả đầu ra

Biểu đồ cột tồn kho thành phẩm theo phần hạn dùng còn lại. Kèm bảng kết quả diễn tập thu hồi theo từng chặng và danh sách điểm mất dấu lô.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "42% tồn kho thành phẩm không còn đủ hạn dùng để giao siêu thị"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): khi diễn tập thu hồi một lô 24.000 thùng, công ty xác định được nơi nhận của 22.320 thùng (93%) sau 19 giờ, so với mục tiêu nội bộ 4 giờ; 1.680 thùng mất dấu ở nhà phân phối cấp hai. Về hạn dùng, chỉ 58% tồn kho thành phẩm còn trên hai phần ba hạn dùng, mức các siêu thị yêu cầu khi nhận hàng. Hàng hủy do hết hạn bằng 0,6% giá vốn, khoảng 16,8 tỷ đồng mỗi năm.

Khi không xác định được nơi nhận của 7% lô hàng, doanh nghiệp phải thu hồi rộng hơn mức cần thiết và chi phí tăng nhiều lần. 42% tồn kho không còn bán được cho siêu thị, dù trên sổ vẫn là hàng tốt, nên tồn kho khả dụng cho kênh này thấp hơn nhiều so với báo cáo. Hai vấn đề có chung một gốc: dữ liệu lô không được ghi ở mọi điểm chuyển giao.

### Tham chiếu và bối cảnh Việt Nam

- Chuẩn truy xuất toàn cầu của GS1 dựa trên hai khái niệm: sự kiện theo dõi trọng yếu, như nhận, đóng gói, xuất, vận chuyển, và phần tử dữ liệu chính mô tả sự kiện đó.[63]
- Luật sửa đổi về chất lượng sản phẩm, hàng hóa bổ sung điều khoản về truy xuất nguồn gốc, minh bạch chuỗi cung ứng và hộ chiếu số của sản phẩm.[56] Nghị định 37/2026/NĐ-CP ngày 23/1/2026 hướng dẫn chi tiết, gồm mã số, mã vạch và truy xuất nguồn gốc.[55]
- Với hàng xuất sang EU thuộc diện quy định chống phá rừng, dữ liệu truy xuất là điều kiện để hàng vào thị trường từ 30/12/2026.[52]

### Kỹ thuật nâng cao

Dùng mã hai chiều chứa mã hàng, số lô và hạn dùng trên từng thùng để quét một lần ở mỗi điểm giao nhận. Dự báo lượng hàng sẽ rơi xuống dưới ngưỡng nhận của siêu thị trong 4-8 tuần tới để chuyển kênh hoặc khuyến mãi sớm.

### Hành động cải thiện chỉ số

1. Bắt buộc quét số lô khi nhận, đóng gói lại và xuất kho, kể cả tại kho thuê ngoài.
2. Diễn tập thu hồi ít nhất mỗi năm một lần và sửa điểm mất dấu đầu tiên.
3. Phân bổ hàng theo hạn dùng còn lại và yêu cầu của từng kênh.
4. Đưa nghĩa vụ ghi và chia sẻ dữ liệu lô vào hợp đồng với nhà phân phối.

## PT 35. Giao hàng chặng cuối và thương mại điện tử

Tên tiếng Anh: Last-Mile Delivery and E-commerce Fulfillment Analysis

### Mục tiêu phân tích

Đo chi phí thật của một đơn giao thành công tới tay người mua, tìm nguyên nhân giao thất bại và hoàn hàng, và so các đơn vị giao hàng, khu vực, hình thức thanh toán trên cùng một thước đo.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Đơn trực tuyến: giá trị, khu vực, hình thức thanh toán | Theo đơn | OMS, thương mại điện tử |
| Mốc thời gian: đóng gói, bàn giao, phát, thành công, hoàn | Theo lần giao | TMS, hãng vận chuyển |
| Lý do giao thất bại | Theo lần giao | TMS, hãng vận chuyển |
| Phí giao, giao lại, hoàn, thu hộ | Theo đơn | Kế toán, TMS |
| Đánh giá, khiếu nại của người mua | Theo đơn | CRM |

### Cách tính

- Tỷ lệ giao thành công lần đầu (%) = Số đơn thành công ở lần giao đầu / Số đơn đã phát giao × 100
- Tỷ lệ hoàn do không giao được (%) = Số đơn hoàn về sau mọi lần giao / Số đơn đã phát giao × 100
- Chi phí mỗi đơn thành công = (Phí giao lần đầu + Phí giao lại + Phí hoàn) / Số đơn giao thành công
- Mật độ giao = Số điểm giao thành công / Số km tuyến giao

Tính trên toàn bộ đơn đã phát, không chỉ đơn thành công. Tách theo khu vực, đơn vị giao hàng và hình thức thanh toán. Thu tiền khi giao hàng thường gọi là COD (Cash On Delivery).

### Lưu ý khi phân tích

- **Phí trên hợp đồng không phải chi phí thật**: phải cộng giao lại và hoàn, rồi chia cho đơn thành công.
- **Hoàn do không giao được khác hàng trả sau khi nhận** (PT 12); hai loại có nguyên nhân và cách xử lý khác nhau.
- **Lý do "không liên lạc được"** thường là mã mặc định; kiểm tra mẫu cuộc gọi trước khi tin.
- **So đơn vị giao hàng phải cùng khu vực và cùng tỷ lệ thu tiền khi giao**, nếu không sẽ phạt nhầm đơn vị nhận tuyến khó.

### Định dạng kết quả đầu ra

Biểu đồ thác nước đi từ phí hợp đồng mỗi lần giao tới chi phí thật mỗi đơn thành công. Kèm bảng tỷ lệ thành công lần đầu theo khu vực, đơn vị giao và hình thức thanh toán.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Giao không thành công làm chi phí mỗi đơn tăng 29%"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): mỗi tháng có 60.000 đơn trực tuyến được phát giao, 48.600 đơn thành công ở lần đầu (81%), sau khi giao lại đạt 56.400 đơn (94%) và 3.600 đơn hoàn về (6%). Phí hợp đồng là 22 nghìn đồng mỗi đơn, nhưng chi phí mỗi đơn thành công là 28,3 nghìn, cao hơn 29%. Đơn thu tiền khi giao có tỷ lệ thất bại lần đầu 24%, đơn đã trả trước chỉ 9%.

Phần lớn chênh lệch đến từ giao lại, không từ giá cước, nên đàm phán phí thêm vài phần trăm ít tác dụng hơn nâng tỷ lệ thành công lần đầu. Khoảng cách giữa hai hình thức thanh toán cho thấy đòn bẩy nằm ở khuyến khích trả trước và xác nhận đơn, là việc của kinh doanh chứ không chỉ của kho vận.

### Tham chiếu và bối cảnh Việt Nam

- Thị trường bưu chính Việt Nam đạt khoảng 4,1 tỷ bưu gửi năm 2025, trên 90% là gói, kiện hàng hóa;[50] số doanh nghiệp bưu chính tăng từ 40 năm 2010 lên 757 năm 2025.[51]
- Thương mại điện tử đạt khoảng 31 tỷ USD năm 2025, tăng 25,5%.[18]
- Chưa có số liệu công khai, thống nhất định nghĩa về tỷ lệ giao thành công lần đầu và tỷ lệ hoàn đơn tại Việt Nam.
- Theo SCOR DS, giao hàng cho người mua thuộc quy trình Fulfill.[28]

### Kỹ thuật nâng cao

Chấm điểm nguy cơ giao thất bại cho từng đơn trước khi đóng gói, dựa trên lịch sử người mua, khu vực, giá trị và hình thức thanh toán, để chọn đơn cần xác nhận lại. Thử điểm nhận hàng, tủ khóa thông minh ở khu dân cư đông và đo bằng nhóm đối chứng.

### Hành động cải thiện chỉ số

1. Gửi tin nhắn kèm khung giờ giao và cho người mua đổi giờ, đổi địa chỉ.
2. Khuyến khích trả trước cho nhóm khu vực, sản phẩm có tỷ lệ thất bại cao.
3. Đặt hàng bán chạy ở kho gần khu vực mua nhiều để giao trong ngày.
4. Trả phí cho đơn vị giao theo đơn thành công thay vì theo lượt giao.

## PT 36. Cộng tác với đối tác và sẵn hàng trên kệ

Tên tiếng Anh: Collaborative Planning and On-Shelf Availability Analysis

### Mục tiêu phân tích

Đo người mua có thấy hàng trên kệ hay không, lượng hóa doanh số mất khi hết hàng, và xác định nguyên nhân nằm ở cửa hàng, ở nhà bán lẻ hay ở doanh nghiệp để biết cần chia sẻ dữ liệu và kế hoạch nào.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Kết quả kiểm tra kệ hàng | Theo mã hàng, cửa hàng, ngày | Bán hàng, CRM |
| Số bán ra và tồn kho tại điểm bán | Theo mã hàng, cửa hàng, ngày | Dữ liệu bán lẻ của khách hàng |
| Đơn đặt và giao hàng tới trung tâm của khách | Theo đơn | OMS, TMS |
| Dự báo và khuyến mãi của khách hàng | Theo mã hàng, tuần | CRM, kế hoạch của khách hàng |
| Danh mục khách hàng có chia sẻ dữ liệu | Theo khách hàng | CRM |

### Cách tính

- Tỷ lệ sẵn hàng trên kệ (%) = Số lượt kiểm tra thấy có hàng / Tổng số lượt kiểm tra × 100
- Doanh số mất ước tính = Doanh số bình quân giờ × Số giờ hết hàng × (1 − Tỷ lệ người mua chuyển sang mã khác của doanh nghiệp)
- Độ phủ chia sẻ dữ liệu (%) = Doanh thu từ khách hàng chia sẻ số bán, tồn kho / Tổng doanh thu × 100
- Độ chính xác dự báo chung (%) = Lớn nhất của (0; 100 − WMAPE của dự báo thống nhất với khách hàng)

Một lượt kiểm tra là một mã hàng tại một cửa hàng trong một lần ghé. Với mỗi lượt hết hàng, đi ngược: hàng có trong kho cửa hàng không, trung tâm của nhà bán lẻ còn không, đơn của doanh nghiệp giao đủ chưa.

### Lưu ý khi phân tích

- **Giao đủ tới trung tâm của khách không có nghĩa là hàng lên kệ**; hai con số thường chênh nhau nhiều điểm.
- **Tồn kho trên hệ thống nhưng không bán được cái nào nhiều ngày** là dấu hiệu tồn kho ảo hoặc hàng chưa trưng ra.
- **Giờ kiểm tra ảnh hưởng kết quả**: kệ buổi sáng đầy hơn buổi tối cuối tuần.
- **Doanh số mất là ước tính**; ghi rõ giả định về tỷ lệ người mua chuyển mã.

### Định dạng kết quả đầu ra

Biểu đồ Pareto lượt hết hàng theo nguyên nhân. Kèm bản đồ nhiệt sẵn hàng theo khách hàng và nhóm hàng, và bảng khách hàng theo mức chia sẻ dữ liệu.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "70% lượt hết hàng trên kệ có nguyên nhân ngay tại cửa hàng"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): qua 12.000 lượt kiểm tra tại 120 siêu thị, tỷ lệ sẵn hàng là 91,5%, tức 1.020 lượt hết hàng, dù công ty giao đúng hạn đủ hàng tới trung tâm của siêu thị ở mức 95%. Cửa hàng đặt thiếu gây ra 440 lượt và hàng còn trong kho cửa hàng nhưng chưa lên kệ 270 lượt, cộng lại 70%. Doanh nghiệp giao thiếu chỉ gây ra 100 lượt. Khách hàng có chia sẻ số bán, tồn kho chiếm 22% doanh thu.

Nếu chỉ nhìn chỉ số giao hàng của mình, công ty sẽ kết luận mọi việc ổn trong khi người mua vẫn thấy kệ trống. Hai nguyên nhân lớn nằm ở cửa hàng, nên tăng tồn kho tại kho của công ty không giải quyết được. Đòn bẩy là cùng nhà bán lẻ đặt hàng theo số bán thực và để nhân viên bán hàng kiểm kệ đúng cửa hàng, đúng giờ.

### Tham chiếu và bối cảnh Việt Nam

- Một nghiên cứu tổng hợp năm 2002 của ngành bán lẻ ghi tỷ lệ hết hàng bình quân thế giới là 8,3%; khoảng 47% do cửa hàng đặt hàng, dự báo chưa đúng và 25% do quản lý kệ kém.[64] Số liệu đã cũ, nhưng cơ cấu nguyên nhân vẫn hữu ích để thiết kế mã lý do.
- Mô hình cộng tác phổ biến là nhà cung cấp quản lý tồn kho cho khách hàng (VMI, Vendor Managed Inventory) và cùng lập kế hoạch, dự báo, bổ sung hàng.
- Chưa có số liệu công khai về tỷ lệ sẵn hàng trên kệ tại Việt Nam; kênh truyền thống hầu như không có dữ liệu bán ra theo ngày.

### Kỹ thuật nâng cao

Phát hiện hết hàng từ chính số bán ra: khi một mã đang bán đều bỗng bằng 0 nhiều giờ, hệ thống gửi cảnh báo cho nhân viên phụ trách cửa hàng. Dùng ảnh chụp kệ và nhận dạng hình ảnh để thay kiểm tra bằng tay.

### Hành động cải thiện chỉ số

1. Ký thỏa thuận chia sẻ số bán, tồn kho hằng ngày với các chuỗi lớn nhất, kèm quy định bảo mật.
2. Lập dự báo khuyến mãi chung với nhà bán lẻ ít nhất 6 tuần trước.
3. Thử quản lý tồn kho hộ cho một chuỗi và một nhóm hàng trước khi mở rộng.
4. Đưa tỷ lệ sẵn hàng trên kệ vào mục tiêu chung của kinh doanh và chuỗi cung ứng.

## PT 37. Phát thải chuỗi giá trị và tuần hoàn

Tên tiếng Anh: Value Chain Emissions and Circularity Analysis

### Mục tiêu phân tích

Tính phát thải của cả chuỗi giá trị, gồm nguyên liệu mua vào và sản phẩm sau khi bán, để biết nên giảm ở đâu trước, đồng thời đo nghĩa vụ tái chế bao bì mà doanh nghiệp phải thực hiện.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Khối lượng nguyên liệu, bao bì mua vào | Theo vật tư, nhà cung cấp, năm | ERP, SRM |
| Hệ số phát thải, dữ liệu sơ cấp của nhà cung cấp | Theo vật tư | ESG, phát thải |
| Nhiên liệu, điện, tấn-km vận chuyển | Theo hoạt động, tháng | TMS, đồng hồ điện |
| Khối lượng bao bì đưa ra thị trường theo loại | Theo mã hàng, năm | ERP |
| Khối lượng bao bì đã tái chế, chứng từ | Theo đơn vị tái chế, năm | ESG, hồ sơ |

### Cách tính

- Phát thải phạm vi 3 = Tổng của (Dữ liệu hoạt động × Hệ số phát thải) trên các nhóm hoạt động áp dụng
- Tỷ lệ dữ liệu sơ cấp (%) = Phát thải tính từ dữ liệu của nhà cung cấp / Tổng phát thải phạm vi 3 × 100
- Nghĩa vụ tái chế (tấn) = Khối lượng bao bì đưa ra thị trường × Tỷ lệ tái chế bắt buộc
- Mức hoàn thành nghĩa vụ (%) = Khối lượng đã tái chế đúng quy cách / Nghĩa vụ tái chế × 100

Phát thải phạm vi 1 là từ nguồn doanh nghiệp sở hữu, phạm vi 2 từ điện mua vào, phạm vi 3 là phát thải gián tiếp còn lại của chuỗi giá trị, chia thành 15 nhóm.[61] Sàng lọc 15 nhóm để chọn nhóm trọng yếu, tính nhanh theo khối lượng, rồi thay dần hệ số bình quân bằng dữ liệu của nhà cung cấp lớn.

### Lưu ý khi phân tích

- **Không cộng phạm vi 3 của nhiều doanh nghiệp** trong cùng chuỗi: phát thải của nhà cung cấp cũng là phát thải phạm vi 3 của khách hàng.
- **Đổi hệ số làm số thay đổi** mà không có gì thay đổi thật; phải tính lại năm gốc khi đổi phương pháp.
- **Bao bì vận chuyển và bao bì thương phẩm** là hai loại; kiểm tra quy định áp dụng cho loại nào.
- **Khối lượng tái chế phải có chứng từ** đúng quy cách và không tính phế liệu sản xuất nội bộ.

### Định dạng kết quả đầu ra

Biểu đồ Pareto phát thải của cả chuỗi giá trị theo nhóm hoạt động. Kèm bảng nghĩa vụ tái chế theo loại bao bì và lộ trình nâng tỷ lệ dữ liệu sơ cấp.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Nguyên liệu và bao bì mua vào chiếm 75% phát thải của chuỗi giá trị"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): tổng phát thải của chuỗi giá trị là 85.000 tấn CO₂ tương đương, trong đó nguyên liệu và bao bì mua vào 64.000 tấn (75%), sử dụng và thải bỏ sản phẩm 9.000 tấn, vận tải thuê ngoài 6.000 tấn, năng lượng của doanh nghiệp 3.600 tấn. Chỉ 12% phát thải phạm vi 3 được tính từ dữ liệu của nhà cung cấp. Với 4.200 tấn bao bì carton đưa ra thị trường và tỷ lệ bắt buộc 20%, nghĩa vụ tái chế là 840 tấn; công ty đã có chứng từ cho 610 tấn (73%), còn thiếu 230 tấn.

Vận tải đường bộ và điện, hai mục lớn nhất trong PT 21, chỉ chiếm khoảng 10% phát thải của cả chuỗi giá trị. Tiết kiệm điện vẫn nên làm vì giảm chi phí, nhưng muốn đạt mục tiêu phát thải thì phải làm việc với nhà cung cấp nguyên liệu. Phần nghĩa vụ tái chế còn thiếu là khoản tiền phải dự phòng, nên cần theo dõi hằng quý thay vì cuối năm mới tính.

### Tham chiếu và bối cảnh Việt Nam

- Nghị định 110/2026/NĐ-CP về trách nhiệm tái chế, còn gọi là trách nhiệm mở rộng của nhà sản xuất (EPR, Extended Producer Responsibility), có hiệu lực từ ngày 25/5/2026.[57] Tỷ lệ tái chế bắt buộc là 20% với bao bì giấy carton và 22% với bao bì nhôm, bao bì PET cứng.[58] Một số trường hợp được miễn, như doanh nghiệp có doanh thu dưới 30 tỷ đồng mỗi năm từ các sản phẩm thuộc diện điều chỉnh.[62]
- Nghị định 119/2025/NĐ-CP quy định kiểm kê khí nhà kính với cơ sở thuộc danh mục;[41] khách hàng quốc tế thường hỏi thêm phát thải theo sản phẩm.
- Theo SCOR DS, nhóm chỉ số môi trường gồm vật liệu, năng lượng, nước, phát thải khí nhà kính và chất thải.[28]

### Kỹ thuật nâng cao

Tính phát thải theo từng mã hàng từ định mức nguyên vật liệu, để kinh doanh trả lời được câu hỏi của khách hàng mà không phải làm dự án riêng. Đưa giá nội bộ cho carbon vào so sánh nguồn cung cạnh tổng chi phí đến nơi (PT 32).

### Hành động cải thiện chỉ số

1. Thu dữ liệu sơ cấp từ 10-20 nhà cung cấp nguyên liệu có phát thải lớn nhất.
2. Thiết kế lại bao bì theo hướng nhẹ hơn, một loại vật liệu, dễ tái chế.
3. Theo dõi khối lượng bao bì đưa ra thị trường theo tháng và ký sớm với đơn vị tái chế.
4. Đưa mục tiêu phát thải vào hợp đồng và thẻ điểm của nhà cung cấp chiến lược.
