Số trong mục "Ví dụ minh họa", "Hình mẫu" và "Ví dụ truy vết" là **số giả định** của Công ty Hóa chất Minh Họa, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Sản xuất và tối ưu quy trình: dòng 21-24
- Cây chỉ số nhóm A: Sản xuất và tối ưu quy trình: dòng 25-68
- PT 01. Hệ số sử dụng công suất và hiệu suất vận hành (Capacity Utilization and Efficiency Metrics): dòng 69-133
- PT 02. Tiêu thụ năng lượng và cơ cấu chi phí năng lượng (Energy Consumption and Cost Structure Analysis): dòng 134-198
- PT 03. Hiệu suất sản phẩm và giảm thiểu chất thải (Product Yield and Waste Minimization Analysis): dòng 199-262
- PT 04. Hiệu quả và vòng đời xúc tác (Catalyst Efficiency and Lifecycle Analysis): dòng 263-325
- PT 05. Linh hoạt quy mô sản xuất và tối ưu cỡ mẻ (Production Scale Flexibility and Batch Size Optimization): dòng 326-388
- PT 06. Độ tin cậy thiết bị và chi phí bảo trì (Asset Reliability and Maintenance Cost Analysis): dòng 389-453
- PT 07. Chi phí xử lý và thải bỏ nước thải (Wastewater Treatment and Disposal Cost Analysis): dòng 454-517
- PT 08. Hiệu suất phản ứng và tối ưu điều kiện phản ứng (Chemical Reaction Yield and Optimization Study): dòng 518-581
- PT 09. Độ bền vận hành của quy trình nhiệt độ cao, áp suất cao (High-Temperature and High-Pressure Process Resilience Analysis): dòng 582-646
- PT 10. Hiệu quả và chi phí quy trình polyme hóa (Polymerization Process Efficiency and Cost Analysis): dòng 647-709

# Nhóm A: Sản xuất và tối ưu quy trình

**Câu hỏi của nhóm:** Mỗi tấn nguyên liệu, mỗi kWh năng lượng và mỗi giờ thiết bị đang tạo ra bao nhiêu sản phẩm đạt chuẩn?

## Tổng quan nhóm Sản xuất và tối ưu quy trình

Mười phân tích trong nhóm này trả lời câu hỏi: nhà máy đang chạy bao nhiêu phần trăm công suất, tốn bao nhiêu năng lượng và nguyên liệu cho mỗi tấn sản phẩm đạt chuẩn, thiết bị có tin cậy không, và chất thải, nước thải đang ngốn bao nhiêu tiền. Đây là nhóm nền tảng: mọi phân tích về giá thành, biên lợi nhuận và phát thải phía sau đều bắt đầu từ dữ liệu vận hành nhà máy.

## Cây chỉ số nhóm A: Sản xuất và tối ưu quy trình

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Giá thành mỗi tấn [sản phẩm đạt chuẩn]
  - Chi phí biến đổi
    - Nguyên liệu, xúc tác [PT 03, 04, 08, 10]
    - (+) Năng lượng [PT 02]
    - (+) Nước thải, chất thải [PT 07]
  - (+) Chi phí cố định
    - Bảo trì, khấu hao [PT 06, 09]
    - (+) Nhân công, chung
  - (÷) Sản lượng đạt chuẩn
    - Hệ số công suất [PT 01, 05]
    - (×) Hiệu suất sản phẩm [PT 03, 08]

Yếu tố bao quanh: Cỡ mẻ, linh hoạt [PT 05]; Thiết bị cao áp [PT 09]; Polyme hóa [PT 10].

### Đọc cây chỉ số này thế nào

Gốc của cây là **giá thành mỗi tấn sản phẩm đạt chuẩn**, chỉ số gom cả chi phí lẫn khả năng vận hành. Chỉ số này bằng **tổng chi phí biến đổi và chi phí cố định chia cho sản lượng đạt chuẩn**. Chi phí biến đổi gồm nguyên liệu và xúc tác (PT 03, 04, 08, 10), năng lượng (PT 02) và xử lý nước thải, chất thải (PT 07). Chi phí cố định gồm bảo trì, khấu hao (PT 06, 09) và nhân công. Sản lượng đạt chuẩn bằng **hệ số sử dụng công suất × hiệu suất sản phẩm** (PT 01, 03, 05, 08). Vì chi phí cố định của nhà máy hóa chất rất lớn, mỗi điểm phần trăm công suất mất đi làm giá thành tăng nhanh hơn người ta thường nghĩ.

**Ví dụ truy vết (minh họa).** Giá thành mỗi tấn NPK của Công ty Hóa chất Minh Họa tăng từ 9,0 triệu lên 9,6 triệu đồng dù giá nguyên liệu không đổi. Đi xuống cây, tổng chi phí cố định của dây chuyền giữ nguyên ở 216 tỷ đồng mỗi năm, nhưng sản lượng đạt chuẩn giảm từ 240.000 xuống 192.000 tấn vì hệ số công suất giảm từ 80% xuống 64% (PT 01), làm chi phí cố định mỗi tấn tăng từ 0,9 triệu lên 1,125 triệu đồng. Phần còn lại, khoảng 0,375 triệu đồng mỗi tấn, đến từ năng lượng sấy tăng khi máy chạy ngắt quãng. Kết luận: việc cần làm nằm ở lịch sản xuất và bảo trì máy tạo hạt (PT 06), không nằm ở đàm phán giá nguyên liệu.

### Dữ liệu của nhóm nằm ở đâu

Tên phần mềm chỉ là ví dụ phổ biến tại Việt Nam, không phải khuyến nghị sản phẩm.

| Hệ thống | Dùng cho PT | Ví dụ |
|---|---|---|
| Điều hành sản xuất (MES) | 01, 02, 03, 04, 05, 06, 08, 10 | MES nội bộ, AVEVA MES, nhật ký ca vận hành |
| Điều khiển quá trình (DCS, historian) | 01, 02, 04, 06, 08, 09, 10 | Honeywell Experion, Yokogawa Centum, AVEVA PI, SCADA |
| Kiểm nghiệm (LIMS) | 03, 04, 05, 07, 08, 10 | LabWare, LabVantage, LIMS nội bộ, sổ kết quả phân tích |
| Hoạch định nguồn lực (ERP) | 01, 03, 04, 05, 06, 10 | SAP S/4HANA, Oracle, Odoo, Bravo, Fast |
| Kế toán, tài chính | 02, 03, 05, 07, 09, 10 | MISA, Fast Accounting, báo cáo tài chính hợp nhất |
| Năng lượng, đồng hồ đo | 01, 02, 07, 08, 10 | đồng hồ điện, hơi, khí theo phân xưởng, hóa đơn EVN |
| Bảo trì (CMMS) | 01, 04, 06, 09 | SAP PM, IBM Maximo, phần mềm bảo trì nội bộ |
| Hợp đồng, hồ sơ | 05, 06, 07, 09 | hợp đồng, hồ sơ pháp lý, bảng tính nội bộ |
| Quan trắc, chất thải, phát thải | 03, 07 | trạm quan trắc tự động, sổ chất thải nguy hại, kiểm kê khí nhà kính |
| Mua hàng, nhà cung cấp | 02, 04 | module mua hàng ERP, hồ sơ đánh giá nhà cung cấp |
| An toàn, sự cố (HSE) | 09 | phần mềm quản lý sự cố, giấy phép làm việc, sổ an toàn |
| Bán hàng, khách hàng (CRM) | 05 | Salesforce, Dynamics 365, phần mềm bán hàng nội bộ |
| R&D, phát triển sản phẩm | 08 | sổ thí nghiệm điện tử, PLM, hồ sơ dự án R&D |

## PT 01. Hệ số sử dụng công suất và hiệu suất vận hành (Capacity Utilization and Efficiency Metrics)

**Câu hỏi kinh doanh:** Dây chuyền nào đang chạy thấp hơn công suất thiết kế, và vì thiếu đơn hàng hay vì dừng máy?
**Ai dùng:** Giám đốc nhà máy, kế hoạch sản xuất, ban điều hành

### Mục tiêu phân tích

Đo mức nhà máy và từng dây chuyền đang khai thác công suất, tách phần sản lượng mất đi do dừng máy có kế hoạch, dừng máy đột xuất và do thiếu đơn hàng. Kết quả giúp xác định dây chuyền nào đang lãng phí tài sản, điểm nghẽn nằm ở đâu, và nên tăng sản lượng bằng cách giảm dừng máy hay bằng cách bán thêm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Công suất thiết kế và công suất thực tế đã kiểm chứng | Theo dây chuyền, năm | Hồ sơ kỹ thuật, ERP |
| Sản lượng thực tế, sản lượng đạt chuẩn | Theo ca, ngày, dây chuyền | MES, nhật ký ca |
| Thời gian dừng có kế hoạch và đột xuất, nguyên nhân | Theo sự kiện | DCS, historian, CMMS |
| Giờ vận hành có thể và giờ vận hành thực tế | Theo ngày, dây chuyền | DCS, historian |
| Năng lượng, nhân công theo dây chuyền | Theo tháng | Đồng hồ năng lượng, chấm công |

### Cách tính

```
Hệ số sử dụng công suất (%) = Sản lượng thực tế / Công suất thiết kế cùng kỳ × 100
Tỷ lệ dừng máy (%) = Giờ dừng / Tổng giờ có thể vận hành × 100
Suất tiêu hao = Tổng tài nguyên tiêu thụ (kWh, giờ công, tấn hơi) / Sản lượng đạt chuẩn
```

Tách phần chênh lệch giữa công suất thiết kế và sản lượng thực tế thành ba phần: dừng có kế hoạch (bảo dưỡng định kỳ), dừng đột xuất (sự cố, thiếu nguyên liệu) và chạy giảm tải (thiếu đơn hàng, điểm nghẽn). Sau đó xem xu hướng theo tháng để phát hiện tính mùa vụ, ví dụ phân bón chạy cao trước vụ.

### Lưu ý khi phân tích

- **Công suất thiết kế** có thể đã lỗi thời sau cải tạo; thống nhất dùng một con số đã kiểm chứng và ghi rõ năm.
- **Sản lượng** nên tính theo cùng một đơn vị, nhất là với hóa chất pha loãng (quy về 100% hoạt chất).
- **Số lũy kế** che mất các tháng chạy thấp; luôn xem thêm số theo tháng.
- **Hệ số cao** chưa chắc tốt nếu sản phẩm chạy ra phải tồn kho lâu hoặc bán dưới giá vốn.

### Định dạng kết quả đầu ra

Biểu đồ thanh ngang xếp hạng hệ số sử dụng công suất theo dây chuyền, có đường mục tiêu, giúp thấy ngay dây chuyền nào thấp nhất. Kèm bảng tách giờ mất theo ba nguyên nhân và bảng suất tiêu hao năng lượng, nhân công trên mỗi tấn.

**Hình mẫu (số giả định):** Phân NPK và phụ gia chuyên dụng chạy dưới 70% công suất.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, năm 2026, số giả định): dây chuyền NPK có công suất thiết kế 300.000 tấn/năm nhưng chỉ sản xuất 192.000 tấn, hệ số 64%. Trong 36 điểm phần trăm bị mất, 8 điểm do bảo dưỡng định kỳ, 12 điểm do máy tạo hạt hỏng đột xuất và 16 điểm do chạy giảm tải ngoài mùa vụ.

Phần lớn nhất (giảm tải ngoài vụ) là vấn đề thị trường và kế hoạch, cần giải bằng xuất khẩu hoặc sản phẩm trái vụ; phần do hỏng đột xuất là vấn đề bảo trì (PT 06). Tín hiệu tốt là dây chuyền chạy ổn định trên mục tiêu nội bộ mà vẫn bán hết hàng; dưới mục tiêu nhiều tháng liền là cảnh báo về giá thành.

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về hệ số sử dụng công suất theo nhà máy hoặc theo phân ngành hóa chất tại Việt Nam.
- Tham chiếu quốc tế: ngành hóa chất EU chạy khoảng 74% công suất, thấp hơn mức trung bình dài hạn;[52] các tài sản hóa chất thường cần khoảng 80-85% công suất mới hiệu quả.[53]
- Chỉ số sản xuất ngành hóa chất Việt Nam tăng 7,8% sau 11 tháng năm 2026, chậm hơn nhiều so với mức 20,6% sau 4 tháng.[1][6]

### Bổ sung kỹ thuật 2027

Lấy tín hiệu chạy, dừng trực tiếp từ hệ thống lưu lịch sử của DCS thay vì nhật ký ghi tay, tự phân loại sự kiện dừng theo mã nguyên nhân. Dựng mô hình mô phỏng điểm nghẽn (bottleneck) để biết tăng công suất ở công đoạn nào thì sản lượng cả dây chuyền tăng.

### Hành động cải thiện chỉ số

1. Chuẩn hóa mã nguyên nhân dừng máy và ghi nhận tự động từ hệ thống điều khiển.
2. Giảm dừng đột xuất bằng bảo trì dự đoán cho các thiết bị gây mất nhiều giờ nhất (PT 06).
3. Lập kế hoạch sản xuất trái vụ hoặc tìm thị trường xuất khẩu để lấp phần giảm tải.
4. Gộp lịch bảo dưỡng của các công đoạn để giảm tổng số ngày dừng có kế hoạch.

## PT 02. Tiêu thụ năng lượng và cơ cấu chi phí năng lượng (Energy Consumption and Cost Structure Analysis)

**Câu hỏi kinh doanh:** Mỗi tấn sản phẩm tốn bao nhiêu năng lượng và tiền năng lượng, và công đoạn nào ngốn nhiều nhất?
**Ai dùng:** Giám đốc nhà máy, kỹ sư năng lượng, tài chính

### Mục tiêu phân tích

Đo lượng năng lượng và tiền năng lượng trên mỗi tấn sản phẩm, tách theo công đoạn và theo loại năng lượng (điện, hơi, khí, than), để biết công đoạn nào tốn nhiều nhất và đâu là dư địa giảm chi phí, giảm phát thải.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Điện, hơi, khí nhiên liệu tiêu thụ | Theo công đoạn, giờ hoặc ngày | Đồng hồ năng lượng, DCS, historian |
| Hóa đơn và đơn giá năng lượng theo khung giờ | Theo tháng | Kế toán, hóa đơn EVN |
| Sản lượng đạt chuẩn | Theo công đoạn, ngày | MES, nhật ký ca |
| Nhiệt thu hồi, hơi tự sản xuất | Theo ngày | DCS, historian |
| Định mức năng lượng của công nghệ | Theo công đoạn | Hồ sơ kỹ thuật, nhà cung cấp công nghệ |

### Cách tính

```
Suất tiêu hao năng lượng = Năng lượng tiêu thụ (kWh hoặc GJ, gigajoule) / Sản lượng đạt chuẩn (tấn)
Chi phí năng lượng mỗi tấn = Σ (Lượng từng loại năng lượng × Đơn giá) / Sản lượng đạt chuẩn
Tỷ trọng năng lượng trong giá vốn (%) = Chi phí năng lượng / Giá vốn hàng bán × 100
```

Quy đổi các loại năng lượng về cùng một đơn vị (GJ) để so sánh giữa công đoạn, nhưng giữ chi phí theo đơn giá thực của từng loại. Với điện, tách theo khung giờ cao điểm, bình thường, thấp điểm vì đơn giá khác nhau.

### Lưu ý khi phân tích

- **Khí thiên nhiên** trong sản xuất urê vừa là nguyên liệu vừa là nhiên liệu; tách hai phần trước khi tính năng lượng.
- **Đồng hồ** thường chỉ có ở cấp nhà máy; phân bổ xuống công đoạn theo công suất định mức có thể che mất công đoạn lãng phí.
- **Thời kỳ khởi động, dừng máy** tốn năng lượng cao bất thường; tách riêng khỏi thời kỳ chạy ổn định.
- **Hơi tự sản xuất** từ nhiệt phản ứng (ví dụ ở nhà máy axit sunfuric) phải được ghi nhận, nếu không suất tiêu hao bị tính sai.

### Định dạng kết quả đầu ra

Biểu đồ thanh xếp chồng chi phí năng lượng mỗi tấn theo dây chuyền, chia theo loại năng lượng, giúp thấy khoản nào lớn nhất ở từng dây chuyền. Kèm bảng suất tiêu hao so với định mức công nghệ và xu hướng theo tháng.

**Hình mẫu (số giả định):** Điện chiếm phần lớn chi phí năng lượng của dây chuyền xút - clo.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): chi phí năng lượng của dây chuyền xút - clo là 3,6 triệu đồng mỗi tấn, trong đó điện điện phân chiếm 3,1 triệu, khoảng 86%. Dây chuyền phụ gia tốn 1,6 triệu đồng mỗi tấn, chủ yếu là hơi; NPK tốn 0,75 triệu đồng, chủ yếu cho khâu sấy.

Với xút - clo, dư địa nằm ở điện: chuyển phần tải linh hoạt sang giờ thấp điểm và theo dõi điện áp màng điện phân. Với NPK, dư địa nằm ở nhiệt sấy và chạy ổn định. Suất tiêu hao tăng dần qua các tháng dù sản lượng không đổi là tín hiệu thiết bị xuống cấp.

### Tham chiếu và bối cảnh Việt Nam

- Giá bán lẻ điện bình quân là 2.204,0655 đồng/kWh từ 10/05/2025 và giảm 2% xuống 2.159,9037 đồng/kWh (chưa gồm thuế giá trị gia tăng) từ 01/11/2026.[46]
- Hóa chất Đức Giang giải trình giá điện, than cốc, lưu huỳnh và amoniac tăng mạnh trong năm 2026.[35]
- Chưa có số liệu công khai về suất tiêu hao năng lượng theo phân ngành hóa chất tại Việt Nam.

### Bổ sung kỹ thuật 2027

Gắn đồng hồ thông minh tới cấp công đoạn và lấy dữ liệu theo giờ; dùng mô hình hồi quy năng lượng theo sản lượng, nhiệt độ môi trường và trạng thái thiết bị để phát hiện tiêu hao bất thường. Mô phỏng lịch chạy theo khung giá điện để tối ưu chi phí.

### Hành động cải thiện chỉ số

1. Lắp đồng hồ đo riêng cho các công đoạn tiêu thụ lớn nhất.
2. Dời tải linh hoạt sang giờ thấp điểm, tính lại lợi ích theo biểu giá mới.
3. Thu hồi nhiệt thải, hơi thừa cho khâu sấy và gia nhiệt.
4. Theo dõi suất tiêu hao theo ca để phát hiện thiết bị xuống cấp sớm.

## PT 03. Hiệu suất sản phẩm và giảm thiểu chất thải (Product Yield and Waste Minimization Analysis)

**Câu hỏi kinh doanh:** Từ mỗi tấn nguyên liệu, bao nhiêu thành sản phẩm đạt chuẩn và bao nhiêu thành chất thải?
**Ai dùng:** Giám đốc nhà máy, kỹ sư công nghệ, quản lý chất lượng

### Mục tiêu phân tích

Lập cân bằng vật chất cho từng dây chuyền: bao nhiêu nguyên liệu thành sản phẩm đạt chuẩn, bao nhiêu thành phụ phẩm, chất thải, hao hụt và sản phẩm loại. Kết quả cho thấy tiền đang mất ở đâu trong quy trình và đâu là cơ hội giảm chất thải.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Nguyên liệu đưa vào, quy đổi hoạt chất | Theo lô, mẻ, ngày | MES, ERP |
| Sản phẩm đạt chuẩn, sản phẩm loại | Theo lô | MES, LIMS |
| Phụ phẩm, chất thải rắn, lỏng | Theo loại, khối lượng | Sổ chất thải nguy hại, quan trắc |
| Hàm lượng, độ tinh khiết nguyên liệu và sản phẩm | Theo lô | LIMS |
| Đơn giá nguyên liệu, chi phí xử lý chất thải | Theo tháng | ERP, kế toán |

### Cách tính

```
Hiệu suất sản phẩm (%) = Sản phẩm đạt chuẩn / Nguyên liệu đưa vào (quy đổi) × 100
Tỷ lệ chất thải (%) = Chất thải phát sinh / Nguyên liệu đưa vào × 100
Chi phí chất thải = Khối lượng mất đi × Đơn giá nguyên liệu + Chi phí xử lý chất thải
```

Cân bằng vật chất phải "khép": đầu vào bằng sản phẩm cộng phụ phẩm, chất thải và hao hụt. Phần chênh lệch không giải thích được là tín hiệu sai số đo lường hoặc thất thoát chưa ghi nhận.

### Lưu ý khi phân tích

- **Đơn vị**: tính theo khối lượng quy đổi hoạt chất, không theo khối lượng thô, nhất là khi nguyên liệu có độ ẩm, tạp chất thay đổi.
- **Phụ phẩm bán được** không nên gộp với chất thải; nó là doanh thu (PT 15).
- **Sản phẩm tái chế lại vào quy trình** dễ bị đếm hai lần.
- **Cân bằng không khép** quá 1-2% thường do đồng hồ, cân chưa hiệu chuẩn (nhận định của tác giả).

### Định dạng kết quả đầu ra

Biểu đồ thác nước từ 100 tấn nguyên liệu tới sản phẩm đạt chuẩn, mỗi bậc là một dòng mất đi, giúp thấy ngay dòng nào lớn nhất. Kèm sơ đồ quy trình đánh dấu điểm phát sinh chất thải và bảng chi phí chất thải.

**Hình mẫu (số giả định):** Phụ phẩm và chất thải rắn chiếm 10 trong 14 tấn bị mất.

### Cách diễn giải kết quả

**Ví dụ minh họa** (dây chuyền phụ gia, số giả định): từ 100 tấn nguyên liệu quy đổi, thu được 86 tấn sản phẩm đạt chuẩn, hiệu suất 86%. Mất 14 tấn gồm 6 tấn phụ phẩm bán được, 4 tấn chất thải rắn, 2,5 tấn bay hơi và rò rỉ, 1,5 tấn sản phẩm loại.

Phụ phẩm và chất thải rắn chiếm 10 trong 14 tấn mất đi, nên cải thiện lớn nhất nằm ở hai dòng này: tăng giá trị phụ phẩm và giảm chất thải rắn bằng điều chỉnh tỷ lệ phối liệu. Hiệu suất giảm dần qua các tháng trong khi nguyên liệu không đổi là tín hiệu thiết bị hoặc xúc tác xuống cấp.

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về hiệu suất sản phẩm, tỷ lệ chất thải theo phân ngành hóa chất tại Việt Nam.
- Luật Hóa chất 2025 lần đầu đưa hóa học xanh vào luật,[20] định hướng giảm chất thải ngay từ thiết kế quy trình.

### Bổ sung kỹ thuật 2027

Dựng cân bằng vật chất tự động theo lô bằng cách nối MES, LIMS và sổ chất thải theo mã lô. Dùng biểu đồ kiểm soát thống kê (SPC, Statistical Process Control) cho hiệu suất để phân biệt dao động bình thường với thay đổi thật.

### Hành động cải thiện chỉ số

1. Hiệu chuẩn cân, đồng hồ để cân bằng vật chất khép dưới 1%.
2. Tối ưu tỷ lệ phối liệu và điều kiện vận hành ở công đoạn tạo nhiều chất thải nhất.
3. Tìm đầu ra có giá trị cho phụ phẩm thay vì xử lý như chất thải (PT 15).
4. Đào tạo vận hành về nguyên nhân sản phẩm loại và theo dõi theo ca.

## PT 04. Hiệu quả và vòng đời xúc tác (Catalyst Efficiency and Lifecycle Analysis)

**Câu hỏi kinh doanh:** Xúc tác đang cho bao nhiêu sản phẩm trên mỗi kg, và nên thay vào thời điểm nào?
**Ai dùng:** Kỹ sư công nghệ, quản lý vận hành, mua hàng

### Mục tiêu phân tích

Đo lượng sản phẩm tạo ra trên mỗi kg xúc tác, tốc độ suy giảm hoạt tính theo thời gian và chi phí xúc tác trên mỗi tấn sản phẩm, để chọn thời điểm thay xúc tác tối ưu giữa chi phí thay mới và tổn thất do hiệu suất giảm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lượng, loại, ngày nạp xúc tác | Theo thiết bị phản ứng | Hồ sơ kỹ thuật, CMMS |
| Giá mua, chi phí nạp và tháo, giá thu hồi xúc tác cũ | Theo lần thay | Mua hàng, ERP |
| Hiệu suất chuyển hóa, độ chọn lọc | Theo ngày | DCS, historian, LIMS |
| Nhiệt độ, áp suất, chênh áp qua lớp xúc tác | Theo giờ | DCS, historian |
| Sản lượng sản phẩm | Theo ngày | MES |

### Cách tính

```
Năng suất xúc tác = Sản lượng sản phẩm (tấn) / Lượng xúc tác đã dùng (kg)
Chi phí xúc tác mỗi tấn = (Giá mua + Chi phí thay − Giá trị thu hồi) / Sản lượng trong vòng đời
Tổn thất do suy giảm = (Hiệu suất ban đầu − Hiệu suất hiện tại) × Nguyên liệu × Giá trị sản phẩm
```

Vẽ đường suy giảm hiệu suất theo thời gian. Thời điểm thay tối ưu là khi tổn thất cộng dồn do suy giảm bắt đầu lớn hơn chi phí thay mới phân bổ cho mỗi kỳ.

### Lưu ý khi phân tích

- **Hiệu suất giảm** có thể do nguyên liệu nhiễm độc (lưu huỳnh, clo) chứ không phải do xúc tác già; kiểm tra chất lượng nguyên liệu (PT 40).
- **Điều kiện vận hành** khác nhau làm đường suy giảm khác nhau; so trong cùng điều kiện.
- **Chênh áp** qua lớp xúc tác tăng là tín hiệu tắc nghẽn, có thể buộc thay sớm.
- **Giá trị thu hồi** kim loại quý từ xúc tác cũ có thể đáng kể; đừng bỏ qua.

### Định dạng kết quả đầu ra

Biểu đồ đường hiệu suất chuyển hóa theo tháng kể từ lần thay gần nhất, có đường ngưỡng thay xúc tác, giúp thấy còn bao lâu nữa phải thay. Kèm bảng năng suất xúc tác, chi phí xúc tác mỗi tấn và so sánh giữa các mẻ xúc tác.

**Hình mẫu (số giả định):** Hiệu suất chuyển hóa chạm ngưỡng thay xúc tác ở tháng thứ 7.

### Cách diễn giải kết quả

**Ví dụ minh họa** (thiết bị phản ứng tổng hợp, số giả định): hiệu suất chuyển hóa ban đầu 98%, giảm chậm trong 5 tháng đầu rồi nhanh dần, chạm ngưỡng thay 94% ở tháng thứ 7 và tiếp tục xuống 90,8% ở tháng thứ 10.

Đường suy giảm tăng tốc sau tháng thứ 5 cho thấy nên đặt lịch thay xúc tác vào đợt bảo dưỡng gần tháng thứ 7, thay vì chờ đến lần dừng máy lớn hằng năm. Nếu đường suy giảm của mẻ xúc tác mới dốc hơn các mẻ trước, cần kiểm tra chất lượng nguyên liệu và nhà cung cấp xúc tác.

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về năng suất, vòng đời xúc tác trong ngành hóa chất Việt Nam; xúc tác cho các công nghệ chính chủ yếu nhập khẩu từ nhà cung cấp bản quyền công nghệ (nhận định của tác giả).

### Bổ sung kỹ thuật 2027

Dùng mô hình dự báo suy giảm hoạt tính từ dữ liệu nhiệt độ, chênh áp và chất lượng nguyên liệu để dự đoán ngày chạm ngưỡng, rồi tối ưu lịch thay cùng lịch bảo dưỡng. So sánh đường suy giảm giữa các nhà cung cấp xúc tác trên cùng thước đo.

### Hành động cải thiện chỉ số

1. Kiểm soát tạp chất gây ngộ độc xúc tác trong nguyên liệu đầu vào.
2. Đặt lịch thay xúc tác theo mô hình chi phí, gắn với lịch bảo dưỡng.
3. Bảo quản, nạp xúc tác đúng quy trình để tránh mất hoạt tính trước khi dùng.
4. Thu hồi kim loại từ xúc tác thải qua đơn vị xử lý có giấy phép.

## PT 05. Linh hoạt quy mô sản xuất và tối ưu cỡ mẻ (Production Scale Flexibility and Batch Size Optimization)

**Câu hỏi kinh doanh:** Nên sản xuất mẻ lớn bao nhiêu để tổng chi phí chuẩn bị và lưu kho thấp nhất?
**Ai dùng:** Kế hoạch sản xuất, quản lý phân xưởng, tài chính

### Mục tiêu phân tích

Xác định cỡ mẻ tối ưu cho các sản phẩm sản xuất theo mẻ (thường là hóa chất chuyên dụng), cân bằng giữa chi phí chuẩn bị mẻ (vệ sinh, chuyển đổi, kiểm nghiệm) và chi phí lưu kho, đồng thời biết nhà máy có thể co giãn sản lượng tới đâu khi nhu cầu thay đổi.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Cỡ mẻ, thời gian mẻ, thời gian chuyển đổi | Theo mẻ, sản phẩm | MES, nhật ký ca |
| Chi phí chuẩn bị mẻ (vệ sinh, kiểm nghiệm, hao hụt đầu mẻ) | Theo lần chuyển đổi | MES, LIMS, kế toán |
| Nhu cầu năm và biến động nhu cầu | Theo sản phẩm, tháng | CRM, kế hoạch bán hàng |
| Giá trị tồn kho, chi phí lưu kho | Theo sản phẩm | ERP, kế toán |
| Cỡ mẻ tối thiểu, tối đa của thiết bị | Theo thiết bị | Hồ sơ kỹ thuật |

### Cách tính

```
Tổng chi phí năm = (Nhu cầu năm / Cỡ mẻ) × Chi phí chuẩn bị mẻ + (Cỡ mẻ / 2) × Chi phí lưu kho mỗi tấn mỗi năm
Cỡ mẻ kinh tế ≈ √(2 × Nhu cầu năm × Chi phí chuẩn bị mẻ / Chi phí lưu kho mỗi tấn mỗi năm)
```

Công thức trên là dạng giản lược, bỏ qua tốc độ sản xuất; với sản phẩm sản xuất chậm so với tốc độ tiêu thụ, cần dùng mô hình đầy đủ. Kết quả phải được kẹp trong giới hạn cỡ mẻ tối thiểu và tối đa của thiết bị.

### Lưu ý khi phân tích

- **Chi phí chuẩn bị mẻ** thường bị đánh giá thấp vì hao hụt đầu mẻ và thời gian kiểm nghiệm không được ghi vào.
- **Hạn sử dụng** của sản phẩm có thể giới hạn cỡ mẻ, dù mô hình cho kết quả lớn hơn.
- **Nhu cầu không đều** làm cỡ mẻ cố định kém hiệu quả; mô phỏng theo kịch bản nhu cầu thấp, trung bình và cao.
- **Thứ tự sản xuất** (từ sản phẩm sạch tới sản phẩm bẩn) có thể giảm chi phí vệ sinh hơn là thay đổi cỡ mẻ.

### Định dạng kết quả đầu ra

Biểu đồ đường tổng chi phí năm theo cỡ mẻ, giúp thấy điểm thấp nhất và vùng cỡ mẻ có chi phí gần tương đương. Kèm bảng kịch bản nhu cầu và cỡ mẻ đề xuất cho từng kịch bản.

**Hình mẫu (số giả định):** Tổng chi phí thấp nhất quanh cỡ mẻ 25 tấn.

### Cách diễn giải kết quả

**Ví dụ minh họa** (một loại phụ gia bê tông, số giả định): nhu cầu 480 tấn/năm, chi phí chuẩn bị mỗi mẻ 10 triệu đồng, chi phí lưu kho 15 triệu đồng mỗi tấn mỗi năm. Cỡ mẻ kinh tế khoảng 25 tấn. Nhà máy đang chạy mẻ 10 tấn với tổng chi phí 555 triệu đồng mỗi năm; chuyển sang mẻ 25 tấn còn 379,5 triệu đồng, tiết kiệm khoảng 175 triệu đồng mỗi năm.

Đường chi phí khá phẳng trong khoảng 20-30 tấn, nên doanh nghiệp có thể chọn cỡ mẻ trong vùng này để khớp với thiết bị và hạn dùng mà không mất nhiều chi phí. Nếu chi phí chuẩn bị mẻ giảm (thiết bị đổi nhanh), cỡ mẻ tối ưu sẽ nhỏ lại và nhà máy linh hoạt hơn.

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về cỡ mẻ, thời gian chuyển đổi trong các nhà máy hóa chất chuyên dụng tại Việt Nam.
- Cục Hóa chất đánh giá năng lực sản xuất hóa chất chuyên dụng trong nước còn hạn chế,[2] nên khả năng sản xuất linh hoạt nhiều mã, mẻ nhỏ là một lợi thế cạnh tranh.

### Bổ sung kỹ thuật 2027

Dùng mô hình tối ưu lịch sản xuất (lập trình tuyến tính, lập lịch có ràng buộc) cho nhiều sản phẩm dùng chung thiết bị, tính cả thứ tự chuyển đổi. Cập nhật cỡ mẻ theo dự báo nhu cầu hằng tháng.

### Hành động cải thiện chỉ số

1. Ghi đủ các thành phần chi phí chuẩn bị mẻ, gồm hao hụt đầu mẻ và thời gian kiểm nghiệm.
2. Giảm thời gian chuyển đổi bằng quy trình vệ sinh chuẩn và thiết bị đổi nhanh.
3. Sắp thứ tự sản xuất để giảm số lần vệ sinh sâu.
4. Xem lại cỡ mẻ mỗi quý theo dự báo nhu cầu.

## PT 06. Độ tin cậy thiết bị và chi phí bảo trì (Asset Reliability and Maintenance Cost Analysis)

**Câu hỏi kinh doanh:** Thiết bị nào hỏng nhiều, sửa lâu và tốn tiền bảo trì nhất?
**Ai dùng:** Trưởng phòng bảo trì, giám đốc nhà máy, tài chính

### Mục tiêu phân tích

Đo mức tin cậy của thiết bị chính qua thời gian trung bình giữa hai lần hỏng (MTBF, Mean Time Between Failures) và thời gian sửa chữa trung bình (MTTR, Mean Time To Repair), đặt cạnh chi phí bảo trì và sản lượng mất do dừng máy, để biết nên dồn ngân sách bảo trì vào đâu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lịch sử hỏng hóc, nguyên nhân, thời gian dừng | Theo thiết bị, sự kiện | CMMS |
| Chi phí nhân công, phụ tùng, dịch vụ bảo trì | Theo phiếu công việc | CMMS, ERP |
| Giờ vận hành của thiết bị | Theo ngày | DCS, historian |
| Sản lượng mất do dừng thiết bị | Theo sự kiện | MES, nhật ký ca |
| Mức độ quan trọng của thiết bị | Theo thiết bị | Hồ sơ kỹ thuật |

### Cách tính

```
MTBF (giờ) = Tổng giờ vận hành / Số lần hỏng
MTTR (giờ) = Tổng giờ sửa chữa / Số lần sửa chữa
Sản lượng mất = Giờ dừng do thiết bị × Công suất bình quân mỗi giờ
Chi phí bảo trì mỗi tấn = Chi phí bảo trì / Sản lượng
```

Xếp các thiết bị theo hai trục MTBF và chi phí bảo trì; thiết bị vừa hỏng nhiều vừa tốn kém là ưu tiên đầu tiên.

### Lưu ý khi phân tích

- **Phiếu bảo trì ghi chung chung** ("sửa máy") làm mất nguyên nhân hỏng; cần mã hỏng hóc chuẩn.
- **MTBF** của thiết bị dự phòng (chạy luân phiên) phải tính theo giờ chạy thật, không theo giờ lịch.
- **Chi phí bảo trì thấp** có thể là do bảo trì thiếu, sẽ trả giá bằng hỏng lớn sau này.
- **Sản lượng mất** quan trọng hơn chi phí sửa chữa với thiết bị nằm ở điểm nghẽn.

### Định dạng kết quả đầu ra

Biểu đồ phân tán đặt từng thiết bị theo MTBF và chi phí bảo trì năm, chia bốn ô, giúp thấy ngay thiết bị nào vừa hỏng nhiều vừa tốn kém. Kèm bảng MTBF, MTTR, sản lượng mất theo thiết bị.

**Hình mẫu (số giả định):** Máy nén khí và máy tạo hạt vừa hỏng nhiều vừa tốn kém.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): máy nén khí tổng hợp có MTBF 900 giờ và chi phí bảo trì 6,8 tỷ đồng mỗi năm; máy tạo hạt NPK có MTBF 650 giờ, chi phí 2,6 tỷ đồng. Hai thiết bị này nằm ở ô "hỏng nhiều, tốn kém". Bơm tuần hoàn, thiết bị trao đổi nhiệt và quạt hút có MTBF trên 2.400 giờ và chi phí dưới 1,2 tỷ đồng.

Máy tạo hạt có chi phí sửa không lớn nhất nhưng hỏng nhiều nhất và nằm ở điểm nghẽn của dây chuyền NPK, nên sản lượng mất mới là thiệt hại chính (PT 01). Ưu tiên đầu tiên là phân tích nguyên nhân gốc rễ cho máy tạo hạt và chuyển máy nén khí sang bảo trì dự đoán.

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về MTBF, chi phí bảo trì trong ngành hóa chất Việt Nam.
- Ví dụ về tác động của dừng vận hành: Tổ hợp Hóa dầu Long Sơn tận dụng thời gian dừng từ tháng 11/2026 để bảo dưỡng tổng thể trước khi vận hành lại.[45]

### Bổ sung kỹ thuật 2027

Gắn cảm biến rung, nhiệt cho máy quay quan trọng và dùng mô hình phát hiện bất thường để cảnh báo trước khi hỏng. Áp dụng phương pháp bảo trì lấy độ tin cậy làm trung tâm (RCM, Reliability-Centered Maintenance) để phân bổ ngân sách theo mức quan trọng của thiết bị.

### Hành động cải thiện chỉ số

1. Chuẩn hóa mã hỏng hóc và bắt buộc ghi nguyên nhân trên mỗi phiếu bảo trì.
2. Phân tích nguyên nhân gốc rễ cho hai thiết bị đứng đầu ô "hỏng nhiều, tốn kém".
3. Chuyển thiết bị quay quan trọng sang bảo trì dự đoán dựa trên dữ liệu rung, nhiệt.
4. Bảo đảm phụ tùng quan trọng có sẵn để giảm MTTR.

## PT 07. Chi phí xử lý và thải bỏ nước thải (Wastewater Treatment and Disposal Cost Analysis)

**Câu hỏi kinh doanh:** Mỗi tấn sản phẩm tốn bao nhiêu tiền xử lý nước thải, và nhà máy có nguy cơ vượt quy chuẩn không?
**Ai dùng:** Phòng môi trường, giám đốc nhà máy, tài chính

### Mục tiêu phân tích

Đo chi phí xử lý nước thải và thải bỏ bùn thải trên mỗi m³ và trên mỗi tấn sản phẩm, đặt cạnh chất lượng nước thải so với quy chuẩn, để giảm chi phí mà vẫn tránh rủi ro vi phạm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lưu lượng nước thải | Theo ngày, điểm xả | Quan trắc tự động |
| Thông số ô nhiễm trước và sau xử lý | Theo ngày, mẫu | Quan trắc, LIMS |
| Hóa chất xử lý, điện vận hành trạm xử lý | Theo tháng | Kế toán, đồng hồ năng lượng |
| Bùn thải nguy hại, chi phí thu gom, xử lý | Theo chuyến | Sổ chất thải nguy hại, hợp đồng |
| Phí bảo vệ môi trường, quan trắc | Theo kỳ | Kế toán |

### Cách tính

```
Chi phí xử lý mỗi m³ = (Hóa chất xử lý + Điện + Bùn thải + Phí, quan trắc) / Lưu lượng nước thải
Chi phí nước thải mỗi tấn sản phẩm = Tổng chi phí xử lý / Sản lượng đạt chuẩn
Tỷ lệ mẫu đạt quy chuẩn (%) = Số mẫu đạt / Tổng số mẫu × 100
```

Tách chi phí theo bốn khoản để biết khoản nào chiếm phần lớn, rồi lần ngược về công đoạn sản xuất phát sinh tải ô nhiễm cao.

### Lưu ý khi phân tích

- **Bùn thải nguy hại** thường là khoản đắt nhất nhưng hay bị ghi vào chi phí chung của nhà máy.
- **Tải ô nhiễm** quan trọng hơn lưu lượng; nước thải ít nhưng đặc có thể đắt hơn.
- **Mẫu quan trắc** định kỳ có thể bỏ sót các lần xả vượt ngắn; ưu tiên dữ liệu quan trắc tự động.
- **Nước tái sử dụng** phải được ghi nhận riêng, nếu không tỷ lệ tái sử dụng bị tính sai.

### Định dạng kết quả đầu ra

Biểu đồ thanh xếp chồng chi phí xử lý mỗi m³ theo nhà máy, chia theo bốn khoản, giúp thấy khoản nào đắt nhất ở từng nhà máy. Kèm bảng tỷ lệ mẫu đạt quy chuẩn và chi phí mỗi tấn sản phẩm.

**Hình mẫu (số giả định):** Bùn thải nguy hại là khoản đắt nhất ở nhà máy phụ gia.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): nhà máy phụ gia tốn 40 nghìn đồng mỗi m³ nước thải, trong đó bùn thải nguy hại chiếm 21 nghìn đồng, hơn một nửa. Nhà máy xút - clo tốn 21 nghìn đồng và nhà máy phân bón 13 nghìn đồng mỗi m³.

Ở nhà máy phụ gia, giảm bùn thải là đòn bẩy lớn nhất: khử nước bùn trước khi giao xử lý để giảm khối lượng, và tách dòng thải đặc ngay tại công đoạn phát sinh. Chi phí mỗi m³ giảm nhưng tỷ lệ mẫu đạt quy chuẩn cũng giảm là tín hiệu cắt giảm sai chỗ.

### Tham chiếu và bối cảnh Việt Nam

- Theo quy định xử phạt môi trường mới, tổ chức không có công trình xử lý chất thải hoặc xả thải chưa qua xử lý có thể bị phạt tới khoảng 2 tỷ đồng.[32]
- Chưa có số liệu công khai về chi phí xử lý nước thải mỗi m³ hoặc mỗi tấn sản phẩm trong ngành hóa chất Việt Nam.

### Bổ sung kỹ thuật 2027

Nối dữ liệu quan trắc tự động với dữ liệu sản xuất theo giờ để tìm công đoạn gây tải ô nhiễm cao. Dùng mô hình dự báo để điều chỉnh liều hóa chất xử lý theo tải đầu vào thay vì liều cố định.

### Hành động cải thiện chỉ số

1. Tách dòng thải đặc tại nguồn để xử lý riêng, giảm tải cho trạm chung.
2. Khử nước bùn trước khi giao xử lý để giảm khối lượng bùn thải nguy hại.
3. Điều chỉnh liều hóa chất xử lý theo tải thực tế.
4. Tái sử dụng nước sau xử lý cho làm mát, vệ sinh khi đạt tiêu chuẩn.

## PT 08. Hiệu suất phản ứng và tối ưu điều kiện phản ứng (Chemical Reaction Yield and Optimization Study)

**Câu hỏi kinh doanh:** Phản ứng đang đạt bao nhiêu phần trăm hiệu suất lý thuyết, và điều kiện vận hành nào cho kết quả tốt nhất?
**Ai dùng:** Kỹ sư công nghệ, R&D, quản lý vận hành

### Mục tiêu phân tích

So sánh lượng sản phẩm thu được với lượng tối đa theo tính toán hóa học (hiệu suất lý thuyết), tách phần mất do chuyển hóa chưa hết và do phản ứng phụ, rồi tìm điều kiện vận hành (nhiệt độ, áp suất, tỷ lệ chất phản ứng, xúc tác) cho hiệu suất cao nhất với chi phí năng lượng hợp lý.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lượng chất phản ứng đưa vào | Theo mẻ hoặc giờ | DCS, historian, MES |
| Lượng và thành phần sản phẩm, sản phẩm phụ | Theo mẫu | LIMS |
| Nhiệt độ, áp suất, thời gian lưu, tỷ lệ chất phản ứng | Theo giờ | DCS, historian |
| Năng lượng tiêu thụ cho phản ứng | Theo ngày | Đồng hồ năng lượng |
| Kết quả thử nghiệm điều kiện mới | Theo đợt | R&D, phòng thí nghiệm |

### Cách tính

```
Hiệu suất so với lý thuyết (%) = Sản phẩm thu được / Sản phẩm tối đa theo tỷ lượng × 100
Độ chuyển hóa (%) = Chất phản ứng đã phản ứng / Chất phản ứng đưa vào × 100
Độ chọn lọc (%) = Chất phản ứng tạo ra sản phẩm chính / Chất phản ứng đã phản ứng × 100
```

Hiệu suất bằng độ chuyển hóa nhân độ chọn lọc. Tách hai thành phần này giúp biết nên tăng thời gian phản ứng (khi chuyển hóa thấp) hay giảm phản ứng phụ (khi chọn lọc thấp).

### Lưu ý khi phân tích

- **Hiệu suất so với lý thuyết** khác hiệu suất sản phẩm ở PT 03 (so với nguyên liệu đưa vào); đặt tên rõ để tránh nhầm.
- **Phân tích mẫu** có sai số; dùng giá trị trung bình nhiều mẫu và ghi rõ phương pháp.
- **Điều kiện tối ưu về hiệu suất** có thể không tối ưu về chi phí nếu tốn nhiều năng lượng hơn.
- **Thay đổi điều kiện vận hành** phải qua quản lý thay đổi về an toàn quy trình (PT 18).

### Định dạng kết quả đầu ra

Bản đồ nhiệt hiệu suất theo tổ hợp nhiệt độ và áp suất, ô xanh khi đạt mục tiêu, giúp thấy vùng vận hành tốt nhất. Kèm bảng độ chuyển hóa, độ chọn lọc và năng lượng tiêu thụ mỗi tấn cho từng tổ hợp.

**Hình mẫu (số giả định):** Vùng 200°C, 140-160 bar cho hiệu suất cao nhất.

### Cách diễn giải kết quả

**Ví dụ minh họa** (phản ứng tổng hợp, số giả định): ở 180°C, hiệu suất chỉ 86,5-88,4%, thấp hơn mục tiêu 92% ở mọi mức áp suất. Vùng 200°C cho kết quả cao nhất: 93,1% ở 140 bar và 93,4% ở 160 bar. Lên tới 210°C, hiệu suất giảm lại do phản ứng phụ tăng.

Chênh lệch giữa 140 bar và 160 bar ở 200°C chỉ 0,3 điểm phần trăm, trong khi tăng áp suất tốn thêm năng lượng nén. Nên chọn vận hành quanh 200°C, 140 bar, rồi kiểm tra lại bằng dữ liệu chạy thật vài tuần. Hiệu suất giảm dần ở cùng điều kiện là tín hiệu xúc tác xuống cấp (PT 04).

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về hiệu suất phản ứng của các nhà máy hóa chất Việt Nam.
- Bối cảnh chi phí: theo Vietcap, biên lợi nhuận gộp mảng urê của DPM quý III/2026 giảm còn 16,8% khi giá khí đầu vào tăng 18%;[38] khi nguyên liệu đắt, mỗi điểm hiệu suất tăng thêm có giá trị lớn hơn.

### Bổ sung kỹ thuật 2027

Áp dụng thiết kế thí nghiệm (DOE, Design of Experiments) để thử ít tổ hợp nhưng tìm được vùng tối ưu, và mô hình hóa bề mặt đáp ứng (response surface). Kết hợp dữ liệu vận hành thật với mô hình để chạy bộ điều khiển tối ưu nâng cao.

### Hành động cải thiện chỉ số

1. Tách hiệu suất thành độ chuyển hóa và độ chọn lọc trong báo cáo hằng ngày.
2. Thử nghiệm có kiểm soát quanh vùng điều kiện tối ưu, qua quy trình quản lý thay đổi.
3. Kiểm soát chất lượng chất phản ứng để giảm phản ứng phụ.
4. Đặt cảnh báo khi hiệu suất lệch khỏi đường chuẩn ở cùng điều kiện vận hành.

## PT 09. Độ bền vận hành của quy trình nhiệt độ cao, áp suất cao (High-Temperature and High-Pressure Process Resilience Analysis)

**Câu hỏi kinh doanh:** Thiết bị chạy ở nhiệt độ, áp suất cao còn an toàn và bền tới đâu, và cái nào cần can thiệp trước?
**Ai dùng:** Trưởng phòng kỹ thuật, an toàn, giám đốc nhà máy

### Mục tiêu phân tích

Đánh giá mức an toàn và độ bền của thiết bị chạy ở nhiệt độ cao, áp suất cao (tháp tổng hợp, lò reforming, đường ống khí cao áp), theo các cơ chế hư hỏng như ăn mòn, mỏi nhiệt, quá áp và rò rỉ, để ưu tiên kiểm tra, sửa chữa trước khi xảy ra sự cố.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Nhiệt độ, áp suất vận hành và số chu kỳ khởi động, dừng | Theo thiết bị, giờ | DCS, historian |
| Vật liệu, giới hạn thiết kế, tuổi thiết bị | Theo thiết bị | Hồ sơ kỹ thuật |
| Kết quả kiểm tra không phá hủy, đo chiều dày | Theo lần kiểm tra | CMMS, hồ sơ kiểm định |
| Lịch sử hỏng hóc, rò rỉ | Theo sự kiện | CMMS, HSE |
| Chi phí dừng máy và sửa chữa | Theo sự kiện | Kế toán, CMMS |

### Cách tính

```
Tần suất hỏng = Số lần hỏng / Tổng giờ vận hành × 1.000 (lần trên 1.000 giờ)
Tốc độ ăn mòn (mm/năm) = (Chiều dày lần đo trước − Chiều dày lần đo này) / Số năm giữa hai lần đo
Tuổi thọ còn lại (năm) = (Chiều dày hiện tại − Chiều dày tối thiểu cho phép) / Tốc độ ăn mòn
Chi phí mỗi giờ dừng = Chi phí dừng máy / Số giờ dừng
```

Chấm điểm rủi ro cho từng thiết bị theo từng cơ chế hư hỏng, kết hợp khả năng xảy ra và hậu quả, rồi lập kế hoạch kiểm tra dựa trên rủi ro.

### Lưu ý khi phân tích

- **Số chu kỳ nhiệt** (khởi động, dừng) gây mỏi nhiệt nhiều hơn giờ chạy ổn định; phải đếm riêng.
- **Dữ liệu kiểm tra** thường nằm trong file báo cáo rời rạc; cần số hóa theo mã thiết bị.
- **Vận hành vượt giới hạn ngắn** vẫn tích lũy hư hỏng; dùng dữ liệu lịch sử theo giây hoặc phút.
- **Đánh giá rủi ro** là công việc kỹ thuật chuyên môn; người phân tích dữ liệu hỗ trợ, không thay thế kỹ sư.

### Định dạng kết quả đầu ra

Bản đồ nhiệt mức rủi ro theo thiết bị và cơ chế hư hỏng, giúp thấy thiết bị nào có nhiều ô rủi ro cao. Kèm bảng tốc độ ăn mòn, tuổi thọ còn lại và lịch kiểm tra đề xuất.

**Hình mẫu (số giả định):** Lò reforming và đường ống khí cao áp có hai rủi ro mức cao.

### Cách diễn giải kết quả

**Ví dụ minh họa** (nhà máy phân bón, kịch bản giả định): lò reforming có rủi ro cao ở mỏi nhiệt và rò rỉ mặt bích; đường ống khí cao áp có rủi ro cao ở ăn mòn và rò rỉ mặt bích. Tháp tổng hợp và thiết bị trao đổi nhiệt cao áp chỉ có rủi ro trung bình hoặc thấp.

Hai thiết bị có hai ô rủi ro cao nên được kiểm tra trong đợt bảo dưỡng gần nhất. Với đường ống khí, tuổi thọ còn lại tính từ tốc độ ăn mòn là căn cứ để quyết định thay một đoạn ống hay tiếp tục theo dõi.

### Tham chiếu và bối cảnh Việt Nam

- Luật Hóa chất 2025 quản lý hóa chất theo mức độ rủi ro;[20] bộ văn bản hướng dẫn ban hành ngày 17/01/2026 có các quy định về an toàn, an ninh hóa chất.[21]
- Chưa có số liệu công khai về sự cố thiết bị nhiệt độ cao, áp suất cao trong ngành hóa chất Việt Nam.

### Bổ sung kỹ thuật 2027

Áp dụng kiểm tra dựa trên rủi ro (RBI, Risk-Based Inspection) với dữ liệu số hóa theo mã thiết bị. Dùng mô hình đếm chu kỳ nhiệt, áp từ dữ liệu lịch sử để ước tính hư hỏng mỏi tích lũy.

### Hành động cải thiện chỉ số

1. Số hóa toàn bộ kết quả kiểm tra, đo chiều dày theo mã thiết bị.
2. Giảm số lần khởi động, dừng không cần thiết để hạn chế mỏi nhiệt.
3. Ưu tiên kiểm tra các thiết bị có từ hai ô rủi ro cao trở lên.
4. Nâng cấp vật liệu hoặc lớp phủ ở các điểm ăn mòn nhanh.

## PT 10. Hiệu quả và chi phí quy trình polyme hóa (Polymerization Process Efficiency and Cost Analysis)

**Câu hỏi kinh doanh:** Mỗi mã polyme đạt hiệu suất bao nhiêu, tốn bao nhiêu điện và chi phí trên mỗi kg?
**Ai dùng:** Quản lý phân xưởng polyme, kỹ sư công nghệ, tài chính

### Mục tiêu phân tích

Đo hiệu suất chuyển monome thành polyme, suất tiêu hao năng lượng và chi phí trên mỗi kg cho từng mã sản phẩm polyme, để biết mã nào kém hiệu quả và điều kiện vận hành nào cần điều chỉnh.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Monome, chất khơi mào, phụ gia đưa vào | Theo mẻ, mã sản phẩm | MES, ERP |
| Sản lượng polyme đạt chuẩn, hàng loại | Theo mẻ | MES, LIMS |
| Nhiệt độ, áp suất, thời gian phản ứng | Theo mẻ | DCS, historian |
| Điện, hơi tiêu thụ | Theo mẻ hoặc ngày | Đồng hồ năng lượng |
| Chi phí nguyên liệu, năng lượng, nhân công | Theo tháng | ERP, kế toán |

### Cách tính

```
Hiệu suất polyme hóa (%) = Polyme đạt chuẩn / Monome đưa vào × 100
Điện tiêu thụ mỗi kg = Điện tiêu thụ (kWh) / Polyme đạt chuẩn (kg)
Chi phí mỗi kg = Tổng chi phí sản xuất / Polyme đạt chuẩn
```

Tính riêng cho từng mã, rồi so với mã tốt nhất trên cùng dây chuyền.

### Lưu ý khi phân tích

- **Hàng chuyển mã** (sản phẩm lẫn giữa hai mã) phải được tính vào hàng loại, không vào sản lượng đạt chuẩn.
- **Chất lượng** (chỉ số chảy, khối lượng phân tử) có thể đạt nhưng nằm sát giới hạn; theo dõi cả độ ổn định.
- **Chi phí mỗi kg** phụ thuộc mạnh vào giá monome; tách phần do giá và phần do hiệu suất.

### Định dạng kết quả đầu ra

Hai khung biểu đồ cột đặt cạnh nhau, so các mã trên hiệu suất polyme hóa và điện tiêu thụ mỗi kg, giúp thấy mã nào yếu trên cả hai chỉ số. Kèm bảng chi phí mỗi kg theo mã.

**Hình mẫu (số giả định):** Mã C có hiệu suất thấp nhất và tốn điện nhất.

### Cách diễn giải kết quả

**Ví dụ minh họa** (dây chuyền polyme, số giả định): mã A và mã B đạt hiệu suất 96,5% và 95,2%, tiêu thụ 0,42 và 0,47 kWh mỗi kg. Mã C chỉ đạt 91,0% và tiêu thụ 0,61 kWh mỗi kg.

Mã C yếu trên cả hai chỉ số, thường do thời gian phản ứng dài và nhiều hàng chuyển mã. Nếu mã C có biên lợi nhuận thấp (PT 24), cần cân nhắc gom đơn để chạy mẻ dài hơn, hoặc điều chỉnh điều kiện phản ứng trước khi quyết định giữ hay bỏ mã này.

### Tham chiếu và bối cảnh Việt Nam

- Việt Nam nhập khẩu 12,5 tỷ USD chất dẻo nguyên liệu năm 2025.[11]
- Tổ hợp Hóa dầu Long Sơn có công suất 1,4 triệu tấn polyolefin mỗi năm[43] nhưng dừng vận hành năm 2026 và dự kiến chạy lại vào quý II/2027.[45]
- Chưa có số liệu công khai về hiệu suất, chi phí polyme hóa của các nhà máy tại Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng mô hình dự báo chất lượng tức thời (soft sensor) từ dữ liệu vận hành để điều chỉnh sớm, giảm hàng loại.

### Hành động cải thiện chỉ số

1. Tính hiệu suất và chi phí riêng cho từng mã, không chỉ cho cả dây chuyền.
2. Tối ưu trình tự và thời điểm chuyển mã để giảm hàng lẫn.
3. Điều chỉnh điều kiện phản ứng của mã yếu nhất qua thử nghiệm có kiểm soát.
