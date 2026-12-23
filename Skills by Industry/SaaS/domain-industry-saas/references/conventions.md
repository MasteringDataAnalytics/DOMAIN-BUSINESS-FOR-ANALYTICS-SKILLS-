# Quy ước: định nghĩa, dữ liệu, bản đồ phân tích, công thức, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu · Bản đồ phân tích và ba cột mốc (từ Chương 3 của ebook) · Sổ tay công thức · Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| MRR | Tiền thu trong tháng; doanh thu ghi nhận; giá trị thuê bao quy tháng | Giá trị thuê bao đang hiệu lực quy về tháng, sau chiết khấu, trước VAT | Hợp đồng trả trước năm tạo đỉnh gấp 12 lần vào tháng thu tiền |
| Khách hàng | Công ty, tài khoản, chi nhánh, người dùng | Đơn vị ký hợp đồng, trả tiền | Một công ty nhiều tài khoản làm số khách và churn lệch |
| Churn | Theo khách hay doanh thu; tháng hay năm; mẫu số có khách mới không | Ghi cả hai, theo tháng, mẫu số là khách đầu kỳ | Nhân tháng với 12 thay vì lãi kép: 3%/tháng là khoảng 31%/năm, không phải 36% |
| NRR, GRR | Nhóm khách đầu kỳ hay mọi khách; 12 tháng hay quý | Nhóm khách hiện hữu đầu kỳ, 12 tháng | Đưa khách mới vào làm NRR cao giả |
| CAC | Chỉ quảng cáo; cả lương bán hàng, marketing, hoa hồng đối tác | Toàn bộ chi phí bán hàng và marketing kỳ trước chia khách mới kỳ này, ghi rõ | Chỉ tính quảng cáo làm CAC thấp hơn nhiều lần |
| Hoàn vốn CAC | Trên doanh thu hay lợi nhuận gộp | Trên lợi nhuận gộp | Tính trên doanh thu ngắn hơn khoảng một phần tư nếu biên gộp 75% |
| Kích hoạt | Đăng nhập lần đầu; hoàn thành một hành động giá trị | Hành động có tương quan với giữ chân, tìm bằng dữ liệu | Đếm đăng nhập làm tỷ lệ kích hoạt cao mà không dự báo được giữ chân |
| Doanh thu | Trước hay sau VAT; tiền thu hay ghi nhận theo kỳ dịch vụ | Ghi nhận theo kỳ dịch vụ, trước VAT; tiền thu trước nằm ở tài khoản 3387 | Lẫn tiền thu với doanh thu làm sai cả tăng trưởng và biên |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Tài khoản không trả phí**: gói miễn phí, dùng thử, tài khoản nội bộ, tài khoản thử nghiệm của đội bán hàng phải tách riêng.
2. **Trùng khách**: một công ty đăng ký nhiều lần, nhiều mã số thuế hoặc chi nhánh; ghép trước khi đếm.
3. **Gia hạn ghi thành bán mới**: hợp đồng gia hạn có mã khách cũ không; nếu không thì MRR mới cao giả và churn cao giả cùng lúc.
4. **Ngày hiệu lực**: ngày ký, ngày thu tiền, ngày bắt đầu dịch vụ khác nhau; MRR theo ngày bắt đầu dịch vụ.
5. **Tiền tệ, VAT, chiết khấu**: thống nhất trước khi cộng.
6. **Sự kiện sản phẩm**: sự kiện có gắn mã tài khoản trả phí không; sự kiện từ bot, kiểm thử tự động phải loại.

## 3. Mã nối dữ liệu

```text
Mã khách (công ty) + phân khúc, ngành, quy mô
   → Hợp đồng, thuê bao (gói, giá, chiết khấu, ngày bắt đầu, kỳ hạn, kỳ thanh toán)
      → Hóa đơn, thanh toán (ngày thu, số tiền, VAT) · Doanh thu ghi nhận theo kỳ
         → Tài khoản, người dùng (vai trò) → Sự kiện sử dụng (tính năng, thời điểm)
            → Ticket hỗ trợ, khảo sát NPS · Cơ hội bán hàng, lead (nguồn, kênh, đối tác)
```

Chỗ đứt thường gặp nhất là giữa CRM (cơ hội, hợp đồng) và hệ thống thanh toán (khác mã khách), và giữa sự kiện sản phẩm với mã khách trả phí. Khi thiết kế bảng dữ liệu, giữ một dòng cho một thuê bao trong một tháng (bảng MRR), một dòng cho một sự kiện, một dòng cho một hóa đơn.

## Chương 3. Bản đồ 35 phân tích

35 phân tích không phải là 35 báo cáo rời rạc. Chúng là các góc nhìn khác nhau vào cùng một doanh nghiệp, và chỉ phát huy giá trị khi dùng chung dữ liệu, chung định nghĩa chỉ số và cùng hướng tới một quyết định kinh doanh cụ thể.

### 3.1 Toàn cảnh 35 phân tích

| Nhóm | Các phân tích | Câu hỏi chung | Người dùng chính |
|---|---|---|---|
| A. Tài chính và doanh thu (01-11) | Giá vốn, tăng trưởng MRR, ACV, ARPU, doanh thu chưa thực hiện, doanh thu mở rộng, doanh thu đã ký chưa ghi nhận, mức tập trung doanh thu, độ chính xác dự báo, tác động chiết khấu, doanh thu trên mỗi nhân viên | Doanh thu có bền, có lời và có dự báo được không? | Giám đốc tài chính, ban điều hành |
| B. Bán hàng và marketing (12-19) | Chuyển đổi miễn phí sang trả phí, lead thành khách hàng, CAC, chu kỳ bán hàng, hiệu quả bán hàng, hoàn vốn CAC, chuyển đổi từ mức sử dụng sang thuê bao, đóng góp của đối tác | Mỗi đồng chi cho tăng trưởng tạo ra bao nhiêu doanh thu, bao lâu thì thu lại? | Giám đốc kinh doanh, marketing |
| C. Giữ chân và thành công khách hàng (20-28) | Phân khúc khách hàng, gia hạn hợp đồng, NRR, tỷ lệ rời bỏ, CLV, FCR, NPS, hiệu quả đội thành công khách hàng, hiệu quả đội hỗ trợ | Khách hàng có ở lại, chi thêm và giới thiệu người khác không? | Giám đốc thành công khách hàng, chăm sóc khách hàng |
| D. Sản phẩm và mức độ sử dụng (29-35) | Tích hợp hệ sinh thái, thời gian tới giá trị đầu tiên, hiệu quả onboarding, mức dùng theo gói, chỉ số sử dụng, độ gắn bó sản phẩm, thời gian tới giá trị cốt lõi | Khách hàng có thực sự dùng và nhận được giá trị không? | Giám đốc sản phẩm |

**Bảng 3.1.** 35 phân tích theo 4 nhóm. Nguồn: khung Umbrex[U], MDA sắp xếp lại.

### 3.2 Ba cột mốc cho mỗi chỉ số: mục tiêu, thực tế quốc tế và điều chỉnh cho Việt Nam

Nhiều "quy tắc ngón tay cái" quen thuộc trong tài liệu SaaS lạc quan hơn số liệu khảo sát gần đây. Ebook dùng ba cột cho các chỉ số quan trọng nhất:

| Chỉ số | Mốc thường dùng | Trung vị khảo sát 2025-2026 | Điều chỉnh cho SaaS doanh nghiệp nhỏ Việt Nam (nhận định) |
|---|---|---|---|
| NRR | Trên 100% là tốt[U] | 101% toàn mẫu; 98% với hợp đồng dưới 12.000 USD/năm[4]; 82% trên dữ liệu billing của ChartMogul[47] | Dùng mốc của nhóm hợp đồng nhỏ nhất làm trần; theo dõi GRR song song |
| GRR | Càng gần 100% càng tốt | 91% toàn mẫu; từ 90% trở lên là mức "tối thiểu"[4][48] | Đo theo đợt hết hạn hợp đồng năm |
| Thời gian hoàn vốn CAC | Dưới 12 tháng[U] | 16 tháng (nhóm tốt nhất 6, kém nhất 24)[5] | Tính trên lợi nhuận gộp, tách theo kênh đối tác |
| CLV/CAC | Từ 3 lần trở lên[U] | 3,3 lần; nhóm tốt nhất 5 lần[7] | Thận trọng vì vòng đời ước tính từ dữ liệu ngắn |
| Chuyển đổi miễn phí sang trả phí | Trên 5% là tốt[U] | 3-5% "tốt", 6-8% "rất tốt"[49] | Đo theo đợt đăng ký, tách dùng thử và gói miễn phí |
| Tỷ lệ kích hoạt | Không có mốc trong khung gốc | SaaS: trung bình 36%, trung vị 30%[6] | Định nghĩa mốc kích hoạt riêng cho từng sản phẩm |

**Bảng 3.2.** Mốc tham chiếu ba cột cho các chỉ số chính. Nguồn: như trích dẫn; cột cuối là nhận định của tác giả.

**Hình 3.1. NRR giảm KHI giá trị hợp đồng giảm, nên SaaS giá thấp cần mốc riêng** (NRR và GRR trung vị theo giá trị hợp đồng năm (ACV), %, khảo sát 2025). Nguồn: SaaS Capital 2025, tổng hợp bởi Digital Applied[4].

### 3.3 Nên bắt đầu từ đâu?

Nhận định của tác giả: với doanh nghiệp SaaS Việt Nam mới xây năng lực phân tích, nên ưu tiên theo thứ tự sau:

1. **Dựng nền doanh thu định kỳ.** Bảng thuê bao chuẩn, MRR theo kỳ dịch vụ và đối chiếu doanh thu chưa thực hiện (PT 02, PT 05).
2. **Đo giữ chân.** Gia hạn theo đợt hết hạn, GRR, NRR và tỷ lệ rời bỏ (PT 21, PT 23).
3. **Đo kinh tế đơn vị.** CAC và thời gian hoàn vốn theo kênh (PT 14, PT 17).
4. **Nối dữ liệu sản phẩm.** Mốc kích hoạt và mức sử dụng làm chỉ báo dẫn trước của rời bỏ (PT 30, PT 33, PT 34).
5. **Mở rộng sang dự báo và tối ưu.** Dự báo doanh thu, tác động chiết khấu, hiệu quả đội thành công khách hàng.

> **ĐIỂM CẦN NHỚ**
> 35 phân tích chia thành 4 nhóm; mỗi nhóm có một Driver Tree cho thấy các chỉ số con cùng đẩy một kết quả chung.
> Mỗi chỉ số quan trọng nên có ba mốc: mục tiêu, trung vị quốc tế và điều chỉnh cho Việt Nam.
> Bắt đầu từ nền doanh thu định kỳ và giữ chân trước khi tối ưu tăng trưởng.

## Sổ tay công thức

| Nhóm | Chỉ số | Công thức |
|---|---|---|
| Tài chính | Biên lợi nhuận gộp | (Doanh thu - Giá vốn) / Doanh thu × 100 |
| Tài chính | Tốc độ tăng MRR | (MRR cuối kỳ - MRR đầu kỳ) / MRR đầu kỳ × 100 |
| Tài chính | MRR cuối kỳ | MRR đầu kỳ + Mới + Mở rộng + Quay lại - Giảm gói - Rời bỏ |
| Tài chính | ACV | Tổng giá trị hợp đồng / Số năm của hợp đồng |
| Tài chính | ARPU | Doanh thu định kỳ / Số khách hàng đang trả phí |
| Tài chính | Doanh thu chưa thực hiện | Tổng tiền đã thu - Doanh thu đã ghi nhận |
| Tài chính | Tỷ lệ doanh thu mở rộng | Doanh thu mở rộng / MRR đầu kỳ × 100 |
| Tài chính | Backlog | Tổng giá trị hợp đồng - Doanh thu đã ghi nhận |
| Tài chính | Mức tập trung doanh thu | Doanh thu nhóm khách hàng lớn nhất / Tổng doanh thu × 100 |
| Tài chính | Độ chính xác dự báo | (1 - \|(Thực tế - Dự báo) / Dự báo\|) × 100 |
| Tài chính | Mức chiết khấu bình quân | Tổng chiết khấu / Tổng giá trị theo giá niêm yết × 100 |
| Tài chính | Doanh thu trên mỗi nhân viên | Tổng doanh thu / Số FTE bình quân |
| Tăng trưởng | Chuyển đổi miễn phí sang trả phí | Số người trả phí / Số người dùng miễn phí × 100 |
| Tăng trưởng | Lead thành khách hàng | Số lead thành khách hàng / Tổng số lead × 100 |
| Tăng trưởng | CAC | Chi phí bán hàng và marketing / Số khách hàng mới |
| Tăng trưởng | Chu kỳ bán hàng | Ngày ký - Ngày liên hệ đầu tiên |
| Tăng trưởng | Magic Number | Chênh lệch ARR của quý / Chi phí bán hàng và marketing của quý |
| Tăng trưởng | Thời gian hoàn vốn CAC | CAC / (ARPU × Biên lợi nhuận gộp) |
| Tăng trưởng | Chuyển đổi người dùng tích cực | Số người dùng tích cực trả phí / Số người dùng tích cực × 100 |
| Tăng trưởng | Tỷ trọng doanh thu từ đối tác | Doanh thu từ đối tác / Tổng doanh thu × 100 |
| Giữ chân | Tỷ lệ gia hạn | Số hợp đồng gia hạn / Số hợp đồng đến hạn × 100 |
| Giữ chân | NRR | (Đầu kỳ + Mở rộng - Giảm gói - Rời bỏ) / Đầu kỳ × 100 |
| Giữ chân | GRR | (Đầu kỳ - Giảm gói - Rời bỏ) / Đầu kỳ × 100 |
| Giữ chân | Tỷ lệ rời bỏ khách hàng | Số khách hàng mất / Số khách hàng đầu kỳ × 100 |
| Giữ chân | Rời bỏ doanh thu ròng | (Doanh thu mất - Doanh thu mở rộng) / Doanh thu đầu kỳ × 100 |
| Giữ chân | CLV | ARPU × (1 / Tỷ lệ rời bỏ tháng) × Biên lợi nhuận gộp |
| Giữ chân | FCR | Số ticket giải quyết ngay lần đầu / Tổng số ticket × 100 |
| Giữ chân | NPS | Tỷ lệ người ủng hộ - Tỷ lệ người phản đối |
| Giữ chân | Số khách hàng mỗi CSM | Tổng số khách hàng / Số CSM |
| Giữ chân | Số ticket mỗi khách hàng | Tổng số ticket / Số khách hàng duy nhất |
| Sản phẩm | Số tích hợp mỗi khách hàng | Tổng số tích hợp đang dùng / Tổng số khách hàng |
| Sản phẩm | TTFV, TTV | Ngày đạt mốc giá trị - Ngày đăng ký (hoặc ngày bắt đầu onboarding) |
| Sản phẩm | Tỷ lệ hoàn tất onboarding | Số người hoàn tất / Số người bắt đầu × 100 |
| Sản phẩm | DAU/MAU | DAU / MAU × 100 |
| Sản phẩm | Tỷ lệ giữ chân | Khách hàng đầu kỳ còn ở lại cuối kỳ / Khách hàng đầu kỳ × 100 |

**Bảng A.1.** Các công thức chính dùng trong ebook. Nguồn: khung Umbrex[U] và bổ sung của tác giả.

## Thuật ngữ

| Thuật ngữ | Giải thích |
|---|---|
| ACV (Annual Contract Value) | Giá trị hợp đồng năm, tổng giá trị hợp đồng chia số năm |
| ARPU, ARPA | Doanh thu bình quân mỗi người dùng hoặc mỗi tài khoản trong một kỳ |
| ARR (Annual Recurring Revenue) | Doanh thu định kỳ hằng năm, thường bằng MRR × 12 |
| Backlog | Doanh thu đã ký trong hợp đồng nhưng chưa được ghi nhận |
| CAC (Customer Acquisition Cost) | Chi phí bán hàng và marketing để có một khách hàng mới |
| Churn | Rời bỏ, phần khách hàng hoặc doanh thu mất đi trong kỳ |
| CLV (Customer Lifetime Value) | Giá trị vòng đời khách hàng |
| Cohort | Nhóm khách hàng hoặc người dùng bắt đầu cùng một kỳ, dùng để theo dõi theo thời gian |
| COGS (Cost of Goods Sold) | Giá vốn, chi phí trực tiếp để cung cấp dịch vụ |
| CSM (Customer Success Manager) | Chuyên viên thành công khách hàng |
| DAU, WAU, MAU | Người dùng hoạt động hằng ngày, hằng tuần, hằng tháng |
| Deferred revenue | Doanh thu chưa thực hiện, tiền thu trước cho dịch vụ chưa cung cấp (tài khoản 3387) |
| FCR (First Contact Resolution) | Tỷ lệ giải quyết yêu cầu ngay lần liên hệ đầu tiên |
| Freemium | Mô hình cho dùng miễn phí phiên bản giới hạn, thu phí tính năng nâng cao |
| FTE (Full-Time Equivalent) | Số nhân sự quy đổi toàn thời gian |
| GRR (Gross Revenue Retention) | Tỷ lệ giữ chân doanh thu gộp, không tính mở rộng |
| Magic Number | ARR mới tạo ra trên mỗi đồng chi cho bán hàng và marketing, quy đổi năm |
| MQL, SQL | Lead đạt tiêu chí của marketing; lead được đội bán hàng xác nhận có nhu cầu |
| MRR (Monthly Recurring Revenue) | Doanh thu định kỳ hằng tháng, tính theo kỳ dịch vụ |
| NPS (Net Promoter Score) | Chỉ số sẵn lòng giới thiệu |
| NRR (Net Revenue Retention) | Tỷ lệ giữ chân doanh thu ròng, có tính mở rộng |
| Onboarding | Quá trình đưa khách hàng mới bắt đầu sử dụng sản phẩm |
| PLG (Product-Led Growth) | Tăng trưởng dẫn dắt bởi sản phẩm |
| RPO (Remaining Performance Obligations) | Nghĩa vụ thực hiện còn lại theo chuẩn mực quốc tế, gần với backlog |
| Rule of 40 | Tổng tốc độ tăng trưởng và biên lợi nhuận, kỳ vọng từ 40% |
| SaaS (Software as a Service) | Phần mềm cung cấp dưới dạng dịch vụ thuê bao |
| TCV (Total Contract Value) | Tổng giá trị hợp đồng |
| TTFV, TTV | Thời gian tới giá trị đầu tiên; thời gian tới giá trị cốt lõi |
