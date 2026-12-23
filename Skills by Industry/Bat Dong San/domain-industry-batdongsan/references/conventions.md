# Quy ước: định nghĩa, dữ liệu, bản đồ phân tích và góc nhìn, công thức, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu · Bản đồ phân tích, bản đồ mười góc nhìn và mốc tham chiếu (từ Chương 3 của ebook) · Sổ tay công thức · Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Bán hàng | Doanh số ký mới (hợp đồng mua bán, đặt cọc); doanh thu ghi nhận khi bàn giao | Ghi cả hai, cộng giá trị đã bán chưa bàn giao | 9 tháng 2026, Vinhomes: doanh số 219,6 nghìn tỷ đồng, doanh thu thuần 202.586 tỷ đồng |
| Tỷ lệ hấp thụ | Trên số mở bán trong kỳ; trên tổng nguồn cung sơ cấp | Ghi rõ mẫu số, phạm vi, kỳ | Quý III/2026: 39,3% (VARS IRE, nguồn cung mới) và khoảng 26% (DKRA, tổng nguồn cung căn hộ sơ cấp) |
| Giá | Niêm yết hay thực thu; thông thủy hay tim tường; có VAT, phí bảo trì không | Giá thực thu trên m² thông thủy, chưa VAT, ghi rõ | CBRE báo chưa VAT, DKRA đã gồm VAT |
| Tồn kho | Sản phẩm đủ điều kiện bán chưa bán; hàng tồn kho kế toán | Ghi rõ; tồn kho thị trường cho phân tích bán hàng | Tồn kho kế toán gồm cả quỹ đất và dở dang, lớn hơn nhiều |
| Lợi nhuận | Cốt lõi; gồm chuyển nhượng dự án, lãi mua rẻ, đánh giá lại | Tách lợi nhuận cốt lõi | Khoản bất thường làm một năm tăng giả |
| Lấp đầy | Theo diện tích đã ký hay đang trả tiền thuê; gồm hay không diện tích miễn thuê | Diện tích đã ký trên diện tích cho thuê thuần, ghi rõ | Diện tích miễn tiền thuê làm doanh thu thấp hơn lấp đầy gợi ý |
| Khả năng trả nợ | Theo lãi ưu đãi hay lãi thả nổi | DSR theo lãi thả nổi sau ưu đãi | Lãi thả nổi 12-15% so với ưu đãi 6-8% có thể làm khoản trả tháng tăng gần một nửa |
| Phạm vi địa lý | Tỉnh cũ hay tỉnh mới sau sắp xếp 2025 | Ghi rõ; không nối chuỗi khác phạm vi | "Thành phố Hồ Chí Minh" nhiều báo cáo gồm cả Bình Dương, Bà Rịa - Vũng Tàu cũ |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Trạng thái căn**: giữ chỗ, đặt cọc, ký hợp đồng, hủy, chuyển nhượng; căn hủy rồi bán lại không được đếm hai lần.
2. **Diện tích và giá**: cùng chuẩn diện tích, cùng cách tính VAT, phí bảo trì 2%.
3. **Ưu đãi**: chiết khấu, quà, hỗ trợ lãi suất, cam kết thuê lại phải ghi riêng từng khoản để tính giá thực thu.
4. **Lịch thanh toán**: tổng các đợt bằng 100%; đặt cọc nhà hình thành trong tương lai không quá 5%.
5. **Mã căn, mã dự án**: thống nhất giữa bảng hàng, CRM, kế toán; dự án nhiều giai đoạn có mã riêng.
6. **Kỳ và phạm vi**: số thị trường theo quý có thể thiếu một số địa phương; ghi rõ khi nối chuỗi.

## 3. Mã nối dữ liệu

```text
Quỹ đất (mã lô, pháp lý, diện tích) → Dự án, giai đoạn (mốc pháp lý, kế hoạch tài chính)
   → Sản phẩm (mã căn, loại, diện tích, giá niêm yết) → Giao dịch (giữ chỗ, cọc, hợp đồng, chính sách, đại lý)
      → Lịch thanh toán và tiền thu (đợt, ngày đến hạn, ngày thu) · Vay của người mua (ngân hàng, giải ngân)
         → Bàn giao (ngày, lỗi, bảo hành) → Doanh thu ghi nhận · Cư dân, vận hành
   → Hợp đồng thi công (gói thầu, khối lượng, đơn giá, tiến độ)
Tài sản cho thuê (mã tòa nhà) → Hợp đồng thuê (khách, diện tích, giá, ngày đáo hạn) → Thu tiền thuê, chi phí vận hành
```

Chỗ đứt thường gặp nhất là giữa bảng hàng, CRM của đại lý và kế toán công nợ (khác mã căn, hủy không đồng bộ), và giữa tiến độ pháp lý với kế hoạch bán hàng (nằm ở hai hệ thống khác nhau). Giữ một dòng cho một căn trong một trạng thái, một dòng cho một đợt thanh toán, một dòng cho một hợp đồng thuê trong một tháng.

## Chương 3. Bản đồ 45 phân tích

45 phân tích không phải là 45 báo cáo rời rạc. Chúng là các góc nhìn khác nhau vào cùng một doanh nghiệp, đi từ một lô đất đến từng căn hộ bàn giao, từ dự toán đến từng đồng tiền khách trả, và chỉ phát huy giá trị khi dùng chung dữ liệu và chung định nghĩa chỉ số.

### 3.1 Toàn cảnh 45 phân tích

| Nhóm | Các phân tích | Câu hỏi chung | Người dùng chính |
|---|---|---|---|
| A. Quỹ đất và danh mục dự án (01-07) | Quỹ đất, vị trí, hạ tầng và quy hoạch, cơ cấu sản phẩm, nguồn cung cạnh tranh, nhà ở xã hội, đấu giá đất và mua lại dự án | Phát triển gì, ở đâu, tạo quỹ đất bằng cách nào? | Đầu tư, phát triển dự án |
| B. Khả thi, chi phí và tài trợ dự án (08-12) | Hiệu quả dự án, chi phí đất, độ nhạy, cấu trúc vốn dự án, giá trị danh mục | Dự án có đáng làm không? | Đầu tư, tài chính |
| C. Bán hàng, giá và tồn kho (13-19) | Hấp thụ, bảng giá, chiết khấu, tồn kho, kênh phân phối, phễu khách hàng, doanh số và doanh thu | Bán bao nhiêu, giá nào, nhanh không? | Kinh doanh, marketing, môi giới |
| D. Thi công và chi phí xây dựng (20-23) | Tiến độ, dự toán, vật liệu và nhà thầu, chất lượng bàn giao | Xây đúng hạn, đúng tiền không? | Xây dựng, nhà thầu, kiểm soát chi phí |
| E. Khách hàng, vay mua nhà và thu tiền (24-27) | Thu tiền và công nợ, khả năng chi trả, hủy hợp đồng, trải nghiệm cư dân | Khách có trả được và hài lòng không? | Kinh doanh, tài chính, vận hành |
| F. Tài sản cho thuê và kinh doanh (28-33) | Văn phòng, bán lẻ, khu công nghiệp, đáo hạn hợp đồng thuê, NOI và định giá, khách sạn và nghỉ dưỡng | Tài sản có tạo dòng tiền ổn định không? | Cho thuê, quản lý tài sản, vận hành khách sạn |
| G. Vốn, nợ, trái phiếu và dòng tiền (34-39) | Dòng tiền, đòn bẩy, đáo hạn trái phiếu, chất lượng lợi nhuận, chi phí bộ máy, rủi ro tín dụng góc nhìn ngân hàng | Có đủ tiền đi qua chu kỳ không? | Tài chính, ban điều hành, ngân hàng |
| H. Pháp lý, tuân thủ và công trình xanh (40-42) | Tiến độ pháp lý, tuân thủ bán hàng, công trình xanh và rủi ro khí hậu | Rủi ro pháp lý nằm ở đâu? | Pháp chế, phát triển dự án |
| I. Dữ liệu thị trường và công nghệ (43-45) | Dữ liệu tin đăng, năng lực dữ liệu, chu kỳ thị trường và chỉ báo sớm | Doanh nghiệp đọc thị trường và dùng dữ liệu đủ tốt chưa? | Công nghệ, chiến lược, ban điều hành |

**Bảng 3.1.** 45 phân tích theo 9 nhóm. Nguồn: MDA biên soạn.

### 3.2 Mỗi bên trong ngành dùng phân tích nào?

Bất động sản có nhiều loại doanh nghiệp cùng tham gia một chuỗi giá trị. Bảng 3.2 cho biết mỗi góc nhìn nên bắt đầu từ những phân tích nào trong ebook.

| Góc nhìn | Câu hỏi chính | Phân tích nên đọc trước |
|---|---|---|
| Chủ đầu tư nhà ở thương mại | Phát triển gì, bán thế nào, thu tiền ra sao? | 01-05, 08-19, 20-27, 34-38, 40-41 |
| Chủ đầu tư nhà ở xã hội | Dự án có hiệu quả trong giới hạn lợi nhuận không? | 06, 08, 20-21, 24-25, 40-41 |
| Doanh nghiệp khu công nghiệp | Quỹ đất, giải phóng mặt bằng và bàn giao có kịp không? | 01, 03, 07, 30, 31, 34, 36, 40 |
| Chủ sở hữu văn phòng, trung tâm thương mại | Lấp đầy, giá thuê và hợp đồng có bền không? | 28, 29, 31, 32, 42 |
| Chủ đầu tư, nhà vận hành khách sạn và nghỉ dưỡng | Doanh thu mỗi phòng và cam kết với người mua có đủ không? | 32, 33, 42 |
| Công ty môi giới, phân phối | Kênh nào bán hiệu quả, khách nào chuyển đổi? | 13, 15, 17, 18, 43 |
| Công ty quản lý vận hành | Cư dân, khách thuê có hài lòng, phí có thu đủ không? | 23, 27, 42 |
| Ngân hàng, tổ chức tín dụng | Rủi ro cho vay dự án và cho vay mua nhà ở đâu? | 11, 25, 26, 35, 39, 45 |
| Nhà đầu tư, quỹ, công ty chứng khoán | Giá trị và chất lượng lợi nhuận của doanh nghiệp ra sao? | 12, 19, 34, 35, 36, 37, 45 |
| Nhà thầu xây dựng | Tiến độ, chi phí và rủi ro giá vật liệu? | 20, 21, 22, 23 |

**Bảng 3.2.** Bản đồ góc nhìn: mỗi bên trong ngành dùng phân tích nào. Nguồn: MDA biên soạn.

### 3.3 Mốc tham chiếu: số liệu thị trường và bối cảnh Việt Nam

| Chỉ số | Mốc thị trường | Lưu ý |
|---|---|---|
| Tỷ lệ hấp thụ nhà ở | 39,3% cả nước quý III/2026 (VARS IRE)[2]; 45% nguồn cung mới tại Thành phố Hồ Chí Minh (CBRE)[39] | Mẫu số khác nhau giữa các nguồn |
| Giá căn hộ sơ cấp | Hà Nội 86, Thành phố Hồ Chí Minh 75 triệu đồng/m², quý III/2026 (CBRE)[13] | Diện tích thông thủy, chưa VAT |
| Lãi suất vay mua nhà thả nổi | 12-15%/năm, quý III/2026 (SSI Research)[4] | Khác lãi suất ưu đãi ban đầu |
| Lấp đầy văn phòng hạng A Hà Nội | 74,1%, quý III/2026 (Cushman & Wakefield)[40] | Các hãng khác cho số khác |
| Lấp đầy khu công nghiệp miền Bắc | 65%, quý III/2026 (Cushman & Wakefield)[41] | Tính trên toàn bộ quỹ đất đang vận hành |
| Tỷ lệ nợ xấu bất động sản | 2,27%, cuối tháng 6/2026 (Ngân hàng Nhà nước)[18] | Số tổng, chưa tách theo phân khúc |

**Bảng 3.3.** Mốc tham chiếu cho các chỉ số chính. Nguồn: như trích dẫn.

### 3.4 Nên bắt đầu từ đâu?

Nhận định của tác giả: với doanh nghiệp bất động sản mới xây năng lực phân tích, nên ưu tiên theo thứ tự sau:

1. **Chuẩn hóa định nghĩa chỉ số nền.** Doanh số, doanh thu ghi nhận, backlog, tỷ lệ hấp thụ, tồn kho theo cùng một quy ước (PT 13, PT 16, PT 19).
2. **Nối bán hàng với thu tiền.** Lịch thanh toán, công nợ quá hạn, tiền khách trả trước theo từng dự án (PT 15, PT 24).
3. **Dựng dòng tiền và lịch đáo hạn nợ.** Dòng tiền theo dự án, đòn bẩy, trái phiếu đến hạn (PT 34, PT 35, PT 36).
4. **Kiểm soát tiến độ và chi phí.** Tiến độ pháp lý, tiến độ thi công, chi phí so với dự toán (PT 20, PT 21, PT 40).
5. **Mở rộng sang định giá, tài sản cho thuê và dữ liệu thị trường.** Hiệu quả dự án, NOI, dữ liệu tin đăng (PT 08, PT 32, PT 43).

> **ĐIỂM CẦN NHỚ**
> 45 phân tích chia thành 9 nhóm và phục vụ mười góc nhìn trong ngành; mỗi nhóm có một Driver Tree.
> Nhiều chỉ số vận hành chưa có benchmark công khai cho Việt Nam; so với chính mình theo thời gian.
> Bắt đầu từ chuẩn hóa chỉ số nền và dòng tiền trước khi mở rộng.

## Sổ tay công thức

| Chỉ số | Công thức |
|---|---|
| Tỷ lệ hấp thụ | Số căn bán được / Số căn chào bán trong kỳ × 100 |
| Tốc độ bán | Số căn bán được / Số tháng mở bán |
| Backlog | Doanh số lũy kế - Doanh thu đã ghi nhận |
| Hệ số backlog | Backlog / Doanh thu 12 tháng gần nhất |
| GDV | Diện tích bán được × Giá bán dự kiến |
| Biên lợi nhuận dự án | (GDV - Tổng chi phí phát triển) / GDV × 100 |
| Biên lợi nhuận gộp | (Doanh thu - Giá vốn) / Doanh thu × 100 |
| Chi phí đất mỗi m² sàn | Tổng chi phí đất / Diện tích sàn bán được |
| Giá bán hòa vốn | Giá bán làm lợi nhuận dự án bằng 0 |
| Giá thực thu | Giá niêm yết - Chiết khấu - Hỗ trợ lãi suất - Quà tặng - Hoa hồng |
| Số tháng tồn kho | Số căn tồn / Số căn bán bình quân mỗi tháng |
| Chi phí giữ hàng mỗi tháng | Giá vốn hàng tồn × Lãi suất / 12 + Chi phí quản lý |
| Tỷ lệ chuyển đổi phễu | Số khách bước sau / Số khách bước trước × 100 |
| SPI | Giá trị khối lượng hoàn thành / Giá trị khối lượng kế hoạch |
| CPI | Giá trị khối lượng hoàn thành / Chi phí thực tế |
| Tỷ lệ vượt dự toán | (Chi phí dự kiến khi hoàn thành - Dự toán) / Dự toán × 100 |
| Tỷ lệ thu đúng hạn | Tiền thu đúng hạn / Tiền đến hạn × 100 |
| LTV | Số tiền vay / Giá trị tài sản × 100 |
| DSR | Khoản trả nợ hằng tháng / Thu nhập hằng tháng × 100 |
| Tỷ lệ hủy | Số hợp đồng hủy / Số hợp đồng ký × 100 |
| Tỷ lệ lấp đầy | Diện tích đã cho thuê / Diện tích cho thuê được × 100 |
| Giá thuê hiệu dụng | Tiền thuê sau miễn giảm / (Diện tích × Số tháng) |
| WALE | Tổng (Tiền thuê năm × Số năm còn lại) / Tổng tiền thuê năm |
| NOI | Doanh thu cho thuê và dịch vụ - Chi phí vận hành tài sản |
| Cap rate | NOI / Giá trị tài sản × 100 |
| Nợ ròng trên vốn chủ | (Nợ vay + Trái phiếu - Tiền mặt) / Vốn chủ sở hữu |
| Khả năng trả lãi | Lợi nhuận trước lãi và thuế / (Lãi ghi nhận + Lãi vốn hóa) |
| Hệ số phủ đáo hạn | (Tiền mặt + Dòng tiền dự kiến 12 tháng) / Nghĩa vụ đến hạn 12 tháng |
| Tỷ lệ chuyển lợi nhuận thành tiền | Dòng tiền kinh doanh / Lợi nhuận sau thuế |
| Chi phí chậm pháp lý | Vốn đã đầu tư × Lãi suất × Số tháng chậm / 12 |
| Lợi nhuận phần nhà ở xã hội | Lợi nhuận phần nhà ở xã hội / Chi phí đầu tư phần này × 100 |
| Giá đất tối đa | GDV - Chi phí phát triển - Lợi nhuận mục tiêu |
| Tỷ lệ bỏ cọc | Lô trúng không nộp tiền / Lô trúng × 100 |
| Công suất phòng | Đêm phòng đã bán / Đêm phòng sẵn có × 100 |
| ADR | Doanh thu phòng / Đêm phòng đã bán |
| RevPAR | Doanh thu phòng / Đêm phòng sẵn có |
| LTV hiện hành | Dư nợ / Giá trị tài sản đảm bảo định giá lại × 100 |
| Tập trung dư nợ | Dư nợ 10 khách hàng lớn nhất / Tổng dư nợ × 100 |
| Chênh lệch giá sơ cấp và thứ cấp | (Giá sơ cấp - Giá thứ cấp) / Giá thứ cấp × 100 |

**Bảng A.1.** Công thức các chỉ số chính trong ebook. Nguồn: tổng hợp của tác giả.

## Thuật ngữ

| Thuật ngữ | Giải thích |
|---|---|
| Absorption rate | Tỷ lệ hấp thụ, số sản phẩm bán được trên số sản phẩm chào bán |
| ADR | Average Daily Rate, giá phòng bình quân |
| AI | Artificial Intelligence, trí tuệ nhân tạo |
| Backlog | Giá trị đã bán chưa bàn giao |
| BI | Business Intelligence, trí tuệ kinh doanh |
| Cap rate | Tỷ suất vốn hóa, NOI trên giá trị tài sản |
| CPI | Cost Performance Index, chỉ số hiệu quả chi phí |
| CRM | Customer Relationship Management, quản lý quan hệ khách hàng |
| DSR | Debt Service Ratio, tỷ lệ nghĩa vụ trả nợ trên thu nhập |
| EAC | Estimate at Completion, chi phí dự kiến khi hoàn thành |
| ERP | Enterprise Resource Planning, hoạch định nguồn lực doanh nghiệp |
| FDI | Foreign Direct Investment, đầu tư trực tiếp nước ngoài |
| GDV | Gross Development Value, tổng giá trị phát triển |
| GOP | Gross Operating Profit, lợi nhuận hoạt động gộp của khách sạn |
| GIS | Geographic Information System, hệ thống thông tin địa lý |
| HoREA | Hiệp hội Bất động sản Thành phố Hồ Chí Minh |
| IFC | International Finance Corporation, Tổ chức Tài chính quốc tế |
| IRR | Internal Rate of Return, tỷ suất hoàn vốn nội bộ |
| LTV | Loan to Value, tỷ lệ khoản vay trên giá trị tài sản |
| M&A | Mergers and Acquisitions, mua bán và sáp nhập |
| NLA | Net Leasable Area, diện tích cho thuê thực |
| NOI | Net Operating Income, thu nhập hoạt động thuần |
| NPV | Net Present Value, giá trị hiện tại ròng |
| Presales | Doanh số bán hàng, giá trị hợp đồng ký mới |
| RevPAR | Revenue per Available Room, doanh thu trên mỗi phòng sẵn có |
| RNAV | Revalued Net Asset Value, giá trị tài sản ròng đánh giá lại |
| SG&A | Selling, General and Administrative, chi phí bán hàng và quản lý |
| SPI | Schedule Performance Index, chỉ số hiệu quả tiến độ |
| Thông thủy | Diện tích sử dụng thực, tính đến mép trong tường bao |
| VARS IRE | Viện Nghiên cứu và Đánh giá thị trường bất động sản Việt Nam |
| VAT | Value Added Tax, thuế giá trị gia tăng |
| VBMA | Hiệp hội Thị trường Trái phiếu Việt Nam |
| WALE | Weighted Average Lease Expiry, thời hạn còn lại bình quân gia quyền của hợp đồng thuê |
