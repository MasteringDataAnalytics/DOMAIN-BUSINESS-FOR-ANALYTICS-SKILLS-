Số trong mục "Ví dụ minh họa", "Hình mẫu" và "Ví dụ truy vết" là **số giả định** của Công ty Hóa chất Minh Họa, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Thị trường và bán hàng: dòng 18-21
- Cây chỉ số nhóm D: Thị trường và bán hàng: dòng 22-56
- PT 24. Lợi nhuận danh mục sản phẩm theo loại hóa chất (Product Portfolio Profitability by Chemical Type): dòng 57-120
- PT 25. Nhu cầu thị trường cuối và phân khúc khách hàng (End-market Demand and Customer Segmentation Analysis): dòng 121-184
- PT 26. Vị thế cạnh tranh: hóa chất chuyên dụng và hóa chất cơ bản (Competitive Positioning in Specialty vs. Commodity Chemicals): dòng 185-248
- PT 27. Khả thi mở rộng thị trường theo khu vực (Market Entry and Expansion Feasibility by Region): dòng 249-313
- PT 28. Rủi ro sản phẩm thay thế và đối thủ cạnh tranh (Product Substitution and Competitive Threats Analysis): dòng 314-377
- PT 29. Hợp đồng khách hàng và hợp đồng bao tiêu (Customer Contract and Offtake Agreement Assessment): dòng 378-441
- PT 30. Tác động của bằng sáng chế hết hạn (Patent Expiration Impact on Competitive Positioning): dòng 442-505

# Nhóm D: Thị trường và bán hàng

**Câu hỏi của nhóm:** Doanh nghiệp đang bán gì, cho ai, ở đâu, và lợi nhuận đó có bền trước hàng nhập khẩu, sản phẩm thay thế?

## Tổng quan nhóm Thị trường và bán hàng

Bảy phân tích trong nhóm này trả lời câu hỏi: loại hóa chất nào thật sự kiếm tiền, khách hàng và thị trường cuối nào tạo ra tăng trưởng, doanh nghiệp đang cạnh tranh bằng chi phí hay bằng khác biệt, thị trường mới nào đáng vào, sản phẩm nào dễ bị thay thế, và hợp đồng bao tiêu, bằng sáng chế đang bảo vệ doanh thu tới đâu.

## Cây chỉ số nhóm D: Thị trường và bán hàng

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Lợi nhuận gộp [danh mục, PT 24]
  - Khối lượng bán
    - Nhu cầu thị trường cuối [PT 25]
    - (×) Thị phần, thị trường mới [PT 26, 27]
    - (−) Mất do thay thế [PT 28]
  - (×) Biên mỗi tấn
    - Giá thực thu [PT 29, 30]
    - (−) Giá vốn mỗi tấn [nhóm A]

### Đọc cây chỉ số này thế nào

Gốc của cây là **lợi nhuận gộp của danh mục sản phẩm** (PT 24), bằng **khối lượng bán × biên mỗi tấn**. Khối lượng bán phụ thuộc nhu cầu của các thị trường cuối như nông nghiệp, xây dựng, xử lý nước, dệt may (PT 25), nhân với thị phần và các thị trường mới (PT 26, 27), trừ đi phần bị hàng nhập khẩu hoặc công nghệ khác thay thế (PT 28). Biên mỗi tấn bằng **giá thực thu trừ giá vốn**; giá thực thu được bảo vệ bởi hợp đồng bao tiêu và bằng sáng chế (PT 29, 30), còn giá vốn đến từ nhóm A. Với hóa chất cơ bản, nhánh khối lượng và giá vốn thường quyết định; với hóa chất chuyên dụng, nhánh giá thực thu quan trọng hơn.

**Ví dụ truy vết (minh họa).** Lợi nhuận gộp của mảng hóa chất cơ bản ở Công ty Hóa chất Minh Họa giảm từ 180 tỷ xuống 150 tỷ đồng. Đi xuống cây, khối lượng xút bán ra giảm từ 120.000 xuống 108.000 tấn vì khách hàng chuyển một phần sang xút nhập khẩu giá rẻ (PT 28), trong khi biên mỗi tấn giảm từ 1,5 triệu xuống khoảng 1,39 triệu đồng do phải giảm giá giữ khách. Kết luận: cạnh tranh giá thuần túy làm mất cả lượng lẫn biên; hướng đi bền hơn là ký hợp đồng có cam kết khối lượng với khách lớn (PT 29) và giảm giá vốn (nhóm A).

### Dữ liệu của nhóm nằm ở đâu

Tên phần mềm chỉ là ví dụ phổ biến tại Việt Nam, không phải khuyến nghị sản phẩm.

| Hệ thống | Dùng cho PT | Ví dụ |
|---|---|---|
| Kế toán, tài chính | 24, 25, 26, 28, 29, 30 | MISA, Fast Accounting, báo cáo tài chính hợp nhất |
| Bán hàng, khách hàng (CRM) | 24, 25, 26, 28, 29, 30 | Salesforce, Dynamics 365, phần mềm bán hàng nội bộ |
| Thống kê, giá thị trường | 25, 26, 27, 28 | Cục Thống kê, Cục Hải quan, báo giá Argus, ICIS |
| Hợp đồng, hồ sơ | 24, 27, 29, 30 | hợp đồng, hồ sơ pháp lý, bảng tính nội bộ |
| Hồ sơ pháp lý, SDS, chứng nhận | 27, 28, 30 | cơ sở dữ liệu SDS, hồ sơ khai báo hóa chất, hồ sơ chứng nhận |
| Hoạch định nguồn lực (ERP) | 24, 25, 26 | SAP S/4HANA, Oracle, Odoo, Bravo, Fast |
| R&D, phát triển sản phẩm | 28, 30 | sổ thí nghiệm điện tử, PLM, hồ sơ dự án R&D |
| Điều hành sản xuất (MES) | 29 | MES nội bộ, AVEVA MES, nhật ký ca vận hành |
| Kho, vận tải (WMS, TMS) | 27 | WMS, TMS, GPS xe bồn, phần mềm giao nhận |

## PT 24. Lợi nhuận danh mục sản phẩm theo loại hóa chất (Product Portfolio Profitability by Chemical Type)

**Câu hỏi kinh doanh:** Loại hóa chất nào đang thật sự kiếm tiền sau khi trừ đủ chi phí?
**Ai dùng:** Ban điều hành, giám đốc kinh doanh, tài chính

### Mục tiêu phân tích

Tính biên lợi nhuận gộp, biên đóng góp và biên lợi nhuận ròng của từng loại hóa chất trong danh mục, sau khi phân bổ đủ chi phí bán hàng, R&D, vận chuyển, để biết loại nào đang thật sự kiếm tiền và loại nào cần tái cơ cấu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Doanh thu, sản lượng bán | Theo loại hóa chất, khách hàng | CRM, kế toán |
| Giá vốn, chi phí biến đổi | Theo sản phẩm | ERP, kế toán |
| Chi phí bán hàng, hỗ trợ kỹ thuật, R&D, vận chuyển | Theo loại hóa chất | Kế toán, phân bổ chi phí |
| Chi phí cố định của dây chuyền | Theo dây chuyền | Kế toán |
| Định hướng chiến lược từng loại | Theo loại | Kế hoạch kinh doanh |

### Cách tính

```
Biên lợi nhuận gộp (%) = (Doanh thu − Giá vốn) / Doanh thu × 100
Biên đóng góp (%) = (Doanh thu − Chi phí biến đổi) / Doanh thu × 100
Biên lợi nhuận ròng (%) = (Doanh thu − Giá vốn − Chi phí bán hàng, R&D, vận chuyển phân bổ) / Doanh thu × 100
```

Đặt từng loại hóa chất lên ma trận doanh thu và biên ròng, để phân biệt loại "quy mô lớn, biên thấp" (cần tối ưu chi phí) với loại "quy mô nhỏ, biên cao" (cần đầu tư tăng trưởng).

### Lưu ý khi phân tích

- **Phân bổ chi phí chung** theo doanh thu thường làm sai biên của sản phẩm chuyên dụng (tốn hỗ trợ kỹ thuật nhiều hơn); dùng tiêu thức theo hoạt động.
- **Sản phẩm liên sản xuất** (ví dụ xút và clo đi cùng nhau) không thể tính lợi nhuận độc lập; phân tích theo cụm.
- **Biên ròng âm** chưa chắc là nên bỏ nếu biên đóng góp dương và sản phẩm giúp dùng hết công suất.
- **So sánh giữa các năm** cần loại trừ biến động giá nguyên liệu.

### Định dạng kết quả đầu ra

Biểu đồ phân tán đặt từng loại hóa chất theo doanh thu và biên lợi nhuận ròng, giúp thấy loại nào lớn nhưng biên thấp, loại nào nhỏ nhưng sinh lời. Kèm bảng doanh thu, giá vốn, chi phí phân bổ và ba mức biên.

**Hình mẫu (số giả định):** Polyme lỗ, phụ gia sinh lời nhất trên mỗi đồng doanh thu.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): urê có doanh thu 2.900 tỷ đồng, biên ròng 12%; NPK 1.800 tỷ đồng, biên ròng 3%; phụ gia chỉ 380 tỷ đồng nhưng biên ròng 21%; polyme 260 tỷ đồng, biên ròng −2%.

Urê là trụ cột lợi nhuận về quy mô, phụ gia là trụ cột về hiệu quả. Polyme đang lỗ sau khi phân bổ đủ chi phí; trước khi quyết định bỏ, cần xem biên đóng góp và khả năng cải thiện hiệu suất (PT 10). NPK biên mỏng, nên đòn bẩy nằm ở công suất và giá vốn.

### Tham chiếu và bối cảnh Việt Nam

- Chín tháng năm 2026, lợi nhuận sau thuế của DCM tăng 49,6% và DPM tăng 59%, trong khi DGC giảm 45,9%:[36][37][33] cùng một ngành, kết quả theo loại hóa chất đi theo hướng ngược nhau.
- Chưa có số liệu công khai về biên lợi nhuận theo loại hóa chất cho toàn ngành.

### Bổ sung kỹ thuật 2027

Áp dụng tính chi phí theo hoạt động (ABC, Activity-Based Costing) cho chi phí bán hàng và hỗ trợ kỹ thuật. Mô phỏng thay đổi cơ cấu danh mục và tác động lên tổng lợi nhuận với ràng buộc công suất.

### Hành động cải thiện chỉ số

1. Phân bổ chi phí theo hoạt động để có biên ròng đúng cho từng loại.
2. Dồn nguồn lực bán hàng, R&D cho loại có biên ròng cao và còn dư địa tăng trưởng.
3. Lập kế hoạch cải thiện hoặc rút lui cho loại có biên ròng âm kéo dài.
4. Rà soát cơ cấu danh mục mỗi năm theo chiến lược.

## PT 25. Nhu cầu thị trường cuối và phân khúc khách hàng (End-market Demand and Customer Segmentation Analysis)

**Câu hỏi kinh doanh:** Thị trường cuối và nhóm khách hàng nào tạo ra doanh thu, lợi nhuận và tăng trưởng?
**Ai dùng:** Giám đốc kinh doanh, marketing, kế hoạch

### Mục tiêu phân tích

Gắn doanh số với thị trường cuối (nông nghiệp, xây dựng, xử lý nước, dệt may, thực phẩm) và phân khúc khách hàng theo hành vi mua (khối lượng, tần suất, giá trị), để biết tăng trưởng đến từ đâu và nên dồn nguồn lực bán hàng vào nhóm khách nào.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Doanh số theo sản phẩm, khách hàng, thị trường cuối | Theo hóa đơn | CRM, ERP |
| Tần suất mua, khối lượng, giá trị đơn | Theo khách hàng | CRM |
| Thông tin khách hàng: ngành, quy mô, khu vực | Theo khách hàng | CRM |
| Dự báo tăng trưởng của các thị trường cuối | Theo năm | Thống kê, hiệp hội |
| Lợi nhuận gộp theo khách hàng | Theo khách hàng | Kế toán, CRM |

### Cách tính

```
Tỷ trọng doanh thu (%) = Doanh thu nhóm khách / Tổng doanh thu × 100
Phân nhóm khách hàng: nhóm A (khách lớn tạo phần lớn doanh thu), nhóm B (trung bình), nhóm C (nhỏ, mua lẻ)
Tăng trưởng theo thị trường cuối (%) = (Doanh thu kỳ này − Doanh thu kỳ trước) / Doanh thu kỳ trước × 100
```

So sánh tỷ trọng số khách hàng, doanh thu và lợi nhuận gộp của từng nhóm để thấy mức tập trung và nhóm nào đang được phục vụ quá nhiều hoặc quá ít so với giá trị mang lại.

### Lưu ý khi phân tích

- **Thị trường cuối** của khách hàng là nhà phân phối thường không rõ; cần hỏi thêm hoặc ước tính theo sản phẩm.
- **Phân nhóm** nên cập nhật mỗi năm vì khách hàng thay đổi quy mô.
- **Khách hàng lớn** mang lại doanh thu nhưng thường có biên thấp hơn do chiết khấu; xem cả lợi nhuận.
- **Mùa vụ** phân bón làm doanh số theo tháng biến động mạnh; so cùng kỳ.

### Định dạng kết quả đầu ra

Biểu đồ thanh xếp chồng so tỷ trọng của ba nhóm khách hàng trên số khách, doanh thu và lợi nhuận gộp, giúp thấy mức tập trung. Kèm bảng doanh thu và tăng trưởng theo thị trường cuối.

**Hình mẫu (số giả định):** 8% khách hàng tạo ra 61% doanh thu.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): nhóm A chỉ gồm 8% số khách hàng nhưng tạo 61% doanh thu và 54% lợi nhuận gộp; nhóm C chiếm 70% số khách nhưng chỉ 12% doanh thu và 15% lợi nhuận gộp.

Nhóm A cần chương trình quản lý khách hàng lớn và hợp đồng dài hạn (PT 29), nhưng tỷ trọng lợi nhuận thấp hơn tỷ trọng doanh thu cho thấy biên của nhóm này mỏng hơn. Nhóm C có biên tốt hơn tương đối, nên phục vụ qua nhà phân phối hoặc kênh số để giảm chi phí bán hàng.

### Tham chiếu và bối cảnh Việt Nam

- Xuất khẩu phân bón 11 tháng năm 2026 đạt 1,35 tỷ USD; Campuchia, Hàn Quốc và Philippines chiếm khoảng 38,5% kim ngạch, riêng Hàn Quốc đạt 117,21 triệu USD.[15]
- Ngành cao su và plastic, một thị trường cuối lớn của hóa chất, tăng 15,1% sau 11 tháng năm 2026.[1]

### Bổ sung kỹ thuật 2027

Dùng phân cụm khách hàng (clustering) trên nhiều biến (khối lượng, tần suất, biên, sản phẩm mua) thay vì chỉ xếp theo doanh thu. Dự báo nhu cầu theo thị trường cuối bằng các chỉ số dẫn dắt như diện tích gieo trồng, vốn đầu tư xây dựng.

### Hành động cải thiện chỉ số

1. Gắn mã thị trường cuối cho mọi khách hàng và sản phẩm trong CRM.
2. Xây chương trình quản lý khách hàng lớn cho nhóm A.
3. Phục vụ nhóm C qua kênh chi phí thấp.
4. Đưa thị trường cuối tăng trưởng nhanh vào ưu tiên phát triển sản phẩm.

## PT 26. Vị thế cạnh tranh: hóa chất chuyên dụng và hóa chất cơ bản (Competitive Positioning in Specialty vs. Commodity Chemicals)

**Câu hỏi kinh doanh:** Doanh nghiệp đang thắng nhờ chi phí thấp hay nhờ khác biệt, ở mảng cơ bản và mảng chuyên dụng?
**Ai dùng:** Ban điều hành, chiến lược, kinh doanh

### Mục tiêu phân tích

So sánh vị thế của doanh nghiệp ở mảng hóa chất cơ bản (cạnh tranh bằng chi phí, độ tin cậy cung ứng) và mảng hóa chất chuyên dụng (cạnh tranh bằng hiệu năng, hỗ trợ kỹ thuật), để chọn chiến lược đúng cho từng mảng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Doanh thu, biên, tăng trưởng theo mảng | Theo năm | Kế toán, CRM |
| Chi phí bán hàng, hỗ trợ kỹ thuật theo mảng | Theo năm | Kế toán |
| Giá, thị phần, sản phẩm của đối thủ | Theo năm | Giá thị trường, đối thủ |
| Giá vốn và quy mô sản xuất | Theo sản phẩm | ERP |
| Phản hồi khách hàng về giá trị sản phẩm | Theo khảo sát | CRM |

### Cách tính

```
Biên gộp, tăng trưởng doanh thu, chi phí bán hàng và kỹ thuật trên doanh thu: tính riêng cho mảng cơ bản và mảng chuyên dụng
Khoảng cách giá vốn (%) = (Giá vốn của doanh nghiệp − Giá vốn tham chiếu của đối thủ) / Giá vốn tham chiếu × 100
Mức giá cao hơn (%) = (Giá bán của doanh nghiệp − Giá thị trường) / Giá thị trường × 100
```

Ở mảng cơ bản, câu hỏi chính là khoảng cách giá vốn; ở mảng chuyên dụng, câu hỏi chính là khách hàng có trả giá cao hơn cho hiệu năng và hỗ trợ kỹ thuật không.

### Lưu ý khi phân tích

- **Ranh giới cơ bản và chuyên dụng** không cố định; một sản phẩm có thể chuyên dụng ở khách này và cơ bản ở khách khác.
- **Giá vốn của đối thủ** hiếm khi có sẵn; dùng ước tính từ công nghệ và giá nguyên liệu, ghi rõ giả định.
- **Biên cao** ở mảng chuyên dụng phải được so với chi phí bán hàng và R&D cao hơn.
- **Tăng trưởng** của mảng chuyên dụng thường đến từ số khách mới hơn là khối lượng mỗi khách.

### Định dạng kết quả đầu ra

Biểu đồ cột nhóm so mảng cơ bản và mảng chuyên dụng trên biên gộp, tăng trưởng doanh thu và chi phí bán hàng, kỹ thuật trên doanh thu, giúp thấy cái giá của biên cao. Kèm bảng so sánh với đối thủ chính.

**Hình mẫu (số giả định):** Chuyên dụng có biên gộp gần gấp ba nhưng chi phí bán hàng gần gấp bốn.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): mảng chuyên dụng có biên gộp 36% so với 13% ở mảng cơ bản, tăng trưởng 15% so với 4%, nhưng chi phí bán hàng và kỹ thuật bằng 11% doanh thu so với 3%.

Mảng chuyên dụng có biên gần gấp ba nhưng chi phí bán hàng gần gấp bốn, nên lợi thế chỉ bền khi đội kỹ thuật tạo ra giá trị mà khách hàng nhận thấy. Mảng cơ bản cần chiến lược chi phí thấp và độ tin cậy cung ứng, không nên chạy theo khác biệt.

### Tham chiếu và bối cảnh Việt Nam

- Cục Hóa chất đánh giá năng lực sản xuất hóa chất chuyên dụng, hóa chất tinh khiết và vật liệu công nghệ cao còn hạn chế.[2]
- Theo ACC, năm 2026 sản lượng hóa chất chuyên dụng của Mỹ ước giảm 2,8%, hóa chất cơ bản giảm 0,4%; năm 2027 dự báo tăng lần lượt 2,4% và 2,1%.[49]

### Bổ sung kỹ thuật 2027

Ước lượng mức sẵn lòng trả thêm của khách hàng qua phân tích kết hợp (conjoint analysis) hoặc dữ liệu đấu thầu. Mô hình giá vốn tham chiếu của đối thủ theo công nghệ và giá nguyên liệu để theo dõi khoảng cách chi phí.

### Hành động cải thiện chỉ số

1. Tách báo cáo lãi lỗ và chiến lược cho hai mảng.
2. Ở mảng cơ bản: tập trung giảm giá vốn và bảo đảm cung ứng ổn định.
3. Ở mảng chuyên dụng: bán theo giải pháp, đo giá trị mang lại cho khách hàng.
4. Định kỳ xem lại sản phẩm đang chuyển từ chuyên dụng sang cơ bản.

## PT 27. Khả thi mở rộng thị trường theo khu vực (Market Entry and Expansion Feasibility by Region)

**Câu hỏi kinh doanh:** Thị trường mới nào đáng vào, với chi phí và rào cản bao nhiêu?
**Ai dùng:** Ban điều hành, kinh doanh xuất khẩu, tài chính

### Mục tiêu phân tích

Chấm điểm các thị trường mới theo quy mô cầu, rào cản quy định, chi phí logistics, cạnh tranh và biên lợi nhuận kỳ vọng, để chọn thị trường đáng vào và cách vào (xuất khẩu trực tiếp, nhà phân phối, đối tác địa phương).

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Quy mô và tăng trưởng nhu cầu theo thị trường | Theo năm | Thống kê, hải quan, hiệp hội |
| Đối thủ, giá, thị phần tại thị trường | Theo năm | Giá thị trường, đối thủ |
| Quy định nhập khẩu, đăng ký, nhãn | Theo thị trường | Hồ sơ pháp lý |
| Thuế, cước, thời gian vận chuyển | Theo tuyến | Hải quan, TMS |
| Chi phí xây kênh bán hàng | Theo phương án | Kế hoạch kinh doanh |

### Cách tính

```
Điểm hấp dẫn = Σ (Điểm từng tiêu chí × Trọng số), điểm 1-5
Biên kỳ vọng mỗi tấn = Giá bán tại thị trường − Giá vốn − Cước, thuế − Chi phí kênh
Thời gian hoàn vốn = Chi phí vào thị trường / Lợi nhuận kỳ vọng mỗi năm
```

Chấm điểm sao cho điểm càng cao càng thuận lợi ở mọi tiêu chí (ví dụ "dễ đáp ứng quy định" thay vì "rào cản quy định"), để bản đồ đọc thống nhất.

### Lưu ý khi phân tích

- **Trọng số** phải được thống nhất với ban điều hành trước khi chấm điểm, tránh chấm điểm để hợp thức hóa lựa chọn có sẵn.
- **Số liệu thị trường nước ngoài** thường không đồng nhất; ghi rõ nguồn và năm.
- **Biên kỳ vọng** nhạy với tỷ giá và cước; mô phỏng nhiều kịch bản.
- **Quy định đăng ký hóa chất** của thị trường đích có thể mất nhiều tháng (PT 21).

### Định dạng kết quả đầu ra

Bản đồ nhiệt điểm từng thị trường theo bốn tiêu chí, ô đỏ nhạt khi dưới 3 điểm, giúp thấy thị trường nào thuận lợi đồng đều và thị trường nào có điểm nghẽn. Kèm bảng biên kỳ vọng và chi phí vào thị trường.

**Hình mẫu (số giả định):** Campuchia, Philippines dễ vào; Hàn Quốc hấp dẫn nhưng khó đáp ứng quy định.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, điểm giả định): Campuchia đạt 5/5 ở dễ đáp ứng quy định và chi phí logistics; Philippines đạt 4/5 ở ba tiêu chí. Hàn Quốc có biên kỳ vọng cao nhất (5/5) nhưng chỉ 2/5 ở dễ đáp ứng quy định. Indonesia có cầu lớn nhất nhưng biên kỳ vọng thấp.

Campuchia và Philippines phù hợp để mở rộng nhanh qua nhà phân phối. Hàn Quốc đáng đầu tư nếu doanh nghiệp chấp nhận chi phí và thời gian đáp ứng quy định; nên bắt đầu với sản phẩm đã có hồ sơ.

### Tham chiếu và bối cảnh Việt Nam

- Campuchia, Hàn Quốc và Philippines là ba thị trường xuất khẩu phân bón lớn nhất của Việt Nam 11 tháng năm 2026, chiếm khoảng 38,5% kim ngạch.[15]
- Giá xuất khẩu phân bón bình quân 9 tháng năm 2026 đạt 542,6 USD/tấn, tăng 28,4%.[16]
- Bộ Tài chính đề xuất giảm thuế xuất khẩu urê, supe lân, kali sunfat từ 5% xuống 0% (đề xuất).[31]

### Bổ sung kỹ thuật 2027

Dùng dữ liệu thương mại theo mã hàng (HS, Harmonized System) của các nước để ước tính quy mô và nguồn nhập của từng thị trường. Mô phỏng Monte Carlo cho biên kỳ vọng theo tỷ giá, cước và giá bán.

### Hành động cải thiện chỉ số

1. Thống nhất tiêu chí và trọng số chấm điểm với ban điều hành.
2. Thử nghiệm thị trường bằng nhà phân phối trước khi đầu tư kênh riêng.
3. Chuẩn bị hồ sơ đăng ký, nhãn sớm cho thị trường ưu tiên.
4. Theo dõi biên thực tế so với kỳ vọng sau mỗi quý.

## PT 28. Rủi ro sản phẩm thay thế và đối thủ cạnh tranh (Product Substitution and Competitive Threats Analysis)

**Câu hỏi kinh doanh:** Sản phẩm nào dễ bị hàng nhập giá rẻ hoặc công nghệ khác thay thế?
**Ai dùng:** Giám đốc kinh doanh, chiến lược, R&D

### Mục tiêu phân tích

Đánh giá mức đe dọa với từng sản phẩm từ hàng nhập khẩu giá rẻ, công nghệ hoặc sản phẩm thay thế, quy định môi trường và khả năng khách hàng tự sản xuất, để có biện pháp bảo vệ thị phần trước khi doanh thu giảm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Doanh thu, thị phần theo sản phẩm | Theo năm | CRM, kế toán |
| Giá và khối lượng hàng nhập khẩu cạnh tranh | Theo tháng | Hải quan, giá thị trường |
| Sản phẩm, công nghệ thay thế đang xuất hiện | Theo năm | R&D, đối thủ |
| Khách hàng chuyển nhà cung cấp, lý do | Theo khách hàng | CRM |
| Xu hướng quy định về môi trường, an toàn | Theo năm | Hồ sơ pháp lý |

### Cách tính

```
Mức đe dọa = Khả năng xảy ra (1-3) × Mức ảnh hưởng tới doanh thu (1-3)
Chênh lệch giá với hàng nhập (%) = (Giá bán của doanh nghiệp − Giá hàng nhập về tới khách) / Giá hàng nhập × 100
Tỷ lệ khách chuyển đi (%) = Số khách chuyển nhà cung cấp / Tổng số khách × 100
```

Chấm mức đe dọa cho từng tổ hợp sản phẩm và loại đe dọa, rồi xếp thành thấp, trung bình, cao.

### Lưu ý khi phân tích

- **Giá hàng nhập** phải tính về tới kho khách hàng (gồm cước, thuế), không so với giá xuất xưởng.
- **Khách hàng chuyển một phần** khối lượng là tín hiệu sớm, thường không được ghi nhận như mất khách.
- **Đe dọa từ quy định** (ví dụ hạn chế một chất) có thể là cơ hội cho sản phẩm thay thế của chính doanh nghiệp.
- **Đánh giá chủ quan** cần nhiều người tham gia để giảm thiên lệch.

### Định dạng kết quả đầu ra

Bản đồ nhiệt mức đe dọa theo sản phẩm và loại đe dọa, giúp thấy sản phẩm nào chịu nhiều đe dọa cao. Kèm bảng chênh lệch giá với hàng nhập và tỷ lệ khách chuyển đi.

**Hình mẫu (số giả định):** Hàng nhập giá rẻ đe dọa cao nhất với xút và hạt polyme.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, kịch bản giả định): xút lỏng và hạt polyme chịu đe dọa cao từ hàng nhập giá rẻ; phân NPK ở mức trung bình; phụ gia chống thấm chịu đe dọa trung bình từ công nghệ thay thế và quy định môi trường.

Với xút và polyme, câu hỏi là doanh nghiệp có lợi thế chi phí hay độ tin cậy cung ứng đủ để giữ khách không; nếu không, hợp đồng dài hạn với khách lớn là cách bảo vệ khối lượng (PT 29). Với phụ gia, đe dọa từ quy định có thể chuyển thành cơ hội nếu doanh nghiệp phát triển sản phẩm thân thiện môi trường trước.

### Tham chiếu và bối cảnh Việt Nam

- Bảy tháng năm 2026, nhập khẩu hóa chất tăng 28,8%, nhập từ Trung Quốc chiếm 45,31% kim ngạch nhập khẩu hóa chất và sản phẩm hóa chất.[10]
- Viện Nghiên cứu Chiến lược, Chính sách Công Thương cảnh báo nguy cơ hàng hóa chất giá rẻ từ Trung Quốc chuyển hướng sang Việt Nam khi chỉ số PMI ngành sản xuất Trung Quốc dưới 50 điểm.[18]

### Bổ sung kỹ thuật 2027

Theo dõi giá nhập khẩu theo mã HS hằng tháng và cảnh báo khi chênh lệch với giá bán vượt ngưỡng. Dùng mô hình dự báo khách rời bỏ trên dữ liệu đơn hàng (tần suất giảm, khối lượng giảm).

### Hành động cải thiện chỉ số

1. Theo dõi giá hàng nhập cạnh tranh về tới khách hằng tháng.
2. Phát hiện sớm khách giảm khối lượng và chủ động làm việc.
3. Ký hợp đồng dài hạn với khách lớn ở sản phẩm bị đe dọa cao.
4. Phát triển sản phẩm đáp ứng xu hướng quy định trước đối thủ.

## PT 29. Hợp đồng khách hàng và hợp đồng bao tiêu (Customer Contract and Offtake Agreement Assessment)

**Câu hỏi kinh doanh:** Hợp đồng bao tiêu nào đang có lời, đủ an toàn về công nợ và khớp với năng lực sản xuất?
**Ai dùng:** Kinh doanh, tài chính, pháp chế, kế hoạch

### Mục tiêu phân tích

Rà soát các hợp đồng khách hàng và hợp đồng bao tiêu (cam kết mua khối lượng trong nhiều năm) về điều khoản giá, khối lượng, phạt, độ linh hoạt và rủi ro công nợ, đặt cạnh dự báo nhu cầu và năng lực sản xuất, để bảo vệ doanh thu và tránh cam kết quá sức.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục hợp đồng, thời hạn, khối lượng cam kết | Theo hợp đồng | Hợp đồng, CRM |
| Điều khoản giá, công thức điều chỉnh | Theo hợp đồng | Hợp đồng |
| Điều khoản phạt, nhận hoặc trả tiền (take-or-pay) | Theo hợp đồng | Hợp đồng |
| Lịch sử nhận hàng, thanh toán của khách | Theo tháng | CRM, kế toán |
| Dự báo nhu cầu, năng lực sản xuất | Theo tháng | Kế hoạch, MES |

### Cách tính

```
Tỷ lệ thực hiện (%) = Khối lượng khách nhận (hoặc dự báo nhận) / Khối lượng cam kết × 100
Lợi nhuận hợp đồng = (Giá theo hợp đồng − Giá vốn − Chi phí giao hàng) × Khối lượng
Phần cam kết so với năng lực (%) = Tổng khối lượng cam kết / Năng lực sản xuất × 100
```

Đặt khối lượng cam kết cạnh dự báo nhận hàng của từng khách để thấy khách nào có nguy cơ nhận ít hơn cam kết (cần áp dụng điều khoản) và tổng cam kết có vượt năng lực không.

### Lưu ý khi phân tích

- **Điều khoản nhận hoặc trả tiền** chỉ có giá trị khi doanh nghiệp sẵn sàng áp dụng; ghi nhận lịch sử áp dụng thực tế.
- **Giá cố định** trong hợp đồng dài hạn là rủi ro khi giá nguyên liệu tăng; ưu tiên giá theo công thức (PT 13, 14).
- **Rủi ro công nợ** của khách hàng lớn cần được theo dõi riêng.
- **Cam kết vượt năng lực** gây phạt giao thiếu và ảnh hưởng uy tín.

### Định dạng kết quả đầu ra

Biểu đồ quả tạ so khối lượng cam kết và dự báo nhận hàng theo khách hàng, giúp thấy khách nào lệch nhiều nhất. Kèm bảng lợi nhuận, điều khoản giá, phạt và xếp hạng tín dụng theo hợp đồng.

**Hình mẫu (số giả định):** Khách C dự kiến chỉ nhận 68% lượng cam kết.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): khách A cam kết 60.000 tấn mỗi năm nhưng dự báo chỉ nhận 52.000 tấn; khách C cam kết 25.000 tấn nhưng dự báo nhận 17.000 tấn, tức 68%. Khách B và khách D dự báo nhận đủ hoặc nhiều hơn một chút.

Khách C là rủi ro lớn nhất theo tỷ lệ: cần làm việc sớm để điều chỉnh lịch nhận hàng hoặc áp dụng điều khoản, đồng thời tìm khách thay thế cho phần khối lượng dư. Tổng phần thiếu của A và C khoảng 16.000 tấn là căn cứ để điều chỉnh kế hoạch sản xuất.

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về tỷ trọng doanh thu theo hợp đồng dài hạn hoặc hợp đồng bao tiêu trong ngành hóa chất Việt Nam.
- Bối cảnh giá: giá xuất khẩu phân bón bình quân 9 tháng năm 2026 tăng 28,4%,[16] cho thấy hợp đồng giá cố định ký từ năm trước có thể đã bỏ lỡ phần tăng giá.

### Bổ sung kỹ thuật 2027

Số hóa điều khoản hợp đồng thành dữ liệu có cấu trúc (giá, khối lượng, ngày, phạt) để tự đối chiếu với thực tế nhận hàng. Dùng AI trích điều khoản từ hợp đồng, có pháp chế kiểm tra lại.

### Hành động cải thiện chỉ số

1. Số hóa toàn bộ hợp đồng còn hiệu lực theo các trường dữ liệu chuẩn.
2. Theo dõi hằng tháng khối lượng nhận so với cam kết.
3. Chuyển dần sang giá theo công thức gắn với nguyên liệu.
4. Đánh giá tín dụng khách hàng trước khi ký hoặc gia hạn hợp đồng lớn.

## PT 30. Tác động của bằng sáng chế hết hạn (Patent Expiration Impact on Competitive Positioning)

**Câu hỏi kinh doanh:** Khi bằng sáng chế hết hạn, doanh thu và biên lợi nhuận của sản phẩm sẽ giảm bao nhiêu?
**Ai dùng:** Ban điều hành, R&D, kinh doanh

### Mục tiêu phân tích

Ước tính doanh thu và biên lợi nhuận của các sản phẩm đang được bảo hộ có thể giảm bao nhiêu khi bằng sáng chế hết hạn, để chuẩn bị sản phẩm thế hệ mới, cấp phép công nghệ hoặc chiến lược giá trước thời điểm đó.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục bằng sáng chế, ngày hết hạn, sản phẩm được bảo hộ | Theo bằng | Hồ sơ pháp lý |
| Doanh thu, biên của sản phẩm được bảo hộ | Theo năm | Kế toán, CRM |
| Đối thủ chuẩn bị sản phẩm tương tự | Theo năm | Đối thủ, R&D |
| Dự án R&D thế hệ mới | Theo dự án | R&D |
| Hợp đồng cấp phép, phí bản quyền | Theo hợp đồng | Hợp đồng |

### Cách tính

```
Doanh thu chịu rủi ro = Doanh thu của sản phẩm có bằng hết hạn trong 3 năm tới
Mức giảm doanh thu dự kiến (%) = (Doanh thu năm trước khi hết hạn − Doanh thu dự báo sau hết hạn) / Doanh thu năm trước khi hết hạn × 100
Giá trị bù đắp = Doanh thu thế hệ mới + Phí cấp phép − Chi phí phát triển
```

Dựng ít nhất hai kịch bản: không có sản phẩm thay thế và có sản phẩm thế hệ mới, để thấy giá trị của việc đầu tư R&D đúng lúc.

### Lưu ý khi phân tích

- **Bảo hộ thực tế** có thể kéo dài hơn bằng sáng chế nhờ bí quyết sản xuất, khách hàng đã phê duyệt sản phẩm.
- **Bằng sáng chế ở từng nước** có ngày hết hạn và phạm vi khác nhau.
- **Tốc độ giảm giá** sau hết hạn phụ thuộc vào số đối thủ sẵn sàng; theo dõi tín hiệu từ đối thủ.
- **Đánh giá pháp lý** về phạm vi bảo hộ cần chuyên gia sở hữu trí tuệ.

### Định dạng kết quả đầu ra

Biểu đồ đường doanh thu dự báo theo năm cho hai kịch bản, có vùng tô thời điểm hết bảo hộ, giúp thấy khoảng cách giữa có và không có thế hệ mới. Kèm bảng danh mục bằng sáng chế sắp hết hạn và doanh thu chịu rủi ro.

**Hình mẫu (số giả định):** Không có thế hệ mới, doanh thu có thể giảm khoảng một nửa sau bốn năm.

### Cách diễn giải kết quả

**Ví dụ minh họa** (một loại phụ gia được bảo hộ, số giả định): doanh thu đạt 126 tỷ đồng năm 2026. Bằng sáng chế hết hạn đầu năm 2027. Không có thế hệ mới, doanh thu dự báo giảm còn 60 tỷ đồng vào năm 2030, giảm khoảng 52%. Nếu ra thế hệ mới từ năm 2028, doanh thu dự báo hồi phục lên 124 tỷ đồng vào năm 2030.

Khoảng cách giữa hai đường (64 tỷ đồng năm 2030) là giá trị kinh tế để so với chi phí phát triển thế hệ mới (PT 33). Thời điểm ra thế hệ mới càng gần ngày hết hạn càng tốt, vì doanh thu giảm nhanh nhất trong hai năm đầu.

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về bằng sáng chế hóa chất của doanh nghiệp Việt Nam và tác động của việc hết hạn.
- Cục Hóa chất đánh giá năng lực sản xuất hóa chất chuyên dụng, tinh khiết trong nước còn hạn chế,[2] nên sản phẩm hết bảo hộ của doanh nghiệp nước ngoài cũng là cơ hội cho doanh nghiệp trong nước (nhận định của tác giả).

### Bổ sung kỹ thuật 2027

Theo dõi cơ sở dữ liệu sáng chế để phát hiện bằng của đối thủ sắp hết hạn, mở cơ hội cho doanh nghiệp. Dùng AI tóm tắt phạm vi bảo hộ của các bằng liên quan, có chuyên gia xác nhận.

### Hành động cải thiện chỉ số

1. Lập danh mục bằng sáng chế và ngày hết hạn theo từng nước.
2. Khởi động dự án thế hệ mới ít nhất 3 năm trước ngày hết hạn.
3. Cân nhắc cấp phép công nghệ để giữ dòng thu sau khi hết bảo hộ.
4. Củng cố quan hệ, hỗ trợ kỹ thuật với khách hàng của sản phẩm sắp hết bảo hộ.
