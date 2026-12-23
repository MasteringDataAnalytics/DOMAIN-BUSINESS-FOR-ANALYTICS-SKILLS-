# Quy ước: định nghĩa, dữ liệu, bản đồ phân tích, công thức, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu · Bản đồ phân tích (từ Chương 3 của ebook) · Sổ tay công thức · Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong ngân hàng bán lẻ nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Số dư | Cuối kỳ, bình quân tháng, bình quân ngày | Bình quân ngày cho NIM, lợi suất, chi phí vốn; cuối kỳ cho quy mô | Dư nợ dồn cuối kỳ làm NIM tính trên số cuối kỳ thấp hơn thực tế |
| Nợ xấu | Nhóm 3-5 nội bảng; gồm nợ đã bán cho Công ty Quản lý tài sản của các tổ chức tín dụng (VAMC) và nợ ngoại bảng; một ngân hàng, nhóm niêm yết, toàn hệ thống | Nhóm 3-5 nội bảng của ngân hàng đang xét, ghi phạm vi | Cùng năm 2025: 1,69% (không gồm ngân hàng yếu kém) và 4,3% (toàn hệ thống) |
| Khách hàng hoạt động | Có giao dịch chủ động trong 30, 90 ngày; có số dư; có đăng nhập ứng dụng | Có giao dịch chủ động trong 90 ngày, không tính phí, lãi tự động | Đếm tài khoản đăng ký làm sản phẩm mỗi khách và CAC trông đẹp hơn nhiều |
| CASA | Tiền gửi không kỳ hạn của cá nhân, hay của mọi khách | Ghi rõ phạm vi khách hàng; tính trên bình quân | Gộp tiền gửi thanh toán của doanh nghiệp làm CASA bán lẻ cao giả |
| Thu nhập hoạt động (TOI) | Có hoặc không gồm thu hồi nợ đã xử lý, lãi từ chứng khoán | NII cộng thu nhập ngoài lãi thuần, tách khoản bất thường | Thu nhập bất thường làm CIR giảm giả |
| LTV | Trên giá mua, giá định giá ban đầu, giá định giá lại | Dư nợ hiện tại trên giá định giá gần nhất, ghi ngày định giá | LTV ban đầu che rủi ro khi giá nhà giảm |
| DTI | Chỉ khoản vay đang xét, hay mọi nghĩa vụ trả nợ; thu nhập trước hay sau thuế | Mọi nghĩa vụ trả nợ hằng tháng trên thu nhập sau thuế đã xác minh | Bỏ thẻ tín dụng, vay tiêu dùng nơi khác làm DTI thấp giả |
| Rời bỏ | Đóng tài khoản, ngủ đông, chuyển số dư đi | Ghi rõ; theo dõi cả ba với khung thời gian chung | Chỉ đếm đóng tài khoản bỏ sót phần lớn khách đã rời thật |
| Phạm vi pháp nhân | Riêng lẻ ngân hàng mẹ, hợp nhất gồm công ty tài chính, chứng khoán | Ghi rõ; so cùng phạm vi | Nợ xấu công ty tài chính cao hơn nhiều làm thay đổi số hợp nhất |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Mã khách hàng**: một người có nhiều mã giữa hệ thống lõi, thẻ, ngân hàng số. Ghép theo mã định danh đã chuẩn hóa trước khi đếm khách, sản phẩm mỗi khách.
2. **Kỳ và ngày chốt**: số liệu ngân hàng khác nhau có thể chốt ở quý khác nhau; không ghép vào một biểu đồ.
3. **Khoản vay tái cơ cấu, gia hạn**: có cờ riêng không; thiếu cờ thì nhóm nợ và roll rate đều sai.
4. **Giao dịch nội bộ, hoàn tiền, đảo bút toán**: loại khỏi số giao dịch khách hàng.
5. **Tài khoản ngủ đông, tài khoản của nhân viên, tài khoản thử nghiệm**: tách riêng khỏi khách hoạt động.
6. **Tiền tệ và quy đổi**: số dư ngoại tệ quy theo tỷ giá ngày nào.
7. **Dữ liệu cá nhân**: chỉ lấy trường cần cho câu hỏi, ẩn danh trước khi phân tích, theo Luật Bảo vệ dữ liệu cá nhân 2025.

## 3. Mã nối dữ liệu

```text
Mã khách hàng (CIF) + phân khúc, kênh mở
   → Tài khoản, khoản vay, thẻ (mã sản phẩm, ngày mở, lãi suất, kỳ hạn)
      → Giao dịch (kênh, loại, số tiền, thời điểm) · Lịch trả nợ, nhóm nợ theo kỳ
         → Tài sản bảo đảm (giá định giá, ngày định giá)
            → Sự kiện số (đăng nhập, xác thực, cảnh báo gian lận) · Khiếu nại, khảo sát
```

Chỗ đứt thường gặp nhất là giữa hệ thống thẻ và hệ thống lõi (khác mã khách), và giữa ứng dụng ngân hàng số với giao dịch (sự kiện không gắn mã khách). Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một giao dịch, một dòng cho một khoản vay trong một kỳ, một dòng cho một phiên ứng dụng.

## Chương 3. Bản đồ 45 phân tích

45 phân tích không phải là 45 báo cáo rời rạc. Chúng là các góc nhìn khác nhau vào cùng một ngân hàng, và chỉ phát huy giá trị khi dùng chung dữ liệu, chung định nghĩa chỉ số và cùng hướng tới một quyết định kinh doanh cụ thể.

### 3.1 Toàn cảnh 45 phân tích

| # | Phân tích | Nhóm | Chỉ số chính | Người dùng chính |
|---|---|---|---|---|
| 1 | Phân khúc khách hàng và thâm nhập sản phẩm | A | Tỷ lệ thâm nhập sản phẩm theo phân khúc | Khối bán lẻ, Marketing |
| 2 | Mức độ hài lòng và NPS | A | NPS, CSAT | Trải nghiệm khách hàng |
| 3 | Hiệu quả bán chéo, bán gia tăng | A | Số sản phẩm trên mỗi khách hàng | Khối bán lẻ |
| 4 | Giá trị vòng đời và chi phí có được khách hàng | A | CLV, CAC, CLV/CAC | Marketing, Tài chính |
| 5 | Hành trình khách hàng | A | Tỷ lệ rời bỏ theo bước | Trải nghiệm khách hàng, Số |
| 6 | Nhân khẩu học và hành vi tài chính | A | Số dư, tần suất giao dịch theo nhóm | Khối bán lẻ |
| 7 | Công cụ quản lý tài chính cá nhân | A | Tỷ lệ sử dụng, mức gắn kết theo tính năng | Số |
| 8 | Sức khỏe tài chính và sử dụng hạn mức | A | Tỷ lệ sử dụng hạn mức tín dụng | Rủi ro, Bán lẻ |
| 9 | Lợi nhuận và rủi ro theo phân khúc | A | Lợi nhuận ròng trên khách hàng, tỷ lệ vỡ nợ | Ban điều hành |
| 10 | Giữ chân khách hàng và tài khoản ngủ đông | A | Tỷ lệ giữ chân, tỷ lệ tái kích hoạt | Khối bán lẻ |
| 11 | Chương trình điểm thưởng thẻ | A | Tỷ lệ đổi điểm, ROI chương trình | Thẻ |
| 12 | Hiệu quả chăm sóc khách hàng | A | FCR, thời gian xử lý | Dịch vụ khách hàng |
| 13 | Danh mục tiền gửi và cho vay bán lẻ | B | Tăng trưởng, NIM, nợ quá hạn | Ban điều hành |
| 14 | Rủi ro và định giá danh mục cho vay nhà ở | B | LTV hiện tại, tỷ lệ vỡ nợ | Rủi ro |
| 15 | Kỳ hạn tài khoản tiết kiệm và đầu tư | B | Thời gian gắn bó bình quân | Nguồn vốn |
| 16 | Đa dạng hóa danh mục cho vay theo ngành | B | Tỷ trọng ngành, NPL theo ngành | Rủi ro |
| 17 | LTV và DTI của khoản vay nhà ở | B | LTV, DTI | Rủi ro, Tín dụng |
| 18 | Sản phẩm vay hợp nhất nợ | B | Tỷ lệ ứng viên, DTI sau hợp nhất | Sản phẩm |
| 19 | Hành vi trả nợ và quản lý nợ xấu | B | Tỷ lệ vỡ nợ, tỷ lệ thu hồi | Thu hồi nợ |
| 20 | Tuân thủ rủi ro trong vận hành | C | Tỷ lệ hoàn tất KYC, số vi phạm | Tuân thủ |
| 21 | Chất lượng tín dụng và trích lập dự phòng | C | NPL, tỷ lệ bao phủ nợ xấu | Rủi ro, Tài chính |
| 22 | Phát hiện và ngăn chặn gian lận | C | Tỷ lệ phát hiện, cảnh báo sai | Chống gian lận |
| 23 | Khởi tạo và thẩm định khoản vay | C | Thời gian xử lý, chi phí mỗi hồ sơ | Tín dụng |
| 24 | Hiệu quả vận hành và CIR | C | CIR, thu nhập trên nhân viên | Ban điều hành |
| 25 | Chi phí tuân thủ | C | Chi phí tuân thủ trên chi phí hoạt động | Tuân thủ, Tài chính |
| 26 | An toàn vốn và kiểm tra sức chịu đựng | C | CET1, CAR trước và sau kịch bản | Quản lý tài sản nợ, Rủi ro |
| 27 | Hiệu quả mạng lưới chi nhánh | D | Lợi nhuận, CIR theo chi nhánh | Mạng lưới |
| 28 | Hiệu quả kênh phục vụ | D | Chi phí trên doanh thu theo kênh | Kênh phân phối |
| 29 | Tối ưu mạng lưới ATM | D | Tỷ lệ sử dụng, lợi nhuận mỗi máy | Vận hành |
| 30 | Mức độ sử dụng ngân hàng số | E | Tỷ lệ chấp nhận, người dùng hoạt động | Số |
| 31 | Bảo mật và xác thực mobile banking | E | Tỷ lệ xác thực thành công, sự cố | An toàn thông tin |
| 32 | Hiệu năng hệ thống ngân hàng lõi | E | Thời gian xử lý, thời gian gián đoạn | Công nghệ |
| 33 | Độ nhạy lãi suất và NIM | F | Chênh lệch kỳ hạn định giá lại, NIM | Quản lý tài sản nợ |
| 34 | Chênh lệch lãi suất và định giá | F | Chênh lệch lãi suất theo sản phẩm | Nguồn vốn, Sản phẩm |
| 35 | Tài chính toàn diện | G | Tỷ lệ thâm nhập theo vùng | Chiến lược |
| 36 | Tăng trưởng và ổn định tiền gửi | G | Tăng trưởng tiền gửi, CASA, chi phí vốn | Nguồn vốn |
| 37 | Sản phẩm quản lý tài sản và đầu tư | G | Tỷ lệ thâm nhập, doanh thu | Quản lý tài sản |
| 38 | Phụ thuộc thu nhập phí | G | Tỷ trọng phí trong tổng thu nhập | Tài chính |
| 39 | Dịch vụ thanh toán | G | Số lượng, giá trị giao dịch | Thanh toán |
| 40 | Dịch vụ cá nhân hóa | G | Tỷ lệ sử dụng, tỷ lệ giữ chân | Khối bán lẻ |
| 41 | Sở hữu sản phẩm theo hộ gia đình | G | Số sản phẩm trên mỗi hộ | Khối bán lẻ |
| 42 | Vòng đời sản phẩm và tỷ lệ rời bỏ | G | Tỷ lệ rời bỏ theo giai đoạn | Sản phẩm |
| 43 | Trả nợ trước hạn và tái cấp vốn | G | Tỷ lệ trả trước, tái cấp vốn | Tín dụng, Nguồn vốn |
| 44 | Tích lũy tài sản hộ gia đình | G | Tốc độ tăng tài sản ròng | Chiến lược |
| 45 | Hoạch định tăng trưởng và mở rộng thị trường | G | Thị phần, quy mô thị trường | Ban điều hành |

**Bảng 3.1.** Toàn cảnh 45 phân tích, nhóm, chỉ số chính và người dùng chính. Nguồn: khung 45 phân tích của Umbrex[U], MDA biên soạn và bổ sung người dùng chính.

### 3.2 Nên bắt đầu từ đâu?

Không ngân hàng nào triển khai cả 45 phân tích cùng lúc. Nhận định của tác giả: với bối cảnh năm 2026-2027, nhóm ưu tiên đầu tiên nên gồm các phân tích gắn trực tiếp với áp lực lớn nhất của ngành là nguồn vốn và biên lãi (33, 34, 36), chất lượng tín dụng tiêu dùng (8, 19, 21) và chống gian lận trên kênh số (22, 31). Nhóm thứ hai là các phân tích tạo tăng trưởng thu nhập trên mỗi khách hàng (1, 3, 4, 10, 41). Các phân tích còn lại có thể triển khai dần khi nền dữ liệu đã ổn định.

> **ĐIỂM CẦN NHỚ**
> 45 phân tích chia thành 7 nhóm; mỗi nhóm có một Driver Tree cho thấy các chỉ số con cùng đẩy một kết quả chung.
> 45 phân tích dùng chung một nền dữ liệu khách hàng, sản phẩm và giao dịch; xây nền chung trước sẽ rẻ hơn xây từng báo cáo riêng.
> Ưu tiên phân tích theo áp lực kinh doanh hiện tại: nguồn vốn, chất lượng tín dụng tiêu dùng, gian lận trên kênh số.

## Sổ tay công thức

| Nhóm | Chỉ số | Công thức |
|---|---|---|
| Khách hàng | Tỷ lệ thâm nhập sản phẩm | Khách hàng dùng sản phẩm / Tổng khách hàng phân khúc × 100 |
| Khách hàng | NPS | % người ủng hộ − % người phản đối |
| Khách hàng | Tỷ lệ bán chéo | Tổng số sản phẩm / Tổng số khách hàng |
| Khách hàng | CLV | (Doanh thu năm − Chi phí phục vụ năm) × Giữ chân / (1 + Chiết khấu − Giữ chân) |
| Khách hàng | CAC | Chi phí tìm khách hàng / Số khách hàng mới |
| Khách hàng | Tỷ lệ sử dụng hạn mức | Dư nợ tín dụng / Tổng hạn mức × 100 |
| Khách hàng | Tỷ lệ giữ chân | Khách hàng còn lại / Khách hàng đầu kỳ × 100 |
| Khách hàng | Tỷ lệ kích hoạt lại | Tài khoản kích hoạt lại / Tài khoản ngủ đông được tiếp cận × 100 |
| Khách hàng | ROI chương trình điểm thưởng | (Doanh thu tăng thêm − Chi phí) / Chi phí |
| Khách hàng | FCR | Vụ giải quyết lần đầu / Tổng số vụ × 100 |
| Danh mục | Tăng trưởng tiền gửi, cho vay | (Kỳ này − Kỳ trước) / Kỳ trước × 100 |
| Danh mục | Lợi suất cho vay | Thu nhập lãi cho vay / Dư nợ bình quân × 100 |
| Danh mục | LTV | Dư nợ còn lại / Giá trị tài sản hiện tại × 100 |
| Danh mục | DTI | Nghĩa vụ trả nợ hằng tháng / Thu nhập gộp hằng tháng × 100 |
| Danh mục | NPV danh mục | Σ dòng tiền dự kiến kỳ t / (1 + lãi suất chiết khấu)^t |
| Danh mục | Tỷ trọng ngành | Dư nợ ngành / Tổng dư nợ × 100 |
| Danh mục | Tỷ lệ thu hồi | Số tiền thu hồi / Tổng giá trị vỡ nợ × 100 |
| Rủi ro | Tỷ lệ nợ xấu | Nợ nhóm 3-5 / Tổng dư nợ × 100 |
| Rủi ro | LLR | Dự phòng / Nợ xấu × 100 |
| Rủi ro | Cost of risk (chi phí rủi ro tín dụng) | Chi phí dự phòng / Dư nợ bình quân × 100 |
| Rủi ro | Tỷ lệ phát hiện gian lận | Gian lận phát hiện / Tổng gian lận × 100 |
| Rủi ro | Tỷ lệ cảnh báo sai | Giao dịch hợp lệ bị gắn cờ / Tổng giao dịch bị gắn cờ × 100 |
| Rủi ro | CET1, vốn cấp 1, CAR | Vốn tương ứng / RWA × 100 |
| Vận hành | CIR | Chi phí hoạt động / Thu nhập hoạt động × 100 |
| Vận hành | Tỷ lệ chi phí tuân thủ | Chi phí tuân thủ / Chi phí hoạt động × 100 |
| Vận hành | Chi phí khởi tạo bình quân | Chi phí khởi tạo / Số khoản vay xử lý |
| Kênh | Chi phí trên doanh thu kênh | Chi phí kênh / Doanh thu kênh × 100 |
| Kênh | Tỷ lệ sử dụng ATM | Giao dịch / Công suất tối đa × 100 |
| Kênh | Tỷ lệ gián đoạn | Giờ gián đoạn / Tổng giờ vận hành × 100 |
| Tài chính | NIM | (Thu nhập lãi − Chi phí lãi) / Tài sản sinh lãi bình quân × 100 |
| Tài chính | Chênh lệch định giá lại | RSA − RSL |
| Tài chính | Thay đổi thu nhập lãi thuần | Chênh lệch định giá lại × Thay đổi lãi suất |
| Tài chính | Spread | Lãi suất bình quân tài sản − Lãi suất bình quân nợ |
| Tăng trưởng | CASA | Tiền gửi không kỳ hạn / Tổng tiền gửi × 100 |
| Tăng trưởng | Chi phí tiền gửi bình quân | Chi phí lãi tiền gửi / Số dư tiền gửi bình quân × 100 |
| Tăng trưởng | Tỷ trọng thu nhập phí | Thu nhập phí thuần / Tổng thu nhập hoạt động (TOI) × 100 |
| Tăng trưởng | Số sản phẩm mỗi hộ | Tổng sản phẩm của các hộ / Số hộ |
| Tăng trưởng | Tỷ lệ trả trước, tái cấp vốn | Số khoản tương ứng / Tổng số khoản vay × 100 |
| Tăng trưởng | Tốc độ tích lũy tài sản | (Tài sản kỳ này − Kỳ trước) / Kỳ trước × 100 |
| Tăng trưởng | Thị phần | Dư nợ (hoặc tiền gửi) bán lẻ của ngân hàng / Tổng của thị trường × 100 |

**Bảng A.1.** Các công thức chính dùng trong ebook. Nguồn: khung Umbrex[U] và bổ sung của tác giả.

## Thuật ngữ

| Thuật ngữ | Giải thích |
|---|---|
| ALM (Asset-Liability Management) | Quản lý tài sản nợ, cân đối kỳ hạn và lãi suất giữa tài sản và nguồn vốn |
| AML (Anti-Money Laundering) | Phòng chống rửa tiền |
| BI (Business Intelligence) | Trí tuệ kinh doanh, hệ thống báo cáo và phân tích phục vụ ra quyết định |
| CAC (Customer Acquisition Cost) | Chi phí bình quân để có một khách hàng mới |
| CAR (Capital Adequacy Ratio) | Tỷ lệ an toàn vốn, tổng vốn tự có trên tài sản có rủi ro |
| CASA (Current Account Savings Account) | Tỷ lệ tiền gửi không kỳ hạn trên tổng tiền gửi |
| CCB (Capital Conservation Buffer) | Bộ đệm bảo toàn vốn |
| CET1 (Common Equity Tier 1) | Vốn chủ sở hữu cấp 1 phổ thông |
| CIC | Trung tâm Thông tin tín dụng Quốc gia Việt Nam |
| CIR (Cost-to-Income Ratio) | Tỷ lệ chi phí hoạt động trên thu nhập hoạt động |
| CLV (Customer Lifetime Value) | Giá trị vòng đời khách hàng đã quy về hiện tại |
| Core banking | Hệ thống ngân hàng lõi, ghi nhận tài khoản, số dư, giao dịch |
| Cost of risk | Chi phí dự phòng rủi ro tín dụng trên dư nợ bình quân |
| CRM (Customer Relationship Management) | Hệ thống quản lý quan hệ khách hàng |
| CSAT (Customer Satisfaction) | Mức độ hài lòng của khách hàng sau một tương tác |
| DTI (Debt-to-Income) | Tỷ lệ nghĩa vụ trả nợ hằng tháng trên thu nhập |
| ECL (Expected Credit Loss) | Tổn thất tín dụng dự kiến theo chuẩn IFRS 9 |
| FCR (First Contact Resolution) | Tỷ lệ giải quyết ngay lần liên hệ đầu tiên |
| IFRS | Chuẩn mực báo cáo tài chính quốc tế |
| KYC (Know Your Customer) | Nhận biết khách hàng |
| LDR (Loan-to-Deposit Ratio) | Tỷ lệ dư nợ cho vay trên tiền gửi |
| LLR (Loan Loss Reserve ratio) | Tỷ lệ bao phủ nợ xấu bằng dự phòng |
| LOS (Loan Origination System) | Hệ thống khởi tạo khoản vay |
| LTV (Loan-to-Value) | Tỷ lệ dư nợ trên giá trị tài sản bảo đảm |
| MFA (Multi-Factor Authentication) | Xác thực đa yếu tố |
| NII (Net Interest Income) | Thu nhập lãi thuần |
| NIM (Net Interest Margin) | Biên lãi ròng, thu nhập lãi thuần trên tài sản sinh lãi bình quân |
| NPL (Non-Performing Loan) | Nợ xấu, nợ nhóm 3 đến nhóm 5 theo quy định Việt Nam |
| NPS (Net Promoter Score) | Chỉ số sẵn lòng giới thiệu |
| Open API | Giao diện lập trình ứng dụng mở, cho phép bên thứ ba truy cập dịch vụ ngân hàng khi khách hàng đồng ý |
| PFM (Personal Financial Management) | Công cụ quản lý tài chính cá nhân trong ứng dụng ngân hàng |
| Repricing gap | Chênh lệch giữa tài sản và nợ được định giá lại trong cùng khung thời gian |
| ROE, ROA, ROTE | Lợi nhuận trên vốn chủ sở hữu, trên tổng tài sản, trên vốn chủ sở hữu hữu hình |
| RSA, RSL | Tài sản nhạy lãi suất, nợ nhạy lãi suất |
| RWA (Risk-Weighted Assets) | Tài sản có rủi ro, tài sản đã nhân hệ số rủi ro |
| SIMO | Hệ thống giám sát và quản lý rủi ro gian lận của NHNN |
| TOI (Total Operating Income) | Tổng thu nhập hoạt động |
| Vintage analysis | Phân tích chất lượng tín dụng theo đợt giải ngân |
