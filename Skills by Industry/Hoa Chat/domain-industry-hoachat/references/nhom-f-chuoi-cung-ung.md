Số trong mục "Ví dụ minh họa", "Hình mẫu" và "Ví dụ truy vết" là **số giả định** của Công ty Hóa chất Minh Họa, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Chuỗi cung ứng: dòng 16-19
- Cây chỉ số nhóm F: Chuỗi cung ứng: dòng 20-53
- PT 37. Tích hợp chuỗi cung ứng và tối ưu logistics (Supply Chain Integration and Logistics Optimization): dòng 54-117
- PT 38. Mức phụ thuộc và đa dạng hóa nhà cung cấp (Supplier Dependence and Diversification Analysis): dòng 118-181
- PT 39. Dòng thương mại toàn cầu của nguyên liệu và thành phẩm (Global Trade Flow Analysis for Raw Materials and Finished Products): dòng 182-246
- PT 40. Chất lượng và độ ổn định của nhà cung cấp (Supplier Quality and Consistency Impact Assessment): dòng 247-310
- PT 41. Cơ hội tích hợp dọc và vị trí trong chuỗi giá trị (Vertical Integration Opportunities and Value Chain Positioning): dòng 311-372

# Nhóm F: Chuỗi cung ứng

**Câu hỏi của nhóm:** Nguyên liệu và thành phẩm đang đi qua những tuyến nào, phụ thuộc vào ai, và chuỗi cung ứng có đủ sức chịu một cú sốc?

## Tổng quan nhóm Chuỗi cung ứng

Năm phân tích trong nhóm này trả lời câu hỏi: hàng đi từ nhà máy tới khách mất bao lâu và tốn bao nhiêu, nguyên liệu nào phụ thuộc vào một nhà cung cấp, nguồn nhập nào rẻ nhất khi tính đủ cước và rủi ro tuyến đường, nhà cung cấp nào giao hàng không ổn định, và khâu nào trong chuỗi giá trị nên tự làm. Năm 2026 cho thấy một nguồn nguyên liệu bị đứt có thể dừng cả một tổ hợp hóa dầu.

## Cây chỉ số nhóm F: Chuỗi cung ứng

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Chi phí cung ứng [mỗi tấn tới khách]
  - Nguyên liệu về kho
    - Giá mua, nguồn nhập [PT 38, 39]
    - (+) Chất lượng kém [PT 40]
  - (+) Logistics thành phẩm [PT 37]
  - (−) Giá trị giữ lại [nhờ tích hợp, PT 41]

### Đọc cây chỉ số này thế nào

Gốc của cây là **chi phí cung ứng mỗi tấn tới khách**, gồm ba phần. Phần thứ nhất là **chi phí nguyên liệu về tới kho**, gồm giá mua và chi phí của nguồn nhập được chọn (PT 38, 39) cộng chi phí do nguyên liệu kém chất lượng gây ra như hàng loại, dừng máy (PT 40). Phần thứ hai là **chi phí logistics thành phẩm** từ nhà máy tới khách (PT 37). Phần thứ ba là **giá trị giữ lại nhờ tích hợp dọc** (PT 41), được trừ ra khi doanh nghiệp tự làm một khâu rẻ hơn mua ngoài. Bao quanh cả cây là rủi ro: mức phụ thuộc vào một nhà cung cấp hoặc một tuyến đường không hiện ra trong chi phí cho tới khi nguồn cung bị đứt.

**Ví dụ truy vết (minh họa).** Chi phí cung ứng mỗi tấn axit sunfuric của Công ty Hóa chất Minh Họa tăng từ 1,90 triệu lên 2,25 triệu đồng. Đi xuống cây, giá lưu huỳnh về kho tăng 0,22 triệu đồng mỗi tấn axit do cước tuyến Trung Đông tăng khi tuyến qua eo biển Hormuz gián đoạn (PT 39). Chi phí chất lượng kém tăng 0,08 triệu đồng vì lưu huỳnh của nhà cung cấp B không đạt tinh khiết ở nhiều lô (PT 40). Logistics thành phẩm tăng 0,05 triệu đồng. Kết luận: đa dạng nguồn lưu huỳnh theo cả nhà cung cấp lẫn tuyến đường là việc cần làm trước.

### Dữ liệu của nhóm nằm ở đâu

Tên phần mềm chỉ là ví dụ phổ biến tại Việt Nam, không phải khuyến nghị sản phẩm.

| Hệ thống | Dùng cho PT | Ví dụ |
|---|---|---|
| Hoạch định nguồn lực (ERP) | 37, 38, 40, 41 | SAP S/4HANA, Oracle, Odoo, Bravo, Fast |
| Kế toán, tài chính | 37, 39, 40, 41 | MISA, Fast Accounting, báo cáo tài chính hợp nhất |
| Mua hàng, nhà cung cấp | 38, 39, 40, 41 | module mua hàng ERP, hồ sơ đánh giá nhà cung cấp |
| Bán hàng, khách hàng (CRM) | 37, 40, 41 | Salesforce, Dynamics 365, phần mềm bán hàng nội bộ |
| Hợp đồng, hồ sơ | 38, 39, 41 | hợp đồng, hồ sơ pháp lý, bảng tính nội bộ |
| Kiểm nghiệm (LIMS) | 38, 40 | LabWare, LabVantage, LIMS nội bộ, sổ kết quả phân tích |
| Hồ sơ pháp lý, SDS, chứng nhận | 39, 41 | cơ sở dữ liệu SDS, hồ sơ khai báo hóa chất, hồ sơ chứng nhận |
| Kho, vận tải (WMS, TMS) | 37, 39 | WMS, TMS, GPS xe bồn, phần mềm giao nhận |
| Điều hành sản xuất (MES) | 40 | MES nội bộ, AVEVA MES, nhật ký ca vận hành |
| Thống kê, giá thị trường | 39 | Cục Thống kê, Cục Hải quan, báo giá Argus, ICIS |

## PT 37. Tích hợp chuỗi cung ứng và tối ưu logistics (Supply Chain Integration and Logistics Optimization)

**Câu hỏi kinh doanh:** Hàng đi từ nhà máy tới khách mất bao lâu, tốn bao nhiêu, và chặng nào chậm nhất?
**Ai dùng:** Logistics, kinh doanh, kế hoạch

### Mục tiêu phân tích

Lập bản đồ dòng hàng từ mua nguyên liệu tới giao thành phẩm, đo thời gian và chi phí của từng chặng, tỷ lệ giao đúng hạn, đủ hàng, để tìm điểm nghẽn và cơ hội giảm chi phí logistics.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Thời gian từng chặng: chờ hàng, vận chuyển, cảng, thông quan | Theo lô hàng | TMS, giao nhận |
| Chi phí mua, kho, vận chuyển, cảng | Theo lô hàng | Kế toán, TMS |
| Tồn kho và vòng quay | Theo kho | WMS, ERP |
| Giao đúng hạn, đủ hàng của nhà cung cấp và cho khách | Theo đơn | ERP, CRM |
| Biến động nhu cầu, mẫu đặt hàng | Theo tháng | CRM |

### Cách tính

```
Thời gian giao hàng = Σ Thời gian các chặng (chờ hàng, nội địa, cảng và thông quan, quốc tế)
Chi phí logistics mỗi tấn = (Kho + Vận chuyển + Cảng, thông quan) / Khối lượng giao
Tỷ lệ giao đúng hạn, đủ hàng (OTIF, On Time In Full, %) = Số đơn giao đúng hạn và đủ hàng / Tổng số đơn × 100
```

Tách thời gian giao hàng theo chặng để biết phần nào do doanh nghiệp kiểm soát (chờ hàng, đóng gói) và phần nào phụ thuộc bên ngoài (cảng, tàu).

### Lưu ý khi phân tích

- **Mốc thời gian** phải được ghi nhận nhất quán ở mọi tuyến; thiếu mốc làm sai thời gian từng chặng.
- **Phân bón** có mùa cao điểm; thời gian cảng và cước biến động theo mùa.
- **OTIF** phải định nghĩa rõ "đúng hạn" (theo ngày khách yêu cầu hay ngày hẹn lại).
- **Hàng nguy hiểm** có ràng buộc riêng về kho và phương tiện (PT 22).

### Định dạng kết quả đầu ra

Biểu đồ thanh xếp chồng thời gian giao hàng theo tuyến, chia theo chặng, giúp thấy chặng nào chiếm nhiều thời gian nhất. Kèm sơ đồ dòng hàng, bảng chi phí mỗi tấn và tỷ lệ OTIF.

**Hình mẫu (số giả định):** Cảng và thông quan chiếm gần một phần tư thời gian tuyến đi Hàn Quốc.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): tuyến phân bón đi Hàn Quốc mất 17 ngày, trong đó 4 ngày ở cảng và thông quan, gần một phần tư; tuyến đi Campuchia bằng đường bộ mất 7 ngày; xút lỏng giao nội địa mất 2,5 ngày.

Ở tuyến Hàn Quốc, 9 ngày vận chuyển quốc tế khó rút ngắn, nhưng 3 ngày chờ hàng và 4 ngày cảng có thể giảm bằng đặt chỗ sớm và chuẩn bị chứng từ trước. OTIF thấp ở tuyến nào thì cần xem chặng nào gây trễ, không chỉ đổi nhà vận tải.

### Tham chiếu và bối cảnh Việt Nam

- Xuất khẩu phân bón 11 tháng năm 2026 đạt khoảng 2,49 triệu tấn, sang các thị trường chính như Campuchia, Hàn Quốc, Philippines.[15]
- Chưa có số liệu công khai về chi phí logistics mỗi tấn và tỷ lệ giao đúng hạn trong ngành hóa chất Việt Nam.

### Bổ sung kỹ thuật 2027

Nối dữ liệu TMS, WMS, ERP theo mã lô hàng để đo thời gian từng chặng tự động. Dùng mô hình tối ưu mạng lưới kho và tuyến, có ràng buộc hàng nguy hiểm và mùa vụ.

### Hành động cải thiện chỉ số

1. Chuẩn hóa các mốc thời gian của lô hàng trên mọi tuyến.
2. Đặt chỗ tàu và chuẩn bị chứng từ sớm cho mùa cao điểm.
3. Đo OTIF theo tuyến và theo chặng gây trễ.
4. Đánh giá phương án kho trung chuyển cho thị trường xuất khẩu lớn.

## PT 38. Mức phụ thuộc và đa dạng hóa nhà cung cấp (Supplier Dependence and Diversification Analysis)

**Câu hỏi kinh doanh:** Nguyên liệu nào đang phụ thuộc vào một nhà cung cấp hoặc một vùng địa lý?
**Ai dùng:** Mua hàng, ban điều hành, quản trị rủi ro

### Mục tiêu phân tích

Đo mức tập trung chi tiêu mua hàng vào một hoặc vài nhà cung cấp cho từng nguyên liệu, đánh giá rủi ro địa lý và điều khoản hợp đồng, để có kế hoạch đa dạng hóa trước khi nguồn cung bị gián đoạn.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Chi tiêu mua hàng theo nhà cung cấp, nguyên liệu | Theo tháng | Mua hàng, ERP |
| Vị trí, quốc gia của nhà cung cấp | Theo nhà cung cấp | Mua hàng |
| Hiệu quả giao hàng, chất lượng | Theo đơn | Mua hàng, LIMS |
| Điều khoản độc quyền, khối lượng tối thiểu | Theo hợp đồng | Hợp đồng |
| Nhà cung cấp thay thế tiềm năng | Theo nguyên liệu | Mua hàng |

### Cách tính

```
Tỷ trọng nhà cung cấp lớn nhất (%) = Chi tiêu với nhà cung cấp lớn nhất / Tổng chi tiêu cho nguyên liệu đó × 100
Chỉ số tập trung (HHI, Herfindahl-Hirschman Index) = Σ (Tỷ trọng từng nhà cung cấp, %)²
Tỷ trọng theo quốc gia (%) = Chi tiêu từ một quốc gia / Tổng chi tiêu × 100
```

Đặt ngưỡng nội bộ (ví dụ 50% cho một nhà cung cấp) để đánh dấu nguyên liệu phụ thuộc cao; ưu tiên nguyên liệu vừa phụ thuộc cao vừa quan trọng cho sản xuất.

### Lưu ý khi phân tích

- **Nhiều nhà cung cấp cùng một nguồn gốc** (cùng nhà sản xuất, cùng quốc gia) vẫn là phụ thuộc.
- **Nguyên liệu theo công nghệ bản quyền** (xúc tác) thường chỉ có một nguồn; rủi ro cần được quản lý bằng tồn kho và hợp đồng.
- **Đa dạng hóa** có chi phí (mất chiết khấu khối lượng, chi phí thẩm định); so với lợi ích giảm rủi ro.
- **Dữ liệu mua hàng** thường ghi theo nhà phân phối, che mất nhà sản xuất thật.

### Định dạng kết quả đầu ra

Biểu đồ thanh ngang xếp hạng tỷ trọng nhà cung cấp lớn nhất theo nguyên liệu, có đường ngưỡng, giúp thấy nguyên liệu nào phụ thuộc cao. Kèm bảng rủi ro địa lý và danh sách nhà cung cấp thay thế.

**Hình mẫu (số giả định):** Ba nguyên liệu phụ thuộc trên 70% vào một nhà cung cấp.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): xúc tác tổng hợp và khí thiên nhiên phụ thuộc 100% vào một nhà cung cấp, lưu huỳnh 72%. Bao bì PP dệt và phụ gia nhập khẩu dưới ngưỡng 50%.

Ba nguyên liệu vượt ngưỡng cần ba cách xử lý khác nhau: xúc tác bản quyền khó đổi, nên giữ tồn kho dự phòng và hợp đồng dài hạn; khí thiên nhiên phụ thuộc hạ tầng, nên tập trung vào điều khoản cung cấp và giá (PT 14, 36); lưu huỳnh có thể thẩm định thêm nhà cung cấp từ khu vực khác (PT 39).

### Tham chiếu và bối cảnh Việt Nam

- Bảy tháng năm 2026, nhập khẩu hóa chất và sản phẩm hóa chất từ Trung Quốc chiếm 45,31%, tăng từ 43,22% cùng kỳ.[10]
- Ngược lại, tỷ trọng Trung Quốc trong nhập khẩu phân bón 7 tháng năm 2026 giảm từ 41,89% xuống 35,2%.[17]

### Bổ sung kỹ thuật 2027

Theo dõi chỉ số tập trung theo quý và cảnh báo khi vượt ngưỡng. Lập bản đồ nhà cung cấp nhiều tầng (nhà cung cấp của nhà cung cấp) cho nguyên liệu trọng yếu.

### Hành động cải thiện chỉ số

1. Ghi nhận nhà sản xuất thật phía sau nhà phân phối trong dữ liệu mua hàng.
2. Thẩm định ít nhất một nguồn thứ hai cho nguyên liệu vượt ngưỡng.
3. Đàm phán bỏ điều khoản độc quyền, thêm linh hoạt khối lượng.
4. Giữ tồn kho dự phòng cho nguyên liệu chỉ có một nguồn.

## PT 39. Dòng thương mại toàn cầu của nguyên liệu và thành phẩm (Global Trade Flow Analysis for Raw Materials and Finished Products)

**Câu hỏi kinh doanh:** Nguồn nhập nào rẻ nhất khi tính đủ cước, thuế, thời gian và rủi ro tuyến đường?
**Ai dùng:** Mua hàng, logistics, tài chính

### Mục tiêu phân tích

Lập bản đồ các tuyến nhập nguyên liệu và xuất thành phẩm, tính chi phí về tới nơi (giá mua, cước, bảo hiểm, thuế, phí), thời gian vận chuyển và rủi ro địa chính trị của từng tuyến, để chọn nguồn và tuyến tối ưu cả về chi phí lẫn độ an toàn.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Xuất xứ, điểm đến, tuyến, phương thức | Theo lô hàng | Hải quan, giao nhận |
| Giá mua, cước, bảo hiểm, phí cảng | Theo lô hàng | Mua hàng, kế toán |
| Thuế nhập khẩu, xuất khẩu, hiệp định thương mại | Theo mã hàng, nước | Hải quan, hồ sơ pháp lý |
| Thời gian vận chuyển, chậm trễ | Theo tuyến | TMS, giao nhận |
| Rủi ro địa chính trị, gián đoạn tuyến | Theo tuyến | Giá thị trường, tin tức |

### Cách tính

```
Chi phí về tới nhà máy = Giá mua giao lên tàu (FOB, Free On Board) + Cước và bảo hiểm + Thuế + Phí cảng
Chênh lệch chi phí giữa nguồn = Chi phí về tới nhà máy nguồn A − Chi phí nguồn B
Chi phí rủi ro kỳ vọng = Xác suất gián đoạn tuyến × Chi phí khi gián đoạn (dừng máy, mua thay thế giá cao)
```

So các nguồn theo chi phí về tới nhà máy cộng chi phí rủi ro kỳ vọng, không chỉ theo giá mua.

### Lưu ý khi phân tích

- **Giá FOB thấp** có thể bị bù bởi cước cao và rủi ro tuyến dài.
- **Ưu đãi thuế** theo hiệp định thương mại cần chứng nhận xuất xứ hợp lệ.
- **Cước biến động mạnh** theo mùa và theo sự kiện; dùng bình quân nhiều tháng và kịch bản.
- **Chi phí rủi ro** khó ước lượng; ghi rõ giả định và cập nhật khi có sự kiện.

### Định dạng kết quả đầu ra

Biểu đồ thanh xếp chồng chi phí về tới nhà máy theo nguồn, chia giá mua, cước và phí, giúp thấy nguồn nào rẻ khi tính đủ. Kèm bản đồ tuyến, bảng thời gian và đánh giá rủi ro từng tuyến.

**Hình mẫu (số giả định):** Nguồn Trung Đông rẻ nhất về giá nhưng cước cao nhất và rủi ro tuyến đường lớn.

### Cách diễn giải kết quả

**Ví dụ minh họa** (amoniac nhập khẩu, số giả định): nguồn Trung Đông có giá FOB rẻ nhất, 420 USD mỗi tấn, nhưng cước và bảo hiểm cao nhất, 48 USD, nên chi phí về tới nhà máy là 474 USD. Nguồn Trung Quốc là 473 USD và Đông Nam Á là 486 USD.

Khi tính đủ, ba nguồn chênh nhau không quá 13 USD mỗi tấn, trong khi tuyến Trung Đông chịu rủi ro gián đoạn lớn. Phân bổ khối lượng cho nhiều nguồn, dù mất một ít chi phí, giúp giảm rủi ro đáng kể. Quyết định cần đặt chi phí rủi ro kỳ vọng lên bàn cân.

### Tham chiếu và bối cảnh Việt Nam

- Năm 2025, Việt Nam nhập khẩu 8 tỷ USD hóa chất, 8,1 tỷ USD sản phẩm hóa chất và 12,5 tỷ USD chất dẻo nguyên liệu;[11] xuất khẩu hóa chất gần 2,78 tỷ USD.[12]
- Gián đoạn nguồn cung qua eo biển Hormuz năm 2026 kéo giá phân bón thế giới tăng; nguồn cung đang dần phục hồi.[47] Tổ hợp Long Sơn dừng vì thiếu naphtha từ Trung Đông.[45]
- Nhập khẩu phân bón năm 2025 trên 2,19 tỷ USD, khoảng 6,19 triệu tấn.[13]

### Bổ sung kỹ thuật 2027

Dùng dữ liệu hải quan theo mã HS để theo dõi giá và nguồn nhập của toàn thị trường, so với giá mua của doanh nghiệp. Mô phỏng kịch bản gián đoạn tuyến và tác động lên sản xuất, chi phí.

### Hành động cải thiện chỉ số

1. Tính chi phí về tới nhà máy cho mọi nguồn đang dùng và nguồn tiềm năng.
2. Phân bổ khối lượng cho nhiều tuyến với nguyên liệu trọng yếu.
3. Tận dụng ưu đãi thuế theo hiệp định thương mại khi có thể.
4. Lập kế hoạch ứng phó cho tuyến có rủi ro địa chính trị cao.

## PT 40. Chất lượng và độ ổn định của nhà cung cấp (Supplier Quality and Consistency Impact Assessment)

**Câu hỏi kinh doanh:** Nhà cung cấp nào giao nguyên liệu không ổn định, và điều đó làm doanh nghiệp tốn bao nhiêu?
**Ai dùng:** Mua hàng, quản lý chất lượng, giám đốc nhà máy

### Mục tiêu phân tích

Đo chất lượng và độ ổn định của nguyên liệu từng nhà cung cấp (độ tinh khiết, tạp chất, độ lệch so với tiêu chuẩn), tác động lên sản xuất (hàng loại, dừng máy, ngộ độc xúc tác) và chi phí, để quản lý nhà cung cấp bằng dữ liệu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Kết quả kiểm nghiệm đầu vào theo lô | Theo lô nhập | LIMS |
| Chứng nhận phân tích của nhà cung cấp | Theo lô | Mua hàng, hồ sơ |
| Sự cố sản xuất liên quan nguyên liệu | Theo sự kiện | MES, nhật ký ca |
| Chi phí hàng loại, xử lý lại, khiếu nại | Theo sự kiện | Kế toán, CRM |
| Giao hàng đúng hạn | Theo đơn | Mua hàng, ERP |

### Cách tính

```
Tỷ lệ lô không đạt (%) = Số lô không đạt tiêu chuẩn / Tổng số lô nhập × 100
Độ ổn định = Độ lệch chuẩn của chỉ tiêu chất lượng theo lô
Chi phí chất lượng kém do nhà cung cấp = Hàng loại + Xử lý lại + Dừng máy + Khiếu nại có nguyên nhân từ nguyên liệu
```

Vẽ chỉ tiêu chất lượng theo từng lô với giới hạn tiêu chuẩn để thấy cả mức trung bình lẫn độ dao động; nhà cung cấp có trung bình đạt nhưng dao động lớn vẫn gây rủi ro.

### Lưu ý khi phân tích

- **Chứng nhận phân tích** của nhà cung cấp cần được đối chiếu định kỳ với kết quả kiểm nghiệm của doanh nghiệp.
- **Lấy mẫu** phải đại diện; một mẫu cho cả tàu hàng có thể bỏ sót.
- **Nguyên nhân sự cố** cần phân tích gốc rễ trước khi quy cho nhà cung cấp.
- **Tạp chất vết** (lượng rất nhỏ) có thể gây ngộ độc xúc tác dù chỉ tiêu chính đạt (PT 04).

### Định dạng kết quả đầu ra

Biểu đồ đường chỉ tiêu chất lượng theo lô của từng nhà cung cấp, có đường giới hạn tiêu chuẩn, giúp thấy nhà cung cấp nào dao động và rơi dưới ngưỡng. Kèm bảng tỷ lệ lô không đạt và chi phí chất lượng kém.

**Hình mẫu (số giả định):** Lưu huỳnh của nhà cung cấp B dưới ngưỡng tinh khiết ở 3 trong 12 lô.

### Cách diễn giải kết quả

**Ví dụ minh họa** (lưu huỳnh cho nhà máy axit, số giả định): nhà cung cấp A ổn định quanh 99,3-99,6%. Nhà cung cấp B dao động từ 98,2% tới 99,1% và có 3 trong 12 lô dưới giới hạn 98,5%, tức 25% số lô không đạt.

Nhà cung cấp B có trung bình gần đạt nhưng dao động lớn, gây khó cho vận hành và có thể ảnh hưởng tới xúc tác. Việc cần làm là yêu cầu kế hoạch cải thiện, tăng tần suất kiểm nghiệm đầu vào và đưa chất lượng vào điều khoản hợp đồng; chuyển bớt khối lượng sang nhà cung cấp A nếu B không cải thiện.

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về chất lượng nguyên liệu và hiệu quả nhà cung cấp trong ngành hóa chất Việt Nam.
- Hóa chất Đức Giang giải trình chi phí lưu huỳnh, amoniac tăng mạnh năm 2026,[35] khi giá tăng, chi phí của mỗi lô không đạt cũng tăng theo.

### Bổ sung kỹ thuật 2027

Áp dụng biểu đồ kiểm soát thống kê cho chất lượng đầu vào theo nhà cung cấp, kèm chỉ số năng lực quá trình (Cpk). Dùng mô hình liên kết chất lượng nguyên liệu với hiệu suất sản xuất để định giá tác động của chất lượng.

### Hành động cải thiện chỉ số

1. Lưu kết quả kiểm nghiệm đầu vào theo lô và nhà cung cấp trong LIMS.
2. Đối chiếu định kỳ chứng nhận phân tích với kết quả kiểm nghiệm nội bộ.
3. Đưa chỉ tiêu chất lượng và điều khoản phạt, thưởng vào hợp đồng.
4. Làm kế hoạch cải thiện cùng nhà cung cấp có dao động lớn.

## PT 41. Cơ hội tích hợp dọc và vị trí trong chuỗi giá trị (Vertical Integration Opportunities and Value Chain Positioning)

**Câu hỏi kinh doanh:** Nên tự làm khâu nào trong chuỗi giá trị, và khâu nào nên mua ngoài hoặc hợp tác?
**Ai dùng:** Ban điều hành, hội đồng quản trị, chiến lược

### Mục tiêu phân tích

Đánh giá các khâu trong chuỗi giá trị (nguyên liệu, sản xuất, logistics, phân phối) để quyết định khâu nào nên tự làm, khâu nào nên mua ngoài hoặc hợp tác, dựa trên chi phí, rủi ro, vốn đầu tư và lợi nhuận kỳ vọng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Sơ đồ chuỗi giá trị và chi phí từng khâu | Theo khâu | Kế toán, ERP |
| Hiệu quả nhà cung cấp, kênh phân phối | Theo đối tác | Mua hàng, CRM |
| Vốn đầu tư, chi phí vận hành của phương án tự làm | Theo phương án | Dự án đầu tư |
| Chiến lược tích hợp của đối thủ | Theo năm | Đối thủ |
| Ràng buộc pháp lý (cạnh tranh, đầu tư) | Theo phương án | Hồ sơ pháp lý |

### Cách tính

```
Giá trị giữ lại mỗi năm = (Chi phí mua ngoài − Chi phí tự làm) × Khối lượng + Giá trị giảm rủi ro
Giá trị hiện tại ròng (NPV, Net Present Value) = Σ Dòng tiền tăng thêm chiết khấu − Vốn đầu tư
Thời gian hoàn vốn = Vốn đầu tư / Dòng tiền tăng thêm mỗi năm
```

So các phương án trên cùng chỉ tiêu, rồi xét thêm yếu tố chiến lược.

### Lưu ý khi phân tích

- **Tích hợp dọc** làm tăng vốn cố định và giảm linh hoạt; chỉ đáng khi khâu đó là điểm rủi ro hoặc lợi nhuận lớn.
- **Chi phí tự làm** thường bị đánh giá thấp ở giai đoạn đầu (học hỏi, vận hành không ổn định).
- **Hợp tác dài hạn** có thể đạt phần lớn lợi ích với ít vốn hơn.

### Định dạng kết quả đầu ra

Hai khung biểu đồ cột đặt cạnh nhau, so các phương án tích hợp trên NPV và thời gian hoàn vốn, giúp thấy phương án nào vừa có giá trị vừa hoàn vốn nhanh. Kèm sơ đồ chuỗi giá trị và đánh giá rủi ro, chiến lược.

**Hình mẫu (số giả định):** Tự sản xuất axit có NPV cao nhất nhưng hoàn vốn chậm hơn kho cảng.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): tự sản xuất axit sunfuric thay vì mua ngoài có NPV 120 tỷ đồng nhưng hoàn vốn sau 5,5 năm; xây kho cảng riêng có NPV 45 tỷ đồng, hoàn vốn 4 năm; tự xây kênh phân phối có NPV 30 tỷ đồng, hoàn vốn 7 năm.

Tự sản xuất axit tạo giá trị lớn nhất nhưng cần vốn lớn; nếu vốn hạn chế, làm kho cảng trước để tạo dòng tiền.

### Tham chiếu và bối cảnh Việt Nam

- Hóa chất Đức Giang tích hợp từ khai thác quặng tới hóa chất; năm 2026 một khai trường quặng tạm dừng hoạt động[34] và lợi nhuận 9 tháng giảm 45,9%.[33] Tích hợp dọc mang lại lợi thế chi phí nhưng cũng tập trung rủi ro (nhận định của tác giả).
- Tổ hợp Long Sơn tích hợp từ olefin tới polyolefin nhưng vẫn phụ thuộc nguyên liệu nhập.[43][45]

### Bổ sung kỹ thuật 2027

Mô phỏng giá trị các phương án theo kịch bản giá và nhu cầu, tính cả giá trị quyền chọn.

### Hành động cải thiện chỉ số

1. Lập sơ đồ chuỗi giá trị với chi phí và rủi ro từng khâu.
2. Đánh giá các phương án trên cùng chỉ tiêu tài chính và chiến lược.
3. Ưu tiên hợp tác dài hạn khi đạt được phần lớn lợi ích với ít vốn.
