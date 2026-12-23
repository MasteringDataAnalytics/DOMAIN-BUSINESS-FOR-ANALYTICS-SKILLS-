# Quy ước: định nghĩa, dữ liệu, bản đồ phân tích, công thức, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu · Bản đồ phân tích và mốc tham chiếu (từ Chương 3 của ebook) · Sổ tay công thức · Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Sản lượng | Sản xuất; sell-in (bán cho nhà phân phối); sell-out (bán tới người tiêu dùng); tiêu dùng | Ghi rõ; phân tích nhu cầu dùng sell-out | Bốn con số sản lượng bia 2024-2025 chênh nhau hơn một tỷ lít |
| Đơn vị | Két, thùng, chai, lít, hectolit, lít cồn nguyên chất | Lít hoặc hectolit sản phẩm; lít cồn nguyên chất khi so bia với rượu mạnh | Một lít bia 5% chỉ bằng khoảng một phần tám lít rượu 40% về cồn |
| Doanh thu | Gồm hay không thuế tiêu thụ đặc biệt; trước hay sau chiết khấu, hỗ trợ điểm bán | Doanh thu thuần sau thuế tiêu thụ đặc biệt và mọi khoản giảm trừ | Thuế tăng 5 điểm mỗi năm làm doanh thu gộp tăng giả |
| Kỳ so sánh | Dương lịch; quanh Tết âm lịch | So quý 4 cộng quý 1, hoặc theo tuần tính từ Tết | Tết dịch chuyển giữa tháng 1 và tháng 2 làm sản lượng quý tăng giảm mạnh giả |
| Kênh | Tại chỗ (nhà hàng, quán) và mang về (siêu thị, tạp hóa, thương mại điện tử) | Tách hai kênh, ghi rõ nhà phân phối gán kênh thế nào | Gộp che tác động của quy định nồng độ cồn khi lái xe |
| Thị trường rượu | Phần ghi nhận chính thức; tổng ước tính gồm rượu tự nấu | Ghi rõ phạm vi | 3,41 lít so với 9,3 lít cồn nguyên chất mỗi người |
| Lợi nhuận | Hợp nhất hay thuộc cổ đông công ty mẹ | Ghi rõ, so cùng loại | Hai số của cùng một hãng có thể chênh hơn 100 tỷ đồng |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Đơn vị và quy cách**: chai 330 ml, 450 ml, lon 500 ml, két 20 hay 24 chai; quy về lít trước khi cộng.
2. **Hàng khuyến mãi, hàng tặng, vỏ chai thu hồi**: tách khỏi sản lượng bán.
3. **Hàng trả về, đổi lô, hàng cận hạn**: ghi riêng, không trừ lặng lẽ vào sell-in.
4. **Tồn kho nhà phân phối**: báo cáo có đều không; thiếu kỳ thì sell-out ước tính sai.
5. **Mã điểm bán**: một điểm bán nhiều mã giữa nhà phân phối và đội bán hàng; ghép trước khi đo độ phủ.
6. **Thuế**: giá tính thuế tiêu thụ đặc biệt và năm áp dụng của lộ trình.

## 3. Mã nối dữ liệu

```text
Lô nguyên liệu (malt, hoa bia, nho, thùng gỗ) → Mẻ nấu, lên men, ủ → Lô thành phẩm (SKU, ngày sản xuất, hạn dùng)
   → Đơn bán cho nhà phân phối (sell-in) → Tồn kho nhà phân phối
      → Đơn bán tới điểm bán, người tiêu dùng (sell-out; mã điểm bán, kênh, vùng)
         → Trưng bày, khuyến mãi tại điểm bán · Thành viên khách hàng thân thiết, thương mại điện tử
```

Chỗ đứt thường gặp nhất là giữa sell-in và sell-out (nhà phân phối không chia sẻ dữ liệu theo điểm bán) và giữa lô thành phẩm với điểm bán (khó truy vết khi thu hồi). Giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một dòng đơn hàng, một dòng cho một lần ghé điểm bán, một dòng cho một mẻ.

## Chương 3. Bản đồ 48 phân tích

48 phân tích không phải là 48 báo cáo rời rạc. Chúng là các góc nhìn khác nhau vào cùng một doanh nghiệp, đi từ người tiêu dùng đến nhà máy, từ thương hiệu đến thuế, và chỉ phát huy giá trị khi dùng chung dữ liệu và chung định nghĩa chỉ số.

### 3.1 Toàn cảnh 48 phân tích

| Nhóm | Các phân tích | Câu hỏi chung | Người dùng chính |
|---|---|---|---|
| A. Thị trường và người tiêu dùng (01-09) | Phân khúc, nhân khẩu học, khẩu vị theo vùng, xu hướng khẩu vị, kênh bán, mùa vụ, thương mại điện tử, trải nghiệm tham quan, sự kiện | Ai mua, mua gì, ở đâu, khi nào? | Marketing, kinh doanh |
| B. Thương hiệu và marketing (10-19) | Danh mục và tài sản thương hiệu, cạnh tranh, cao cấp hóa, KOL (người có ảnh hưởng), đại sứ thương hiệu, phiên bản giới hạn, thủ công và đại trà, pha chế và kết hợp, giải thưởng, trưng bày | Thương hiệu có được chọn và trả giá cao hơn không? | Marketing, thương hiệu |
| C. Đổi mới sản phẩm (20-25) | Quy trình phát triển, hương vị mới, ít và không cồn, ủ thùng gỗ, biến động theo niên vụ, tự sản xuất hay thuê ngoài | Sản phẩm mới có đúng nhu cầu và đáng đầu tư không? | R&D, sản phẩm |
| D. Chuỗi cung ứng (26-31) | Nguồn nguyên liệu, nhà phân phối, thùng gỗ sồi, dự báo thu hoạch, vi khí hậu, biến đổi khí hậu | Nguồn cung có ổn định và chi phí có kiểm soát được không? | Mua hàng, chuỗi cung ứng |
| E. Sản xuất và chất lượng (32-36) | Hiệu suất nhà máy, chiết rót, chi phí ủ và lưu kho, cảm quan, thu hồi sản phẩm | Nhà máy có hiệu quả và chất lượng có ổn định không? | Sản xuất, QA |
| F. Pháp lý và tuân thủ (37-40) | Tuân thủ chung, nồng độ cồn, nhãn hàng hóa, thuế và thuế nhập khẩu | Doanh nghiệp có tuân thủ và chịu chi phí thuế ra sao? | Pháp chế, tài chính |
| G. Tài chính và doanh thu (41-46) | Giá và biên lợi nhuận, bán trực tiếp, hiệu quả marketing, kênh phân phối, bao bì đặc biệt, khách hàng trung thành | Mỗi đồng doanh thu để lại bao nhiêu lợi nhuận? | Tài chính, kinh doanh |
| H. Phát triển bền vững (47-48) | Môi trường, vùng nguyên liệu và xuất xứ | Hoạt động có bền vững và xuất xứ có tạo giá trị không? | ESG, thương hiệu |

**Bảng 3.1.** 48 phân tích theo 8 nhóm. Nguồn: khung Umbrex[U], MDA sắp xếp lại.

### 3.2 Mốc tham chiếu: khung gốc, số liệu quốc tế và bối cảnh Việt Nam

| Chỉ số | Mốc trong khung gốc | Số liệu quốc tế | Bối cảnh Việt Nam |
|---|---|---|---|
| Hiệu suất sử dụng công suất | Gần hoặc trên 85% là dấu hiệu nghẽn[U] | Chưa có benchmark công khai cập nhật | Sabeco: công suất 3,1 tỷ lít[3]; sản lượng 2025 khoảng 1,25 tỷ lít[5] |
| Sản phẩm độ cồn thấp | Đến 3,5% ABV (nồng độ cồn theo thể tích)[U] | Bia không cồn tăng 8% về sản lượng năm 2025[26] | Chưa có số liệu thị phần công khai |
| Độ chính xác nồng độ cồn ghi trên nhãn | Ví dụ ±0,5% ABV[U] | Tùy quy định từng thị trường | Đối chiếu quy chuẩn kỹ thuật quốc gia của từng loại đồ uống |
| Độ co giãn của cầu theo giá | Công thức trong khung gốc[U] | Bia -0,46; rượu vang -0,69; rượu mạnh -0,80[40] | Chưa có ước tính riêng cho Việt Nam |
| Nước trên mỗi lít bia | Không có mốc trong khung gốc | Heineken toàn cầu 3,2 hl/hl năm 2023[41] | Chưa có số công bố của doanh nghiệp trong nước |

**Bảng 3.2.** Mốc tham chiếu cho các chỉ số chính. Nguồn: như trích dẫn.

### 3.3 Nên bắt đầu từ đâu?

Nhận định của tác giả: với doanh nghiệp rượu bia mới xây năng lực phân tích, nên ưu tiên theo thứ tự sau:

1. **Chuẩn hóa sản lượng và doanh thu.** Thống nhất thước đo sell-in, sell-out, doanh thu trước và sau thuế (PT 05, PT 41).
2. **Hiểu kênh và điểm bán.** Hiệu quả kênh, nhà phân phối và độ phủ điểm bán (PT 27, PT 44).
3. **Kiểm soát biên lợi nhuận.** Giá, chiết khấu, giá nguyên liệu và tác động thuế (PT 26, PT 40, PT 41).
4. **Theo dõi người tiêu dùng.** Phân khúc, mùa vụ, xu hướng ít và không cồn (PT 01, PT 06, PT 22).
5. **Mở rộng sang sản xuất và bền vững.** Hiệu suất nhà máy, chất lượng, nước, năng lượng, bao bì (PT 32, PT 33, PT 47).

> **ĐIỂM CẦN NHỚ**
> 48 phân tích chia thành 8 nhóm; mỗi nhóm có một Driver Tree cho thấy các chỉ số con cùng đẩy một kết quả chung.
> Nhiều chỉ số sản xuất chưa có benchmark công khai cho Việt Nam; so với chính mình theo thời gian.
> Bắt đầu từ chuẩn hóa sản lượng, doanh thu và dữ liệu kênh trước khi mở rộng.

## Sổ tay công thức

| Nhóm | Chỉ số | Công thức |
|---|---|---|
| Thị trường | Tiêu thụ bình quân đầu người | Sản lượng tiêu thụ / Dân số trưởng thành |
| Thị trường | Tỷ trọng kênh | Sản lượng kênh / Tổng sản lượng × 100 |
| Thị trường | Chỉ số mùa vụ | Sản lượng tháng / Sản lượng bình quân tháng × 100 |
| Thị trường | Sai số dự báo (MAPE) | Bình quân của \|Thực tế - Dự báo\| / Thực tế × 100 |
| Thị trường | NPS | Tỷ lệ người ủng hộ - Tỷ lệ người phản đối |
| Thương hiệu | Thị phần | Sản lượng thương hiệu / Tổng thị trường × 100 |
| Thương hiệu | Độ co giãn theo giá | % thay đổi sản lượng / % thay đổi giá |
| Thương hiệu | ROI | (Lợi nhuận tạo ra - Chi phí) / Chi phí × 100 |
| Thương hiệu | Tỷ trọng mặt kệ | Số mặt kệ của thương hiệu / Tổng số mặt kệ × 100 |
| Đổi mới | Tỷ lệ thành công sản phẩm mới | Sản phẩm đạt mục tiêu / Tổng sản phẩm ra mắt × 100 |
| Đổi mới | Tỷ lệ mua lại | Người mua lần 2 / Người mua lần 1 × 100 |
| Đổi mới | Tỷ lệ hao hụt bay hơi | (Thể tích đầu năm - Thể tích cuối năm) / Thể tích đầu năm × 100 |
| Đổi mới | Sản lượng hòa vốn | Chi phí cố định / (Giá gia công mỗi lít - Chi phí biến đổi mỗi lít) |
| Chuỗi cung ứng | Tỷ trọng nhà cung cấp lớn nhất | Giá trị mua từ nhà cung cấp lớn nhất / Tổng giá trị mua × 100 |
| Chuỗi cung ứng | Số ngày tồn kho kênh | Tồn kho tại nhà phân phối / Bán ra bình quân ngày |
| Chuỗi cung ứng | Hệ số biến thiên | Độ lệch chuẩn / Bình quân × 100 |
| Sản xuất | Mức sử dụng công suất | Sản lượng thực tế / Công suất thiết kế × 100 |
| Sản xuất | OEE | Tỷ lệ thời gian chạy × Hiệu suất tốc độ × Tỷ lệ đạt chất lượng |
| Sản xuất | Vòng quay tồn kho | Giá vốn hàng bán / Tồn kho bình quân |
| Pháp lý | Độ lệch nồng độ cồn | ABV đo được - ABV trên nhãn |
| Pháp lý | Tỷ lệ chuyển thuế vào giá | Mức tăng giá bán / Mức tăng thuế mỗi đơn vị × 100 |
| Tài chính | Biên lợi nhuận gộp | (Doanh thu thuần - Giá vốn) / Doanh thu thuần × 100 |
| Tài chính | Giá bán ròng mỗi lít | (Doanh thu - Chiết khấu) / Sản lượng |
| Tài chính | Giá trị vòng đời khách hàng | Giá trị đơn bình quân × Tần suất mua năm × Số năm gắn bó × Biên lợi nhuận |
| Tài chính | CAC | Chi phí marketing / Số khách hàng mới |
| Tài chính | Phân phối số | Điểm bán có hàng / Tổng điểm bán × 100 |
| Tài chính | Tỷ lệ giữ chân | Khách còn mua cuối kỳ / Khách đầu kỳ × 100 |
| Bền vững | Nước trên mỗi lít | Lượng nước dùng (hl) / Sản lượng (hl) |
| Bền vững | Tỷ lệ tái chế bao bì | Khối lượng tái chế / Khối lượng đưa ra thị trường × 100 |

**Bảng A.1.** Các công thức chính dùng trong ebook. Nguồn: khung Umbrex[U] và bổ sung của tác giả.

## Thuật ngữ

| Thuật ngữ | Giải thích |
|---|---|
| ABV (Alcohol by Volume) | Nồng độ cồn theo thể tích |
| Angel's share | Phần rượu bay hơi qua thớ gỗ trong quá trình ủ |
| CAC (Customer Acquisition Cost) | Chi phí để có một khách hàng mới |
| Cannibalization | Ăn mòn doanh số, sản phẩm mới lấy doanh số của sản phẩm hiện có |
| Cohort | Nhóm khách hàng bắt đầu cùng một kỳ, dùng để theo dõi theo thời gian |
| CSAT (Customer Satisfaction) | Mức độ hài lòng của khách hàng |
| DMS (Distributor Management System) | Hệ thống quản lý nhà phân phối |
| DTC (Direct-to-Consumer) | Bán trực tiếp cho người tiêu dùng |
| EPR (Extended Producer Responsibility) | Trách nhiệm mở rộng của nhà sản xuất với sản phẩm, bao bì sau tiêu dùng |
| EVFTA | Hiệp định Thương mại tự do Việt Nam - EU |
| hl/hl | Hectolít nước trên hectolít sản phẩm |
| KOL (Key Opinion Leader) | Người có ảnh hưởng |
| No/low | Nhóm sản phẩm không cồn và ít cồn |
| Off-trade | Kênh mang về: tạp hóa, siêu thị, cửa hàng tiện lợi, thương mại điện tử |
| OEE (Overall Equipment Effectiveness) | Hiệu suất thiết bị tổng thể |
| On-trade | Kênh tiêu dùng tại chỗ: quán, nhà hàng, karaoke |
| Planogram | Sơ đồ bố trí sản phẩm trên kệ |
| Route-to-market | Đường đi ra thị trường, cách sản phẩm đến tay người tiêu dùng |
| Sell-in, sell-out | Bán vào kênh (nhà sản xuất bán cho nhà phân phối); bán ra (điểm bán bán cho người tiêu dùng) |
| SKU (Stock Keeping Unit) | Mã sản phẩm theo quy cách đóng gói |
| TMĐT | Thương mại điện tử |
| Terroir | Thổ nhưỡng, tổ hợp đất, khí hậu và tập quán canh tác của một vùng |
| Vintage | Niên vụ, năm thu hoạch nho |
