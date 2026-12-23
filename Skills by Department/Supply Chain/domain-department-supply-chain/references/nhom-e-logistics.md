# Nhóm E: Logistics và phân phối

Câu hỏi của nhóm: Hàng đang được lưu, sản xuất, vận chuyển và giao tới khách hiệu quả, an toàn tới đâu, và mỗi đồng doanh thu gánh bao nhiêu chi phí logistics?

Tìm nhanh bằng `grep -n "^## PT"` rồi chỉ đọc đúng phân tích cần. Số trong ngoặc vuông [n] tra ở `nguon.md`. Mọi con số của "Công ty Tiêu dùng Minh Họa" là số giả định, không dùng làm mốc so sánh.

**Mục lục**

- PT 22. Hiệu suất vận hành kho
- PT 23. Kiểm soát và tối ưu tồn kho
- PT 24. Chi phí vận tải và hiệu suất nhà vận chuyển
- PT 25. An toàn lao động
- PT 26. Hoạch định sản xuất và công suất
- PT 27. Hoạch định phân phối và mức dịch vụ

## Tổng quan nhóm Logistics và phân phối

Sáu phân tích trong nhóm này bao trùm phần vật lý của chuỗi cung ứng: vận hành kho, tồn kho, vận tải, an toàn lao động, hoạch định sản xuất và hoạch định phân phối. Theo SCOR DS, phần lớn nhóm thuộc quy trình Fulfill; riêng hoạch định sản xuất thuộc Plan và Transform, còn an toàn lao động là chủ đề xuyên suốt của Orchestrate. Ebook giữ sáu phân tích trong cùng một nhóm theo khung gốc để dễ tra cứu.

## Cây chỉ số nhóm E: Logistics và phân phối

```
Chi phí logistics trên doanh thu
= Chi phí logistics
    + Vận hành kho (PT 22)
    + Lưu giữ tồn kho (PT 23)
    + Vận tải, phân phối (PT 24, 27)
÷ Doanh thu giao được
    = Nhu cầu khách hàng × Mức dịch vụ (PT 26, 27)
Yếu tố bao quanh: An toàn lao động (PT 25), Công suất sản xuất (PT 26), Chi phí phục vụ (PT 27)
```

### Đọc cây chỉ số này thế nào

Gốc của cây là **chi phí logistics trên doanh thu**. Tử số là chi phí logistics, gồm vận hành kho (PT 22), lưu giữ tồn kho (PT 23) và vận tải, phân phối (PT 24, PT 27). Mẫu số là doanh thu giao được, bằng nhu cầu của khách hàng nhân mức dịch vụ; mức dịch vụ phụ thuộc việc sản xuất có kịp (PT 26) và hàng có ở đúng nơi (PT 27). Cách đặt mẫu số như vậy nhắc rằng cắt chi phí logistics bằng cách hạ dịch vụ sẽ làm mẫu số giảm theo. Ba yếu tố bao quanh là an toàn lao động, công suất sản xuất và chi phí phục vụ từng khách hàng.

**Ví dụ truy vết (minh họa).** Trong quý III, chi phí logistics của Công ty Tiêu dùng Minh Họa tăng từ 6,8% lên 7,4% doanh thu, trong khi doanh thu quý giữ ở mức 1.000 tỷ đồng. Chi phí tăng 6 tỷ, từ 68 lên 74 tỷ. Đi xuống cây, vận tải tăng 3,5 tỷ, trong đó vận chuyển gấp chiếm 2,2 tỷ; lưu giữ tồn kho tăng 1,7 tỷ; vận hành kho tăng 0,8 tỷ. Tách tiếp nhánh vận chuyển gấp theo mã hàng, phần lớn thuộc nhóm hàng giá trị cao đang thiếu tồn kho ở trung tâm phía Bắc. Kết luận: việc cần làm nằm ở đặt lại tồn kho theo nhóm hàng và địa điểm (PT 23, PT 27), không nằm ở đàm phán lại cước.

## PT 22. Hiệu suất vận hành kho

Tên tiếng Anh: Warehouse Management Performance Analysis

### Mục tiêu phân tích

Đánh giá năng suất, độ chính xác, mức sử dụng không gian và chi phí của vận hành kho, và tìm cơ hội cải thiện ở bố trí, quy trình, lao động và công nghệ.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Giao dịch nhận, cất, soạn, đóng gói, xuất | Theo dòng, giờ | WMS |
| Giờ công theo hoạt động và ca | Theo ngày, ca | HRM, chấm công |
| Hồ sơ đơn: số dòng mỗi đơn, số đơn vị mỗi dòng | Theo đơn | WMS, OMS |
| Lỗi soạn, hư hỏng, làm lại | Theo dòng, loại lỗi | WMS, QMS |
| Bố trí kho, vị trí và tốc độ quay của mã hàng | Theo vị trí, mã hàng | WMS |
| Chi phí kho: lao động, mặt bằng, thiết bị, vật tư | Theo tháng | Kế toán, tài chính |

### Cách tính

- Năng suất soạn hàng (dòng/giờ) = Số dòng hàng đã soạn / Số giờ công soạn hàng trực tiếp
- Độ chính xác soạn hàng (%) = Số dòng soạn đúng / Tổng số dòng đã soạn × 100
- Thời gian từ cửa nhận đến sẵn sàng (giờ) = Thời điểm hàng sẵn sàng để soạn − Thời điểm nhận hàng
- Chi phí kho mỗi dòng hàng = Tổng chi phí vận hành kho / Số dòng hàng đã xuất

Lập hồ sơ hoạt động theo ngày, giờ, mã hàng và loại đơn để biết kho phải xử lý gì. Đi theo hàng từ cửa nhận tới cửa xuất, ghi lại quãng di chuyển, thời gian chờ và các lần xử lý lặp. Kiểm tra hàng quay nhanh có nằm gần cửa xuất và ở tầm lấy thuận tiện không.

### Lưu ý khi phân tích

- **Tính năng suất theo từng hoạt động**; một con số bình quân cho cả kho che mất khác biệt.
- **Độ chính xác theo đơn luôn thấp hơn theo dòng**; khi so với chuẩn bên ngoài phải cùng mức đếm.
- **Chỉ tính giờ công trực tiếp** cho năng suất soạn hàng, nhưng theo dõi riêng tỷ lệ giờ gián tiếp.
- **Năng suất cao đi kèm độ chính xác thấp** chỉ chuyển chi phí sang dịch vụ khách hàng và hàng trả.

### Định dạng kết quả đầu ra

Biểu đồ đường đặt chỉ số sản lượng cạnh chỉ số giờ công theo ngày trong tuần. Kèm sơ đồ kho có đường di chuyển và tốc độ quay của mã hàng, và bảng năng suất, độ chính xác, chi phí theo hoạt động.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Giờ công gần như không đổi trong khi sản lượng chênh nhau tới 75%"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): số dòng hàng xuất thấp nhất vào thứ 4 (chỉ số 76) và cao nhất vào thứ 7 (chỉ số 133), chênh nhau 75%, trong khi giờ công chỉ dao động từ 97 đến 106. Năng suất soạn hàng bình quân 62 dòng mỗi giờ, độ chính xác 99,2% theo dòng, thời gian từ cửa nhận đến sẵn sàng 9 giờ, chi phí 7.400 đồng mỗi dòng.

Giờ công phẳng trên nền sản lượng biến động nghĩa là thừa người ngày thấp điểm và làm thêm giờ ngày cao điểm. Thời gian từ cửa nhận đến sẵn sàng dài có thể tạo ra hết hàng trên hệ thống trong khi hàng đã ở trong kho. Di chuyển thường là phần lớn nhất của soạn hàng thủ công, nên bố trí lại vị trí và gom đơn thường mang lại kết quả mà không cần vốn.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, vận hành kho thuộc quy trình Fulfill.[28]
- Một bản tóm tắt khảo sát của WERC ghi mức của nhóm kho dẫn đầu: độ chính xác soạn hàng từ 99,68% trở lên tính theo đơn, thời gian từ cửa nhận đến sẵn sàng dưới 3,5 giờ.[36] Đây là số liệu qua nguồn thứ cấp, khảo sát chủ yếu tại Hoa Kỳ, chỉ nên dùng làm định hướng.
- Thị trường bưu chính Việt Nam đạt khoảng 4,1 tỷ bưu gửi năm 2025, hơn 90% là hàng hóa;[50] kho phục vụ thương mại điện tử có nhiều đơn ít dòng, nên năng suất theo dòng không so được với kho phục vụ kênh truyền thống.

### Kỹ thuật nâng cao

Tối ưu vị trí lưu trữ theo tốc độ quay và các mã hàng hay đi cùng nhau, chạy lại theo quý. Dự báo sản lượng theo giờ để lập lịch ca, và mô phỏng phương án tự động hóa trên hồ sơ đơn dự kiến của ba năm tới thay vì hồ sơ hiện tại.

### Hành động cải thiện chỉ số

1. Chuyển hàng quay nhanh về gần cửa xuất và rà soát vị trí ít nhất mỗi quý.
2. Áp dụng soạn theo lô, theo khu hoặc theo đợt tùy hồ sơ đơn.
3. Lập lịch lao động theo sản lượng dự báo và đào tạo chéo.
4. Dùng quét mã vạch để xác nhận cất hàng, soạn hàng; hẹn giờ cửa nhận để dàn đều công việc.

## PT 23. Kiểm soát và tối ưu tồn kho

Tên tiếng Anh: Inventory Control and Optimization Analysis

### Mục tiêu phân tích

Xác định doanh nghiệp có giữ đúng hàng ở đúng nơi hay không, nâng độ chính xác sổ sách, giảm hàng thừa và lỗi thời, và giữ mức phục vụ mục tiêu với ít vốn lưu động hơn.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Tồn kho theo mã hàng, địa điểm, tuổi, giá trị | Theo ngày hoặc tuần | WMS, ERP |
| Lịch sử nhu cầu và sai số dự báo | Theo mã hàng, địa điểm, tuần | APS, ERP |
| Thời gian đặt hàng thực tế của từng lần nhận | Theo dòng đơn mua | ERP |
| Chính sách: tồn kho an toàn, điểm đặt hàng lại, lượng đặt | Theo mã hàng, địa điểm | APS, ERP |
| Kết quả kiểm kê luân phiên và điều chỉnh | Theo vị trí, lần kiểm | WMS, kiểm kê |
| Hết hàng, đơn nợ, hàng xóa sổ | Theo mã hàng, ngày | ERP, kế toán |

### Cách tính

- Vòng quay tồn kho = Giá vốn hàng bán / Tồn kho bình quân theo giá vốn
- Tồn kho an toàn = Z × √(Thời gian đặt hàng bình quân × Độ lệch chuẩn nhu cầu² + Nhu cầu bình quân² × Độ lệch chuẩn thời gian đặt hàng²)
- Điểm đặt hàng lại = Nhu cầu bình quân × Thời gian đặt hàng bình quân + Tồn kho an toàn
- Độ chính xác sổ sách tồn kho (%) = Số vị trí có số đếm khớp sổ sách trong dung sai / Số vị trí được đếm × 100

Kiểm tra độ chính xác sổ sách trước khi phân tích mức tồn. Phân nhóm mã hàng theo giá trị (A, B, C) và độ biến động (X, Y, Z), tính vòng quay và số ngày tồn theo nhóm và địa điểm. Tính lại tồn kho an toàn theo công thức, so với mức đang đặt, rồi xác định phần thừa và phần thiếu so với chính sách.

### Lưu ý khi phân tích

- **Hệ số Z ứng với mức phục vụ theo chu kỳ**, tức xác suất không hết hàng trong một chu kỳ đặt hàng, không phải tỷ lệ đáp ứng. Muốn đặt mục tiêu theo tỷ lệ đáp ứng phải dùng cách tính khác có xét lượng thiếu kỳ vọng.[44]
- **Công thức giả định** nhu cầu và thời gian đặt hàng độc lập, gần phân phối chuẩn và cùng đơn vị thời gian. Với nhu cầu ngắt quãng, công thức không còn đáng tin.
- **Dung sai của độ chính xác sổ sách** phải được ghi rõ theo nhóm hàng.
- **Vòng quay cao đi kèm hết hàng thường xuyên** là thiếu đầu tư, không phải hiệu quả.

### Định dạng kết quả đầu ra

Biểu đồ thanh hai chiều cho thấy phần tồn kho thừa hoặc thiếu so với mức chính sách theo nhóm hàng. Kèm bảng vòng quay, số ngày tồn, độ chính xác và tỷ lệ hết hàng, cùng biểu đồ tuổi tồn kho.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Tồn kho thừa ở nhóm C nhưng thiếu ở nhóm A"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): tồn kho bình quân 476 tỷ đồng trên giá vốn 2.800 tỷ, vòng quay 5,9 lần, tương đương 62 ngày. So với mức chính sách, nhóm giá trị thấp, biến động (CZ) thừa 21 tỷ, nhóm CX thừa 9 tỷ và nhóm BY thừa 4 tỷ, trong khi nhóm giá trị cao AZ thiếu 11 tỷ và AX thiếu 6 tỷ; tính ròng thừa 17 tỷ. Với một mã hàng có nhu cầu bình quân 400 đơn vị mỗi ngày (độ lệch chuẩn 120), thời gian đặt hàng 9 ngày (độ lệch chuẩn 2 ngày) và Z bằng 1,65, tồn kho an toàn là khoảng 1.450 đơn vị và điểm đặt hàng lại là 5.050. Nếu độ lệch chuẩn thời gian đặt hàng giảm còn 1 ngày, tồn kho an toàn còn khoảng 890 đơn vị, giảm 39%.

Vừa thừa vừa thiếu cùng lúc là vấn đề cơ cấu: tổng tồn kho có thể đủ nhưng nằm sai mã hàng hoặc sai địa điểm. Con số ròng 17 tỷ che mất việc 34 tỷ đang thừa ở nhóm B, C còn 17 tỷ đang thiếu ở nhóm A, nơi mỗi lần hết hàng mất nhiều doanh thu nhất. Ví dụ tồn kho an toàn cho thấy giảm biến động giao hàng của nhà cung cấp (PT 20) có thể giải phóng vốn nhiều hơn một cải thiện nhỏ về dự báo.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, tồn kho thuộc quy trình Fulfill và Plan; số ngày tồn kho là một thành phần của chu kỳ tiền mặt (AM.1.1).[28]
- Năm 2026, thời gian vận chuyển quốc tế kéo dài do tàu đi vòng,[16] làm cả thời gian đặt hàng bình quân lẫn độ biến động của nó tăng với nguyên liệu nhập khẩu; hai tham số này cần được cập nhật trong hệ thống.
- Chưa có số liệu công khai về vòng quay tồn kho theo ngành hay độ chính xác sổ sách tồn kho tại Việt Nam.

### Kỹ thuật nâng cao

Tối ưu tồn kho đa cấp, tức đặt tồn kho an toàn đồng thời cho nhà máy, trung tâm phân phối và điểm bán thay vì từng cấp riêng lẻ. Dùng mô phỏng trên phân phối nhu cầu thực nghiệm cho nhóm hàng ngắt quãng, nơi công thức giải tích không áp dụng được.

### Hành động cải thiện chỉ số

1. Kiểm kê luân phiên theo nhóm A, B, C và sửa nguyên nhân gốc của chênh lệch.
2. Đặt lại tồn kho an toàn và điểm đặt hàng lại theo nhóm, cập nhật định kỳ theo sai số dự báo và thời gian đặt hàng thực tế.
3. Lập kế hoạch thanh lý hàng lỗi thời và dừng bổ sung; rà soát danh mục để loại mã hàng chậm, không sinh lời.
4. Gom hàng quay chậm về một điểm để gộp biến động nhu cầu, và xem xét hàng thừa, thiếu hằng tháng trong S&OP.

## PT 24. Chi phí vận tải và hiệu suất nhà vận chuyển

Tên tiếng Anh: Transportation Cost and Carrier Performance Analysis

### Mục tiêu phân tích

Đánh giá vận tải có cho dịch vụ đáng tin với chi phí cạnh tranh hay không, và tìm khoản tiết kiệm từ định tuyến, chọn phương thức, gom tải, quản lý nhà vận chuyển và công nghệ.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Chuyến hàng: điểm đi, điểm đến, ngày, phương thức, nhà vận chuyển, trọng lượng, thể tích | Theo chuyến | TMS |
| Hóa đơn cước, giá hợp đồng, phụ phí | Theo chuyến, loại phí | TMS, kế toán |
| Tải trọng xe, quãng đường, quãng đường chạy rỗng | Theo chuyến | TMS, định vị xe |
| Giao đúng khung giờ, khiếu nại, hư hỏng, chậm trễ | Theo chuyến | TMS, CRM |
| Vận chuyển gấp và nguyên nhân | Theo chuyến | TMS, ERP |

### Cách tính

- Cước trên tấn-km = Tổng cước vận tải / Tổng của (Số tấn × Số km) từng chuyến
- Mức sử dụng tải trọng (%) = Tải thực tế / Sức chở của xe × 100, tính theo giới hạn chạm trước giữa trọng lượng và thể tích
- Tỷ lệ chạy rỗng (%) = Số km chạy không tải / Tổng số km × 100
- Tỷ trọng vận chuyển gấp (%) = Cước vận chuyển gấp / Tổng cước vận tải × 100

Dựng bảng nền cước theo tuyến, phương thức, nhà vận chuyển, khách hàng và loại phí, tách luồng đầu vào, điều chuyển và đầu ra. So nhà vận chuyển về giao đúng giờ, khiếu nại, tỷ lệ nhận chuyến và cước trên cùng tuyến. Đối chiếu hóa đơn cước với hợp đồng để tìm phí trùng hoặc phụ phí tránh được.

### Lưu ý khi phân tích

- **Cước tăng có thể do giá, khối lượng, quãng đường, phương thức hoặc cơ cấu tải**; phải tách các tác động này trước khi đàm phán.
- **Nhà vận chuyển rẻ nhất** có thể là đắt nhất sau khi cộng chậm trễ, khiếu nại và tồn kho an toàn.
- **Phụ phí cao** thường có nguyên nhân ở phía chủ hàng, như chờ bốc xếp hoặc dữ liệu sai.
- **Phụ phí nhiên liệu** nên theo dõi thành dòng riêng để so cước cơ bản giữa các kỳ.

### Định dạng kết quả đầu ra

Biểu đồ thanh ngang có đường mục tiêu cho mức sử dụng tải trọng theo tuyến. Kèm bản đồ tuyến có sản lượng, cước và mức dịch vụ, thẻ điểm nhà vận chuyển và thác nước cơ hội tiết kiệm theo đòn bẩy.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Ba tuyến chưa đạt 80% tải trọng xe"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): tổng cước 150 tỷ đồng mỗi năm cho 96.000 tấn với quãng đường bình quân theo tấn là 420 km, tức khoảng 3.720 đồng mỗi tấn-km. Ba tuyến chưa đạt mục tiêu 80% tải trọng: nội vùng phía Nam 69%, Bắc đi miền Trung 64% và Nam đi Tây Nguyên 58%. Tỷ lệ chạy rỗng 31%; vận chuyển gấp chiếm 9% tổng cước.

Tải trọng thấp đi cùng tần suất giao dày gợi ý đòn bẩy chính là chính sách đặt hàng và lịch giao chứ không phải giá cước. Vận chuyển gấp lặp lại trên cùng nhóm hàng thường phản ánh vấn đề dự báo, tồn kho hoặc nhà cung cấp. Tỷ lệ chạy rỗng cao trên tuyến đi Tây Nguyên là cơ hội tìm hàng chiều về.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, vận tải thuộc quy trình Fulfill. Tấn-km cũng là đơn vị hoạt động dùng để tính phát thải vận tải theo khung thống nhất với ISO 14083.[37]
- Theo khối lượng hàng hóa vận chuyển tại Việt Nam, đường bộ chiếm khoảng 74,7%, đường thủy nội địa 20,1%, đường biển 5,06% và đường sắt 0,19%.[1]
- Nhiên liệu chiếm khoảng 30-40% chi phí vận hành của doanh nghiệp vận tải;[16] năm 2026 chi phí logistics tăng trở lại[17] và cước container lạnh là gánh nặng với ngành thủy sản.[45]
- Chưa có số liệu công khai, cập nhật về tỷ lệ xe chạy rỗng tại Việt Nam.

### Kỹ thuật nâng cao

Tối ưu tuyến và gom tải hằng ngày bằng thuật toán trên hệ thống vận tải, có ràng buộc khung giờ cấm tải. Dùng dữ liệu định vị để đo thời gian chờ tại kho và tại điểm giao, rồi đưa vào thẻ điểm của cả nhà vận chuyển lẫn kho.

### Hành động cải thiện chỉ số

1. Gom chuyến, đặt ngày giao cố định hoặc cỡ đơn tối thiểu theo khu vực.
2. Mời thầu lại các tuyến lớn và cân đối giữa hợp đồng dài hạn với thuê theo chuyến.
3. Chuyển sang phương thức rẻ hơn như đường thủy hoặc đường sắt ở nơi thời gian cho phép.
4. Giảm chờ tại cửa kho bằng hẹn giờ và xếp hàng trước; tìm hàng chiều về để giảm chạy rỗng.

## PT 25. An toàn lao động

Tên tiếng Anh: Workplace Safety Performance Analysis

### Mục tiêu phân tích

Đánh giá hiệu lực của chính sách, đào tạo, ứng phó sự cố và văn hóa an toàn tại kho, nhà máy và vận tải, và nhận diện các nguy cơ dễ gây thương tích nghiêm trọng nhất.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Tai nạn, thương tích, suýt xảy ra, hư hại tài sản | Theo sự kiện | EHS, sổ tai nạn |
| Giờ làm việc, gồm lao động thời vụ và nhà thầu | Theo địa điểm, bộ phận, tháng | HRM, chấm công |
| Hồ sơ đào tạo và chứng chỉ an toàn | Theo người | HRM, đào tạo |
| Biên bản kiểm tra, đánh giá, hành động khắc phục | Theo đợt | EHS, biên bản |
| Thâm niên và loại hợp đồng của người bị nạn | Theo sự kiện | HRM |

### Cách tính

- TRIR = Số ca phải ghi nhận × 200.000 / Tổng số giờ làm việc
- LTIFR = Số ca thương tích mất thời gian × 1.000.000 / Tổng số giờ làm việc
- DART = (Số ca nghỉ việc + Số ca hạn chế hoặc chuyển việc) × 200.000 / Tổng số giờ làm việc
- Tỷ lệ đào tạo an toàn còn hiệu lực (%) = Số người có đào tạo bắt buộc còn hiệu lực / Số người cần đào tạo × 100

TRIR (Total Recordable Incident Rate) là tần suất ca phải ghi nhận trên 200.000 giờ, tương đương 100 lao động toàn thời gian trong một năm;[42] LTIFR (Lost Time Injury Frequency Rate) tính trên một triệu giờ; DART (Days Away, Restricted or Transferred) đo các ca nặng hơn. Đối chiếu sổ tai nạn với hồ sơ y tế, bảo hiểm và bảo trì để kiểm tra độ đầy đủ, rồi phân tích theo địa điểm, công việc, thiết bị, giờ, thâm niên và loại hợp đồng.

### Lưu ý khi phân tích

- **Tần suất thấp đi kèm ít báo cáo suýt xảy ra** có thể là báo cáo thiếu chứ không phải vận hành an toàn.
- **Mẫu số giờ làm việc nhỏ** làm tần suất dao động mạnh; dùng số 12 tháng cuốn chiếu.
- **Phải gồm lao động thời vụ và nhà thầu** ở cả tử số lẫn mẫu số.
- **Tần suất giảm không chứng minh nguy cơ nghiêm trọng đã được kiểm soát**; các nguy cơ này cần được rà soát riêng. Chỉ số mức độ nghiêm trọng không có định nghĩa chuẩn chung, nếu dùng phải tự định nghĩa.

### Định dạng kết quả đầu ra

Biểu đồ cột tần suất ca phải ghi nhận theo nhóm thâm niên. Kèm bảng chỉ số dẫn trước và chỉ số kết quả, bản đồ nhiệt sự cố theo địa điểm, hoạt động, ca và sổ nguy cơ nghiêm trọng có trạng thái kiểm soát.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Lao động dưới 6 tháng có tần suất tai nạn cao gấp hơn ba lần nhóm 1-3 năm"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): trong 12 tháng có 14 ca phải ghi nhận trên 1.250.000 giờ làm việc, TRIR là 2,2. Có 6 ca mất thời gian, LTIFR là 4,8; cộng 4 ca hạn chế công việc, DART là 1,6. Nhóm lao động dưới 6 tháng có tần suất 5,1, cao gấp hơn ba lần nhóm 1-3 năm (1,6). Cả năm chỉ có 38 báo cáo suýt xảy ra.

Tần suất cao ở người mới chỉ về điểm yếu trong hội nhập và giám sát, nhất là với lao động thời vụ mùa cao điểm. Chưa tới ba báo cáo suýt xảy ra cho mỗi ca thật là quá ít để tin rằng nguy cơ đang được nhìn thấy. Hành động an toàn quá hạn là dấu hiệu rõ rằng sản lượng đang được đặt trước an toàn.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, an toàn lao động là chủ đề xuyên suốt thuộc quy trình Orchestrate.[28]
- Năm 2025 cả nước xảy ra 7.004 vụ tai nạn lao động; trong khu vực có quan hệ lao động, 508 người chết và 1.631 người bị thương nặng.[20] Sáu tháng đầu năm 2026 có 3.415 vụ và 391 người chết.[23]
- Chỉ khoảng 17,52% doanh nghiệp thực hiện báo cáo tai nạn lao động,[22] nên Việt Nam chưa có tần suất chuẩn theo giờ làm việc để so sánh.
- Tham khảo quốc tế: Cục Thống kê Lao động Hoa Kỳ ghi tần suất ca phải ghi nhận của khu vực tư nhân Hoa Kỳ năm 2025 là 2,3 trên 100 lao động toàn thời gian.[43] Khác hệ thống báo cáo, chỉ dùng làm định hướng.

### Kỹ thuật nâng cao

Dùng camera và thị giác máy tính để phát hiện tình huống người đi bộ vào vùng xe nâng, không đội mũ, chất hàng quá cao, biến chúng thành chỉ số dẫn trước theo ca. Phân tích văn bản tự do trong báo cáo sự cố để gom nguyên nhân hệ thống.

### Hành động cải thiện chỉ số

1. Xử lý nguy cơ nghiêm trọng trước, ưu tiên loại bỏ và biện pháp kỹ thuật hơn cảnh báo và đồ bảo hộ.
2. Tách luồng người đi bộ và xe trong kho, bãi.
3. Đào tạo theo công việc trước khi bắt đầu làm, kể cả với nhà thầu và lao động thời vụ.
4. Khuyến khích báo cáo suýt xảy ra không quy lỗi và thông báo lại việc đã làm.

## PT 26. Hoạch định sản xuất và công suất

Tên tiếng Anh: Production Planning and Capacity Analysis

### Mục tiêu phân tích

Đánh giá kế hoạch sản xuất có dùng công suất hiệu quả, khớp nhu cầu và đủ ổn định để thực hiện hay không, và nhận diện điểm nghẽn, lãng phí cùng cơ hội cải thiện lịch sản xuất.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Kế hoạch, lịch và sản lượng thực tế | Theo chuyền, mã hàng, ngày | APS, MES |
| Dự báo nhu cầu và đơn hàng | Theo mã hàng, tuần | APS, OMS |
| Lịch ca, tốc độ chuẩn, công suất khả dụng | Theo công đoạn | MES |
| Thời gian chuyển đổi, cỡ lô, quy tắc xếp thứ tự | Theo chuyền, mã hàng | MES, kế hoạch sản xuất |
| Dừng máy, phế phẩm, thiếu nguyên liệu | Theo sự kiện | MES, ERP |
| Thay đổi lịch trong giai đoạn đã chốt | Theo lệnh sản xuất | APS, ERP |

### Cách tính

- Tải công suất (%) = Công suất cần / Công suất khả dụng × 100, với Công suất cần (giờ) = Sản lượng kế hoạch / Tốc độ chuẩn mỗi giờ + Tổng giờ chuyển đổi
- Mức thực hiện lịch (%) = Tổng của Nhỏ nhất (Kế hoạch; Thực tế) theo từng mã hàng / Tổng sản lượng kế hoạch × 100
- Độ ổn định lịch (%) = (1 − Số lệnh bị đổi trong giai đoạn đã chốt / Tổng số lệnh trong giai đoạn đã chốt) × 100
- Nhịp sản xuất = Thời gian sản xuất khả dụng / Nhu cầu của khách hàng

So công suất cần với công suất khả dụng theo công đoạn và kỳ. Công đoạn có tải cao nhất là điểm nghẽn; xác nhận bằng quan sát hàng chờ trước công đoạn đó. Phân bổ sản lượng mất cho dừng máy, chạy chậm, chuyển đổi, chất lượng, thiếu nguyên liệu và kế hoạch.

### Lưu ý khi phân tích

- **Hai khái niệm dễ lẫn**: mức sử dụng là giờ thực chạy chia giờ khả dụng; hiệu suất là giờ chuẩn của sản lượng đạt được chia giờ thực chạy. Công suất định mức bằng giờ khả dụng nhân cả hai.
- **Mức thực hiện lịch tính theo từng mã hàng**: sản xuất vượt một mã không được bù cho mã thiếu.
- **Cải thiện công đoạn không phải điểm nghẽn** chỉ làm tăng hàng dở dang, không tăng sản lượng.
- **Mức sử dụng cao đi kèm thành phẩm tăng** là sản xuất thừa, không phải kết quả tốt.

### Định dạng kết quả đầu ra

Biểu đồ thanh ngang tải công suất theo công đoạn có đường 100%. Kèm xu hướng mức thực hiện và độ ổn định lịch, Pareto tổn thất công suất và bảng kịch bản.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Chiết rót là điểm nghẽn với tải 104% công suất khả dụng"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): công đoạn chiết rót có tải 104% công suất khả dụng, trong khi phối trộn 78%, đóng gói 86% và dán nhãn 69%. Mức thực hiện lịch là 88%; độ ổn định lịch trong giai đoạn đã chốt là 71%. Với 7,5 giờ sản xuất khả dụng mỗi ca và nhu cầu 18.000 chai mỗi ca, nhịp sản xuất là 1,5 giây mỗi chai.

Tải trên 100% ở điểm nghẽn nghĩa là kế hoạch không khả thi và đơn trễ là điều chắc chắn. Mức thực hiện thấp cùng độ ổn định thấp chỉ về hoạch định; nếu lịch ổn định mà vẫn không đạt thì vấn đề ở thực thi. Điểm nghẽn ở đây cũng là chuyền có OEE thấp nhất (PT 15), nên nâng mức sẵn sàng của chiết rót có giá trị hơn mọi đầu tư ở công đoạn khác.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, hoạch định sản xuất thuộc quy trình Plan và thực hiện sản xuất thuộc Transform.[28] Các khái niệm mức sử dụng, hiệu suất và công suất định mức dùng theo giáo trình quản trị vận hành và chuỗi cung ứng hiện hành.[44]
- Chỉ số sản xuất công nghiệp 11 tháng năm 2026 tăng 13,0%, ngành chế biến, chế tạo tăng 13,7%;[27] nhiều nhà máy đang chạy sát công suất, nên điểm nghẽn lộ ra rõ hơn.
- Chưa có số liệu công khai về mức thực hiện lịch sản xuất tại doanh nghiệp Việt Nam.

### Kỹ thuật nâng cao

Chia tầm nhìn kế hoạch thành ba vùng: đã chốt, linh hoạt có điều kiện và dự báo, kèm quy tắc phê duyệt thay đổi cho từng vùng. Dùng lập lịch hữu hạn theo điểm nghẽn có tối ưu thứ tự chuyển đổi, sau khi tốc độ chuẩn và quy trình công nghệ trong hệ thống đã chính xác.

### Hành động cải thiện chỉ số

1. Lập lịch quanh điểm nghẽn và bảo vệ nó khỏi thiếu nguyên liệu, dừng máy.
2. Rút ngắn thời gian chuyển đổi để cỡ lô nhỏ trở nên kinh tế.
3. Kiểm tra nguyên liệu sẵn có trước khi phát hành lịch.
4. Đào tạo chéo người vận hành, phê duyệt chuyền thay thế cho sản phẩm trọng yếu và giữ một kế hoạch dự phòng sản xuất bằng văn bản.

## PT 27. Hoạch định phân phối và mức dịch vụ

Tên tiếng Anh: Distribution Planning and Service Analysis

### Mục tiêu phân tích

Đánh giá kế hoạch phân phối có đặt hàng ở đúng nơi, đúng lúc để đáp ứng yêu cầu khách hàng với chi phí hợp lý hay không, và hệ thống phân phối có phản ứng kịp với thay đổi của nhu cầu không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Kế hoạch phân phối, quy tắc bổ sung, lệnh điều chuyển | Theo mã hàng, trung tâm, tuần | APS, ERP |
| Đơn hàng, cam kết giao, ngày giao thực tế | Theo đơn, khách hàng | OMS, TMS |
| Tồn kho và nhu cầu theo trung tâm phân phối | Theo mã hàng, tuần | WMS, ERP |
| Chi phí xử lý đơn, kho, vận tải, hàng trả theo khách hàng | Theo khách hàng, kênh | Kế toán, TMS |
| Tuyến, lịch, tần suất giao và cỡ mỗi lần giao | Theo tuyến, điểm giao | TMS |
| Điều chuyển khẩn và giao từ trung tâm không được gán | Theo lệnh | WMS, ERP |

### Cách tính

- Mức dịch vụ giao hàng (%) = Số đơn giao trong khung đã cam kết / Tổng số đơn đã giao × 100
- Chi phí phục vụ một khách hàng = Xử lý đơn + Kho + Vận tải + Hàng trả + Dịch vụ được phân bổ cho khách hàng đó
- Tỷ lệ đáp ứng từ trung tâm được gán (%) = Số dòng hàng xuất từ trung tâm được gán / Tổng số dòng hàng × 100
- Mức tuân thủ kế hoạch phân phối (%) = Số lệnh bổ sung xuất đúng kế hoạch / Tổng số lệnh bổ sung theo kế hoạch × 100

Ghi lại quy tắc: nhu cầu được phân cho trung tâm nào, bổ sung được kích hoạt thế nào, ràng buộc nào được xét. Đo dịch vụ và chi phí theo vùng, kênh và khách hàng, rồi đặt hai chỉ số lên cùng một biểu đồ để tìm nơi cần đổi chính sách.

### Lưu ý khi phân tích

- **Chi phí phục vụ nên phân bổ theo hoạt động** (số đơn, số dòng, số điểm giao, quãng đường), không chia đều theo doanh thu.
- **Tỷ lệ đáp ứng từ trung tâm được gán thấp trong khi tổng tồn kho đủ** là vấn đề phân bổ hàng, không phải thiếu hàng.
- **Dịch vụ cao với chi phí cao** có thể hợp lý cho khách hàng chiến lược, nhưng phải là lựa chọn được nói rõ.
- **So chi phí phục vụ với biên lợi nhuận gộp của khách hàng**, không chỉ với doanh thu.

### Định dạng kết quả đầu ra

Biểu đồ phân tán bốn ô đặt từng vùng theo chi phí phục vụ và mức dịch vụ. Kèm bảng hiệu suất phân phối theo trung tâm và bản đồ luồng giao chéo, điều chuyển khẩn.

Tiêu đề hình mẫu (viết thành kết luận, không viết thành tên biểu đồ): "Tây Nguyên vừa đắt nhất vừa có mức giao đúng cam kết thấp nhất"

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Tiêu dùng Minh Họa, số giả định): nội thành có chi phí phục vụ 4,2% doanh thu và giao đúng cam kết 97%; Tây Nguyên có chi phí 9,6% và mức dịch vụ 86%, là vùng duy nhất vừa đắt vừa kém rõ rệt. Miền Tây đắt (7,8%) và dịch vụ 91%. Tỷ lệ đáp ứng từ trung tâm được gán là 91%; mức tuân thủ kế hoạch phân phối 84%.

Tây Nguyên có cỡ mỗi lần giao nhỏ trên quãng đường dài và xe chạy non tải (PT 24), nên giải pháp là đổi tần suất giao và cỡ đơn tối thiểu chứ không phải thêm xe. Điều chuyển khẩn thường xuyên cho thấy quy tắc bổ sung không phản ánh nhu cầu thực. Phản ứng chậm sau thay đổi nhu cầu thường do chu kỳ kế hoạch cố định hoặc thiếu tầm nhìn tồn kho giữa các địa điểm.

### Tham chiếu và bối cảnh Việt Nam

- Theo SCOR DS, hoạch định phân phối thuộc quy trình Fulfill và tác động trực tiếp tới đơn hàng khách hàng hoàn hảo (RL.1.1).[29]
- Thương mại điện tử đạt khoảng 31 tỷ USD năm 2025, tăng 25,5%,[18] làm tăng số điểm giao nhỏ và đẩy chi phí chặng cuối lên; chi phí phục vụ theo kênh trở thành dữ liệu cần cho định giá.
- Mục tiêu quốc gia là đưa chi phí logistics xuống 12-15% GDP vào năm 2035,[1] trong đó phân phối nội địa bằng đường bộ là phần chi phí lớn.
- Chưa có số liệu công khai về chi phí phục vụ theo kênh tại Việt Nam.

### Kỹ thuật nâng cao

Giữ lại một phần hàng ở cấp trung tâm cho nhóm sản phẩm bất định và chỉ triển khai xuống vùng khi nhu cầu rõ hơn. Rút ngắn chu kỳ kế hoạch cho nhóm hàng biến động và dùng mô hình chi phí phục vụ cập nhật hằng tháng để hỗ trợ định giá, điều khoản thương mại.

### Hành động cải thiện chỉ số

1. Cập nhật phân bổ trung tâm và tham số bổ sung theo nhu cầu hiện tại.
2. Đặt tần suất giao và cỡ đơn tối thiểu theo khu vực và phân khúc khách hàng.
3. Chia sẻ kết quả chi phí phục vụ với kinh doanh để hỗ trợ định giá và điều khoản.
4. Theo dõi dịch vụ, chi phí và mức tuân thủ kế hoạch cùng nhau để không cải thiện chỉ số này bằng cách hy sinh chỉ số khác.
