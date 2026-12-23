# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Hệ thống chứa dữ liệu · 4 Ba loại so sánh · 5 Chọn biểu đồ · 6 Cấp độ dữ liệu và lộ trình áp dụng · 7 Sổ tay công thức · 8 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong công ty chứng khoán và công ty quản lý quỹ nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Khách hoạt động | Có giao dịch khớp trong 30 ngày, 90 ngày, 12 tháng; hay chỉ cần đăng nhập, có số dư | Có giao dịch khớp trong 90 ngày; nhóm có tài sản mà không giao dịch tách riêng thành "giữ tài sản" | Số khách lệch nhiều lần giữa các ngưỡng |
| Tài khoản, khách hàng | Số tài khoản, số người, số người có tài sản | Đếm theo người (mã định danh), báo kèm số tài khoản | Một người có thể mở tài khoản ở nhiều công ty |
| Giá trị giao dịch | Một chiều (giá trị khớp) hay hai chiều (mua cộng bán) | Khách: hai chiều. Thị trường: một chiều, nhân đôi khi làm mẫu số | Lệch đúng gấp đôi |
| Phạm vi thanh khoản | Một sàn hay ba sàn; khớp lệnh hay gồm thỏa thuận | Ghi rõ; tử số và mẫu số cùng phạm vi | Quý III/2026 có số khoảng 14.800[46] và khoảng 18.500 tỷ đồng mỗi phiên[21] |
| Dư nợ margin | Chỉ cho vay ký quỹ, hay gồm ứng trước tiền bán; cuối kỳ hay bình quân, đỉnh trong kỳ | Chỉ cho vay ký quỹ; lợi suất dùng bình quân, rủi ro xem cả đỉnh trong kỳ | Cuối quý III/2026 từ khoảng 402.000 tới gần 460.000 tỷ đồng tùy nguồn[8][10] |
| Doanh thu phí môi giới | Gộp hay sau phí thu hộ sở giao dịch, sau hoa hồng | Sau phí thu hộ; hoa hồng để ở chi phí | Tỷ suất phí bị thổi lên |
| Lãi tự doanh | Đã thực hiện, hay gồm đánh giá lại; gộp hay trừ lỗ | Lãi trừ lỗ, tách riêng phần chưa thực hiện | Phần đánh giá lại có thể đảo chiều trong một quý |
| Quy mô ngành quỹ | AUM gồm vốn ủy thác, hay chỉ NAV của quỹ | Báo cả hai, ghi tên từng số | Tháng 6/2026: khoảng 846.000 so với 93.000 tỷ đồng[18] |
| Dòng tiền ròng | Có tính chuyển đổi giữa các quỹ cùng công ty, lợi tức chia bằng tiền | Loại chuyển đổi nội bộ; lợi tức ghi dòng riêng | Tiền vào và tiền ra cùng bị thổi lên |
| Lợi nhuận quỹ | Theo thời gian (TWR) hay theo dòng tiền; trước hay sau phí; chỉ số giá hay có cổ tức | TWR sau phí, so với chỉ số có cổ tức; báo một, ba, năm năm | Chỉ số giá và chỉ số có cổ tức chênh vài điểm mỗi năm |
| TER | Có hay không có chi phí giao dịch chứng khoán của quỹ | Không gồm phí mua, phí bán lại; ghi rõ có chi phí giao dịch hay không | Quỹ giao dịch nhiều lệch nhiều |
| CIR | Mẫu số là doanh thu gộp hay thu nhập thuần | Thu nhập thuần sau lãi vay và chi phí trực tiếp | CIR theo doanh thu gộp thấp hơn nhiều |
| ROE, vòng quay | Vốn, tài sản cuối kỳ hay bình quân | Bình quân, nhất là năm tăng vốn | Năm tăng vốn lớn lệch vài điểm |
| Độ sẵn sàng hệ thống | Theo 24 giờ hay theo phút trong phiên | Phút trong phiên (HOSE: 255 phút khớp lệnh) | Theo 24 giờ luôn trông rất đẹp |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Khách hàng**: một người nhiều tài khoản, tài khoản đóng rồi mở lại; gộp theo mã định danh đã mã hóa, chỉ trong phạm vi đã có sự đồng ý.
2. **Tự doanh và nội bộ**: lệnh tự doanh, lệnh sửa lỗi lẫn vào giao dịch khách; tách trước khi tính thị phần và phí.
3. **Giá**: chưa điều chỉnh chia tách, cổ tức, quyền mua; giá trái phiếu ít giao dịch đứng yên nhiều ngày.
4. **Lịch giao dịch**: số phiên mỗi tháng, mỗi quý khác nhau; so bình quân phiên, chú ý tháng có Tết và nghỉ lễ.
5. **Dư nợ**: thu xếp giảm vào ngày chốt sổ; so số cuối kỳ với bình quân ngày.
6. **Quỹ**: NAV theo kỳ định giá khác nhau (ngày, tuần), chuyển đổi giữa các quỹ, quỹ đã đóng bị xóa khỏi danh sách làm bình quân đẹp hơn thực tế.
7. **Thời gian theo dõi**: nhóm chưa đủ 30 hay 90 ngày luôn có tỷ lệ thấp giả tạo; đánh dấu thay vì vẽ chung.
8. **Khách liên quan**: nhóm khách cùng nắm một mã phải gộp khi tính mức tập trung.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một lần khớp lệnh, một dòng cho một tài khoản mỗi ngày với số dư và dư nợ, một dòng cho một quỹ mỗi kỳ định giá. Khóa nối là mã khách, mã tài khoản, mã chứng khoán, mã quỹ và ngày giao dịch.

## 3. Hệ thống chứa dữ liệu

Ví dụ phần mềm thường gặp (chỉ là ví dụ, không phải khuyến nghị):

| Hệ thống | Dữ liệu điển hình | Ví dụ phần mềm |
|---|---|---|
| Lõi chứng khoán | Số dư tiền, danh mục, phí, thuế | phần mềm lõi chứng khoán của FSS, Goline, hệ thống tự phát triển |
| Quản lý lệnh (OMS, Order Management System) | Lệnh đặt, sửa, hủy, khớp | cổng đặt lệnh nội bộ, FIX gateway, Bloomberg EMSX |
| eKYC (định danh khách hàng điện tử) | Hồ sơ, bước đăng ký, lý do bị từ chối | giải pháp eKYC, mô-đun mở tài khoản trên ứng dụng |
| CRM | Người chăm sóc, kênh giới thiệu | Salesforce, Microsoft Dynamics 365, CRM nội bộ |
| Quản trị rủi ro margin | Dư nợ, tài sản bảo đảm, giải chấp | mô-đun margin của lõi chứng khoán, bảng tính hạn mức |
| Quản lý danh mục (PMS, Portfolio Management System) | Vị thế, tỷ trọng, hạn mức | Bloomberg AIM, SimCorp, hệ thống nội bộ |
| Kế toán quỹ | NAV mỗi chứng chỉ quỹ, phí | phần mềm kế toán quỹ, bảng tính NAV |
| Đại lý chuyển nhượng | Lệnh mua, bán lại, kênh | phần mềm đại lý chuyển nhượng, sổ đăng ký tại VSDC |
| Kế toán, nhân sự | Doanh thu, chi phí, vay, vốn | SAP, Oracle, Bravo, Fast |
| Dữ liệu thị trường | Giá, khối lượng, chỉ số | FiinPro, Vietstock, Bloomberg, LSEG |
| Công bố của sở giao dịch, VSDC | Thị phần, thống kê giao dịch, số tài khoản | trang công bố của HOSE, HNX, VSDC |
| Nhật ký ứng dụng | Phiên đăng nhập, bước đăng ký, lỗi, thời gian phản hồi | Firebase, AppsFlyer, nhật ký máy chủ |
| Marketing | Chi phí theo kênh, chiến dịch | Google Ads, Meta Ads, bảng chi phí chiến dịch |
| Giám sát hệ thống | Thời điểm sự cố, độ trễ | Grafana, Zabbix, Datadog |
| Ngân hàng giám sát | Đối soát tiền, chứng khoán, NAV của quỹ | sao kê, báo cáo của ngân hàng giám sát |

## 4. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Tài khoản hoạt động quý này so với cùng quý năm trước | So tháng có Tết với tháng đủ phiên giao dịch |
| Với kế hoạch hoặc giới hạn | Có trong mức cho phép? | Margin trên vốn chủ sở hữu so với hạn mức nội bộ | Chỉ so với trần pháp lý, quên hạn mức nội bộ |
| Với thị trường hoặc nhóm tương đồng | Hơn hay kém mặt bằng chung? | Lợi nhuận quỹ so với chỉ số tham chiếu | So quỹ đã trừ phí với chỉ số giá chưa tính cổ tức |

Tách phần do thị trường trước khi so với kế hoạch: một đội giữ nguyên thị phần trong lúc thị trường giảm một nửa đã làm đúng việc của mình. Với rủi ro, so với **hạn mức nội bộ** trước, trần pháp lý sau.

## 5. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp so với ngưỡng? | Thanh ngang có đường ngưỡng | PT 03, 12, 17 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 29 |
| Thay đổi theo thời gian thế nào? | Đường, có đường ngưỡng khi cần | PT 04, 10, 14, 18, 27 |
| Phần nào tạo ra mức tăng, giảm, hoặc rơi rụng qua từng bước? | Thác nước, thanh hai chiều, phễu | PT 01, 06, 07, 11, 15, 20, 25, 28 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán | PT 21 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 02, 05, 23, 24 |
| Các nhóm khác nhau thế nào, dương hay âm? | Cột, cột nhóm, cột hai chiều, khung nhỏ | PT 08, 09, 13, 16, 19, 26 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 22, 30 |

- Mỗi biểu đồ một ý, tiêu đề là câu kết luận.
- Hai số khác phạm vi (AUM và NAV, một sàn và ba sàn) không đặt chung một trục.
- Biểu đồ hiệu suất quỹ ghi rõ kỳ, chỉ số tham chiếu, trước hay sau phí; không cắt trục để phóng đại chênh lệch.

## 6. Cấp độ dữ liệu và lộ trình áp dụng

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân cấp độ là nhận định của tác giả, không phải chuẩn ngành.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Mỗi khối tự xuất báo cáo từ hệ thống riêng; định nghĩa khách hoạt động, doanh thu môi giới, AUM chưa thống nhất | PT 02, 06, 10, 14, 15, 19, 23: tài khoản hoạt động, thị phần, margin, an toàn vốn, AUM, hiệu suất, cơ cấu doanh thu |
| 2. Chuẩn hóa | Mã khách hàng nối được giao dịch, khoản vay và quỹ; chỉ số có định nghĩa chung; báo cáo ngày và tháng tự động | Thêm PT 03, 04, 07, 11, 12, 16, 24, 25, 29: CAC, giữ chân, tỷ suất phí, biên lãi, tập trung, dòng tiền, TER, CIR, sự cố |
| 3. Dự báo và tối ưu | Mô phỏng kịch bản thị trường, dự báo rời bỏ và dòng tiền, cảnh báo sớm theo ngày | Thêm PT 08, 13, 17, 20, 21, 27, 28: vòng quay, giải chấp, thanh khoản quỹ, phân rã lợi nhuận, rủi ro, giám sát |

**Kế hoạch 90 ngày để hiểu domain**

1. **Ngày 1-30: đi theo một lệnh và một đồng tiền.** Ở công ty chứng khoán, theo một lệnh từ lúc khách đặt tới lúc tiền và chứng khoán về tài khoản. Ở công ty quản lý quỹ, theo một lệnh mua chứng chỉ quỹ tới khi NAV được công bố. Vẽ lại cây chỉ số của nhóm mình phụ trách, ghi rõ mỗi con số nằm ở hệ thống nào.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi, viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với khối kinh doanh, rủi ro và tài chính. Ba điểm hay lệch nhất là khách hoạt động, giá trị giao dịch một hay hai chiều, và margin có gồm ứng trước tiền bán hay không.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ doanh thu môi giới giảm nhanh hơn thị trường. Đi xuống cây chỉ số để tìm nguyên nhân, trình bày kết quả kèm hành động đề xuất và người phụ trách.

**Vai trò của AI.** AI hỗ trợ được ở ba tầng: phát hiện bất thường (tài khoản gần ngưỡng ký quỹ, dòng tiền rút tăng đột ngột, chênh lệch đối soát), trả lời câu hỏi bằng ngôn ngữ tự nhiên, và hỗ trợ quyết định (thứ tự khách cần liên hệ, kịch bản giảm dư nợ). AI chỉ trả lời đúng khi định nghĩa chỉ số đã thống nhất. Trợ lý AI cần kiểm soát ai được xem gì, truy vết được câu trả lời, và **không tự đưa khuyến nghị mua bán cho khách**.

## 7. Sổ tay công thức

Bản rút gọn; điều kiện áp dụng và lưu ý nằm trong file PT.

| PT | Chỉ số chính | Công thức rút gọn |
|---|---|---|
| 01 | Tỷ lệ kích hoạt 30 ngày | Tài khoản có giao dịch trong 30 ngày / Tài khoản mở thành công |
| 02 | Tỷ lệ tài khoản hoạt động | Tài khoản giao dịch trong 90 ngày / Tổng tài khoản |
| 03 | CLV/CAC | Giá trị vòng đời khách / Chi phí có một khách kích hoạt |
| 04 | Tỷ lệ giữ chân theo quý | Khách còn giao dịch ở quý n / Khách kích hoạt ban đầu |
| 05 | Tỷ trọng doanh thu phân khúc | Doanh thu phân khúc / Tổng doanh thu khách hàng |
| 06 | Thị phần môi giới | Giao dịch hai chiều của khách / (2 × Giá trị khớp thị trường) |
| 07 | Tỷ suất phí thực thu | Doanh thu phí / Giá trị giao dịch hai chiều |
| 08 | Vòng quay tài sản khách hàng | Giá trị giao dịch năm / Tài sản bình quân |
| 09 | Tỷ lệ khách phái sinh lỗ | Khách lỗ ròng / Khách có giao dịch phái sinh |
| 10 | Margin trên vốn chủ sở hữu | Dư nợ margin / Vốn chủ sở hữu |
| 11 | Biên lãi thuần margin | Lợi suất cho vay − Chi phí vốn trên dư nợ |
| 12 | Tỷ trọng dư nợ theo mã | Dư nợ phân bổ cho mã / Tổng dư nợ |
| 13 | Dư nợ bị gọi ký quỹ | Dư nợ dưới ngưỡng duy trì / Tổng dư nợ |
| 14 | Tỷ lệ vốn khả dụng | Vốn khả dụng / Tổng giá trị rủi ro |
| 15 | Tăng trưởng hữu cơ | (Tiền vào − Tiền ra) / AUM đầu kỳ |
| 16 | Dòng tiền ròng | Giá trị mua − Giá trị bán lại |
| 17 | Tỷ lệ đáp ứng thanh khoản | Tài sản bán được 7 ngày / Nhu cầu rút 7 ngày khi căng thẳng |
| 18 | Tỷ lệ duy trì đầu tư định kỳ | Người còn mua ở tháng n / Người bắt đầu |
| 19 | Lợi nhuận vượt trội | Lợi nhuận quỹ − Lợi nhuận chỉ số tham chiếu |
| 20 | Đóng góp phân bổ, chọn cổ phiếu | Chênh tỷ trọng × Chênh lợi nhuận ngành; Tỷ trọng × Chênh lợi nhuận trong ngành |
| 21 | Tỷ số Sharpe | (Lợi nhuận − Lãi suất phi rủi ro) / Độ biến động |
| 22 | Sai số bám chỉ số | Độ lệch chuẩn chênh lệch lợi nhuận ngày × √250 |
| 23 | Tỷ trọng doanh thu định kỳ | (Lãi margin + Phí quản lý, lưu ký) / Tổng doanh thu |
| 24 | TER | Tổng chi phí hoạt động của quỹ / NAV bình quân |
| 25 | CIR | Chi phí hoạt động / Thu nhập thuần |
| 26 | ROE | Biên lợi nhuận ròng × Vòng quay tài sản × Đòn bẩy |
| 27 | VaR 99% một ngày | Mức lỗ chỉ 1% số ngày có thể vượt qua |
| 28 | Tỷ lệ cảnh báo có giá trị | Cảnh báo dẫn tới điều tra / Tổng cảnh báo |
| 29 | Độ sẵn sàng hệ thống | (Phút giao dịch − Phút gián đoạn) / Phút giao dịch |
| 30 | Tỷ lệ NAV đúng hạn | Số kỳ công bố đúng hạn / Tổng số kỳ định giá |

## 8. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|---|---|---|
| AUM | Assets Under Management | Tổng tài sản quản lý |
| CAC | Customer Acquisition Cost | Chi phí có được một khách hàng |
| CCP | Central Counterparty | Đối tác bù trừ trung tâm |
| CIR | Cost-to-Income Ratio | Tỷ lệ chi phí trên thu nhập |
| CLV | Customer Lifetime Value | Giá trị vòng đời khách hàng |
| CRM | Customer Relationship Management | Quản lý quan hệ khách hàng |
| eKYC | Electronic Know Your Customer | Định danh khách hàng điện tử |
| ETF | Exchange-Traded Fund | Quỹ hoán đổi danh mục, giao dịch trên sàn |
| GDP | Gross Domestic Product | Tổng sản phẩm quốc nội |
| HHI | Herfindahl-Hirschman Index | Chỉ số đo mức tập trung |
| HNX | Hanoi Stock Exchange | Sở Giao dịch Chứng khoán Hà Nội |
| HOSE | Ho Chi Minh Stock Exchange | Sở Giao dịch Chứng khoán Thành phố Hồ Chí Minh |
| IPO | Initial Public Offering | Chào bán cổ phiếu lần đầu ra công chúng |
| Margin | Margin lending | Cho vay ký quỹ mua chứng khoán |
| NAV | Net Asset Value | Giá trị tài sản ròng |
| NIM | Net Interest Margin | Biên lãi thuần |
| OMS | Order Management System | Hệ thống quản lý lệnh |
| PMS | Portfolio Management System | Hệ thống quản lý danh mục |
| ROE | Return on Equity | Lợi nhuận trên vốn chủ sở hữu |
| SIP | Systematic Investment Plan | Kế hoạch đầu tư định kỳ |
| TER | Total Expense Ratio | Tổng tỷ lệ chi phí của quỹ |
| TWR | Time-Weighted Return | Lợi nhuận theo thời gian |
| VaR | Value at Risk | Giá trị chịu rủi ro |
| VSDC | Vietnam Securities Depository and Clearing Corporation | Tổng công ty Lưu ký và Bù trừ chứng khoán Việt Nam |

## Nguồn

- [8] [24h: Ai đang nắm rủi ro từ khối margin gần nửa triệu tỷ đồng](https://www.24h.com.vn/kinh-doanh/ai-dang-nam-rui-ro-tu-khoi-margin-gan-nua-trieu-ty-dong-c161a1811552.html)
- [10] [VietTimes: Doanh thu margin tăng, vì sao lợi nhuận công ty chứng khoán vẫn giảm](https://viettimes.vn/doanh-thu-margin-tang-vi-sao-loi-nhuan-cong-ty-chung-khoan-van-giam-post208879.html)
- [18] [Investing.com dẫn Ủy ban Chứng khoán Nhà nước: Đa dạng hóa các loại hình quỹ sau nâng hạng](https://vn.investing.com/news/stock-market-news/ubcknn-len-ke-hoach-da-dang-hoa-cac-loai-hinh-quy-sau-nang-hang-2718407)
- [21] [Vietstock qua Investing.com: Vốn ngoại chưa đảo chiều, cần thêm lực đỡ từ tổ chức trong nước](https://vn.investing.com/news/stock-market-news/von-ngoai-chua-dao-chieu-thanh-khoan-thu-hep-can-them-luc-do-tu-nha-dau-tu-to-chuc-trong-nuoc-2790001)
- [46] [Chuyển động Thị trường: Một rủi ro tiềm ẩn đằng sau con số margin kỷ lục](https://chuyendongthitruong.vn/mot-rui-ro-tiem-an-dang-sau-con-so-margin-ky-luc-346519.html)
