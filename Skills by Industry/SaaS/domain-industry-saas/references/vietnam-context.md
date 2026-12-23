# Bối cảnh SaaS Việt Nam 2025-2027

**Số liệu chốt 12/2026.** Trước khi đưa vào báo cáo hoặc nội dung công khai, tra lại các mục đổi nhanh ở bảng dưới. Không tra được thì ghi "số tại 12/2026, cần kiểm tra lại".

| Mục đổi nhanh | Trạng thái khi chốt | Vì sao phải tra lại |
|---|---|---|
| Luật Bảo vệ dữ liệu cá nhân 91/2025 và Nghị định 356/2025 | Hiệu lực 1/1/2026; phạt tới 5% doanh thu năm trước khi chuyển dữ liệu ra nước ngoài trái phép | Hướng dẫn thi hành, thời gian chuyển tiếp cho doanh nghiệp nhỏ |
| Hóa đơn điện tử (Nghị định 70/2025), sổ kế toán hộ kinh doanh (Thông tư 152/2025) | Đang áp dụng, tạo nhu cầu phần mềm mới | Ngưỡng doanh thu, đối tượng áp dụng có thể đổi |
| Ưu đãi theo Luật Công nghiệp công nghệ số 71/2025 | Hiệu lực 1/1/2026 | Nghị định hướng dẫn ưu đãi thuế |
| Lộ trình IFRS | Chưa có thời điểm bắt buộc chính thức | Sẽ đổi cách ghi nhận doanh thu hợp đồng |
| Giá niêm yết, số khách của nhà cung cấp, quy mô thị trường | Các mốc trong năm 2025-2026 | Doanh nghiệp tự công bố, đổi thường xuyên |
| Mốc tham chiếu quốc tế (NRR, churn, hoàn vốn CAC) | Khảo sát 2025 | Cập nhật theo năm |

Mục lục: Những điểm chính · Chương 1 mô hình thuê bao, dòng chảy MRR, kinh tế đơn vị · Chương 2 thị trường, giá, cách thu tiền, pháp lý, nơi chứa dữ liệu · Bộ chỉ số 2027, AI và lộ trình · Độ tin cậy, số liệu vênh và khoảng trống

## Những điểm chính của ebook

**01. Doanh thu SaaS là một dòng chảy, không phải một con số.** MRR mỗi tháng bằng MRR đầu kỳ cộng doanh thu từ khách hàng mới và mở rộng, trừ phần giảm gói và rời bỏ. *Hành động:* thay báo cáo "doanh thu tháng" bằng bảng dòng chảy MRR (MRR bridge) có đủ năm thành phần.

**02. Ở Việt Nam, tiền thu trước không phải doanh thu.** Khách hàng thường trả trước cả năm[1][2]; phần chưa cung cấp dịch vụ phải ghi vào tài khoản 3387 "Doanh thu chưa thực hiện"[3]. *Hành động:* tính MRR theo kỳ dịch vụ, đối chiếu hằng tháng giữa tiền thu, doanh thu chưa thực hiện và doanh thu đã ghi nhận.

**03. Giữ chân quan trọng hơn bán mới, nhất là với hợp đồng giá trị nhỏ.** NRR giảm khi giá trị hợp đồng giảm: 106% ở nhóm trên 250.000 USD nhưng 98% ở nhóm dưới 12.000 USD[4]. *Hành động:* đo GRR và NRR theo phân khúc giá trị hợp đồng, không chỉ một con số chung.

**04. Hoàn vốn chi phí có khách hàng đang dài hơn.** Trung vị năm 2025 là 16 tháng, nhóm tốt nhất 6 tháng, nhóm kém nhất 24 tháng[5]. *Hành động:* tính thời gian hoàn vốn trên lợi nhuận gộp, tách theo kênh và theo đối tác.

**05. Dữ liệu sản phẩm là chỉ báo dẫn trước của doanh thu.** Người dùng đạt mốc kích hoạt nên có tỷ lệ giữ chân cao gấp ít nhất hai lần người chưa đạt[6]. *Hành động:* định nghĩa mốc kích hoạt bằng dữ liệu, rồi đưa nó vào cùng bảng với doanh thu và rời bỏ.

## Chương 1. Doanh nghiệp SaaS tạo ra doanh thu và lợi nhuận từ đâu?

Doanh nghiệp SaaS không bán một lần rồi thôi. Họ bỏ chi phí lớn để có khách hàng, rồi thu lại từng tháng, từng năm trong suốt thời gian khách hàng còn ở lại. Hiểu được nhịp thu hồi này là điều kiện để đọc đúng mọi chỉ số trong ebook.

### 1.1 Mô hình thuê bao khác gì bán phần mềm truyền thống?

Với phần mềm bán bản quyền vĩnh viễn, doanh nghiệp thu một khoản lớn ở thời điểm bán, rồi thu thêm phí bảo trì hằng năm. Với SaaS, khách hàng không sở hữu phần mềm mà trả phí định kỳ để được dùng dịch vụ đặt trên hạ tầng của nhà cung cấp. Hệ quả là doanh thu của một khách hàng được trải ra theo thời gian, và giá trị thực sự của khách hàng chỉ thành hình nếu họ ở lại đủ lâu. Điều này làm thay đổi hoàn toàn cách đo hiệu quả kinh doanh: doanh thu tháng này phụ thuộc nhiều vào quyết định ở lại của khách hàng cũ hơn là vào số hợp đồng ký mới.

Báo cáo kết quả kinh doanh của một doanh nghiệp SaaS có thể đọc theo năm khối chính:

| Khối | Nội dung | Chỉ số đo hiệu quả |
|---|---|---|
| Doanh thu định kỳ | Phí thuê bao theo tháng, năm, theo người dùng hoặc theo mức sử dụng | MRR, ARR (Annual Recurring Revenue, doanh thu định kỳ hằng năm), ARPU (Average Revenue Per User, doanh thu bình quân mỗi khách hàng) |
| Giá vốn dịch vụ | Hạ tầng cloud, phần mềm bên thứ ba, hỗ trợ khách hàng, đội vận hành | COGS (Cost of Goods Sold, giá vốn), biên lợi nhuận gộp |
| Chi phí bán hàng và marketing | Quảng cáo, đội bán hàng, hoa hồng, đối tác | CAC (Customer Acquisition Cost, chi phí có một khách hàng mới), thời gian hoàn vốn CAC |
| Giữ chân và mở rộng | Gia hạn, nâng gói, mua thêm, giảm gói, hủy | Churn (tỷ lệ rời bỏ), GRR, NRR |
| Hiệu quả tổng thể | Nghiên cứu phát triển, quản lý, tỷ lệ tăng trưởng so với lợi nhuận | Doanh thu trên mỗi nhân viên, Rule of 40 (tổng tốc độ tăng trưởng và biên lợi nhuận) |

**Bảng 1.1.** Năm khối chính trong kết quả kinh doanh của doanh nghiệp SaaS và chỉ số đo tương ứng. Nguồn: tổng hợp của tác giả dựa trên khung Umbrex[U].

Khi đặt 35 phân tích vào năm khối này, người làm dữ liệu sẽ thấy rõ mỗi phân tích "kéo" kết quả theo hướng nào. Ví dụ, phân tích giá vốn (PT 01) làm tăng biên lợi nhuận gộp; phân tích chi phí có khách hàng (PT 14) làm giảm thời gian hoàn vốn; phân tích tỷ lệ rời bỏ (PT 23) giữ cho nền doanh thu không bị bào mòn.

### 1.2 Dòng chảy MRR: năm thành phần của doanh thu định kỳ

MRR là doanh thu thuê bao được quy đổi về một tháng. Nếu khách hàng trả 12 triệu đồng cho gói 12 tháng, MRR của khách hàng đó là 1 triệu đồng, dù tiền đã về tài khoản ngay ngày ký. Thay đổi của MRR giữa hai tháng luôn có thể tách thành năm thành phần:

| Thành phần | Ý nghĩa | Chiều tác động |
|---|---|---|
| New MRR | MRR từ khách hàng mới ký trong tháng | Tăng |
| Expansion MRR | MRR tăng thêm từ khách hàng hiện có: nâng gói, thêm người dùng, thêm chi nhánh, mua thêm mô-đun | Tăng |
| Reactivation MRR | MRR từ khách hàng đã rời đi nay quay lại | Tăng |
| Contraction MRR | MRR giảm do khách hàng hiện có hạ gói hoặc bớt người dùng | Giảm |
| Churned MRR | MRR mất đi do khách hàng hủy hoặc không gia hạn | Giảm |

**Bảng 1.2.** Năm thành phần của dòng chảy MRR (MRR bridge). Nguồn: tổng hợp của tác giả.

Bảng dòng chảy MRR là báo cáo nền của mọi doanh nghiệp SaaS. Hai doanh nghiệp cùng tăng MRR 5% có thể ở hai tình trạng rất khác nhau: một bên tăng nhờ khách hàng cũ mở rộng, bên kia phải ký mới thật nhiều để bù cho lượng khách hàng rời đi. Hình 1.1 minh họa cấu trúc này.

> Hai doanh nghiệp cùng tăng MRR 5% có thể ở hai tình trạng rất khác nhau; bảng dòng chảy MRR cho biết tăng trưởng đến từ đâu.

### 1.3 Kinh tế đơn vị: bỏ ra bao nhiêu để có khách hàng, bao lâu thì thu lại?

Kinh tế đơn vị (unit economics) trả lời câu hỏi cốt lõi của mô hình thuê bao: mỗi khách hàng mới có thực sự tạo ra lợi nhuận không. Ba chỉ số đi cùng nhau:

- **CAC.** Tổng chi phí bán hàng và marketing chia cho số khách hàng mới trong kỳ.
- **Thời gian hoàn vốn CAC (CAC payback).** Số tháng để lợi nhuận gộp từ một khách hàng bù đắp được CAC. Công thức đúng dùng lợi nhuận gộp, không dùng doanh thu.
- **CLV (Customer Lifetime Value, giá trị vòng đời khách hàng).** Tổng lợi nhuận gộp kỳ vọng từ một khách hàng trong suốt thời gian họ ở lại.

Khảo sát Benchmarkit và Aleph trên 198 doanh nghiệp SaaS cho thời gian hoàn vốn CAC trung vị năm tài chính 2025 là 16 tháng, nhóm tốt nhất 6 tháng và nhóm kém nhất 24 tháng[5]. Tỷ lệ CLV/CAC trung vị trong cùng nhóm nguồn là 3,3 lần[7]. Các khảo sát khác cho thời gian hoàn vốn dài hơn, khoảng 24 tháng nếu tính đầy đủ chi phí[8]; một số tổng hợp cũng lưu ý báo cáo gốc của KeyBanc không công bố trực tiếp con số này[9]. Hình 1.2 thể hiện khoảng cách giữa các nhóm.

Nhận định của tác giả: với doanh nghiệp SaaS Việt Nam bán cho doanh nghiệp siêu nhỏ, giá mỗi hợp đồng thấp nên CAC phải rất thấp mới hoàn vốn được. Đây là lý do các nhà cung cấp trong nước dựa nhiều vào đại lý, đối tác kế toán và ngân hàng thay vì đội bán hàng trực tiếp.

### 1.4 Ba con đường tăng trưởng

| Mô hình | Cách có khách hàng | Chỉ số then chốt | Ví dụ thường gặp ở Việt Nam |
|---|---|---|---|
| Product-led (PLG, tăng trưởng dẫn dắt bởi sản phẩm) | Người dùng tự đăng ký dùng thử hoặc gói miễn phí, tự nâng cấp | Tỷ lệ kích hoạt, chuyển đổi miễn phí sang trả phí | Đăng ký dùng thử miễn phí trên trang của nhà cung cấp |
| Sales-led (dẫn dắt bởi đội bán hàng) | Đội bán hàng tư vấn, demo, báo giá, ký hợp đồng | Chu kỳ bán hàng, tỷ lệ chuyển đổi cơ hội | Phần mềm quản trị cho doanh nghiệp vừa, có phí triển khai |
| Partner-led (dẫn dắt bởi đối tác) | Đại lý, công ty kế toán dịch vụ, ngân hàng giới thiệu hoặc bán kèm | Tỷ trọng doanh thu qua đối tác, chi phí hoa hồng | Phần mềm kế toán bán qua đối tác dịch vụ kế toán[10]; tích hợp với ngân hàng[11] |

**Bảng 1.3.** Ba mô hình tăng trưởng và chỉ số then chốt. Nguồn: tổng hợp của tác giả.

Trên thực tế, đa số doanh nghiệp SaaS Việt Nam chạy mô hình lai: thu hút bằng bảng giá công khai theo tháng[12], nhưng chốt hợp đồng bằng tư vấn, phí cài đặt và hợp đồng năm[13][1]. Người phân tích cần biết doanh nghiệp mình đang chạy mô hình nào để chọn đúng phễu và đúng chỉ số.

**Hình 1.1. MRR cuối kỳ là kết quả của năm dòng chảy, không chỉ của DOANH số bán mới** (Minh họa cấu trúc, không gắn số). Nguồn: tổng hợp của tác giả.

**Hình 1.2. Thời GIAN hoàn vốn CAC của nhóm kém nhất dài gấp bốn lần nhóm tốt nhất** (Thời gian hoàn vốn CAC, tháng, năm tài chính 2025, 198 doanh nghiệp SaaS). Nguồn: Benchmarkit và Aleph, tổng hợp bởi B2B Centr[5].

> **ĐIỂM CẦN NHỚ**
> Doanh thu SaaS là dòng chảy năm thành phần: mới, mở rộng, quay lại, giảm gói và rời bỏ.
> MRR tính theo kỳ dịch vụ, không theo ngày thu tiền.
> Kinh tế đơn vị được đo bằng CAC, thời gian hoàn vốn trên lợi nhuận gộp và CLV.
> Mô hình tăng trưởng (PLG, sales-led, partner-led) quyết định phễu và chỉ số cần theo dõi.

## Chương 2. Bối cảnh SaaS Việt Nam: thị trường, giá, cách thu tiền và pháp lý

SaaS Việt Nam có hàng trăm nghìn khách hàng nhưng giá mỗi gói chỉ vài triệu đồng mỗi năm, khách hàng trả trước bằng chuyển khoản và mỗi lần thu tiền đều xuất hóa đơn điện tử. Những đặc điểm này quyết định cách dựng dữ liệu cho mọi phân tích.

### 2.1 Thị trường lớn đến đâu?

Chưa có số liệu chính thức về quy mô thị trường SaaS Việt Nam. Ba công ty nghiên cứu đưa ra ước tính khá gần nhau cho năm 2025: MarkNtel Advisors khoảng 214 triệu USD, dự báo đạt 502 triệu USD năm 2032[14]; The Report Cubes 211,56 triệu USD, dự báo 849,32 triệu USD năm 2034[15]; KIRA Research ước tính 240 triệu USD, tăng 18-22% mỗi năm[16]. Các nguồn này lại không thống nhất về cơ cấu: MarkNtel cho rằng doanh nghiệp lớn chiếm hơn 70% thị trường, trong khi The Report Cubes cho rằng doanh nghiệp vừa và nhỏ chiếm khoảng 63-66%[14][15]. Sự khác biệt này là một bài học tốt cho người phân tích: cùng một thị trường, tỷ trọng phân khúc phụ thuộc vào việc đếm theo doanh thu hay theo số khách hàng.

Đáng chú ý, chi tiêu cho hạ tầng cloud (IaaS) tại Việt Nam năm 2025 được Statista ước tính khoảng 417 triệu USD, lớn hơn quy mô SaaS[17], ngược với xu hướng chung của thế giới nơi SaaS là mảng lớn nhất của cloud công cộng.

Bối cảnh vĩ mô cho thấy dư địa tăng trưởng lớn. Năm 2025, kinh tế số chiếm 14,02% GDP, khoảng 72,1 tỷ USD[18]; tổng giá trị hàng hóa giao dịch trên nền tảng số đạt 39 tỷ USD theo báo cáo e-Conomy SEA[19][20]. Chương trình SMEdx hỗ trợ chuyển đổi số cho doanh nghiệp nhỏ và vừa đã có 407.712 doanh nghiệp sử dụng các nền tảng số đến cuối 2024, hơn 43% tổng số doanh nghiệp nhỏ và vừa[21]. Quyết định 1121/QĐ-TTg đặt mục tiêu đến năm 2030 có 70% doanh nghiệp tư nhân sử dụng dịch vụ điện toán đám mây do doanh nghiệp trong nước cung cấp[22][23].

**Hình 2.1. BA ước tính thị trường SaaS việt NAM năm 2025 nằm TRONG khoảng 211-240 triệu USD** (Quy mô thị trường SaaS Việt Nam năm 2025, triệu USD). Nguồn: MarkNtel Advisors[14], The Report Cubes[15], KIRA Research[16]. Ghi chú: ba ước tính dùng phương pháp riêng, không công bố chi tiết.

### 2.2 Ai đang phục vụ thị trường?

Các nhà cung cấp trong nước dẫn đầu ở những phân khúc có nhu cầu bắt buộc hoặc hằng ngày: kế toán, hóa đơn điện tử, bán hàng tại điểm bán (POS) và quản trị công việc.

| Doanh nghiệp | Mảng chính | Số khách hàng công bố |
|---|---|---|
| MISA | Kế toán, hóa đơn điện tử, quản trị doanh nghiệp | Hơn 214.000 doanh nghiệp dùng phần mềm kế toán đến cuối 2024; dự kiến 283.385 cuối 2025[24] |
| KiotViet | Quản lý bán hàng, POS | Hơn 300.000 nhà kinh doanh, hơn 10.000 nhà kinh doanh mới mỗi tháng[25] |
| Sapo | Bán hàng đa kênh, POS | 230.000 nhà bán hàng[25] |
| POS365 | POS | Hơn 300.000 cửa hàng[25] |
| Base.vn | Quản trị công việc, nhân sự, tài chính | Hơn 5.000 doanh nghiệp năm 2021[26]; hơn 9.000 doanh nghiệp vài năm sau[27] |

**Bảng 2.1.** Số khách hàng do các nhà cung cấp SaaS Việt Nam công bố. Nguồn: như trích dẫn. Đây là số liệu doanh nghiệp tự công bố, có thể đếm theo tài khoản đăng ký thay vì khách hàng đang trả phí.

Các nền tảng nước ngoài cũng có mặt đáng kể: đến giữa tháng 5/2025, 153 nhà cung cấp nước ngoài như Google, Meta, Microsoft, TikTok đã đăng ký và nộp khoảng 5.100 tỷ đồng thuế qua cổng thông tin dành riêng[28].

Nhận định của tác giả: với người phân tích, số khách hàng công bố chỉ là điểm xuất phát. Câu hỏi quan trọng hơn là bao nhiêu khách hàng đang trả phí, bao nhiêu thực sự dùng sản phẩm hằng tuần và bao nhiêu sẽ gia hạn. Đó chính là nội dung của các nhóm C và D.

**Hình 2.2. Các nhà CUNG cấp SaaS việt NAM phục vụ hàng trăm nghìn khách hàng** (Số khách hàng hoặc nhà kinh doanh do doanh nghiệp công bố, nghìn). Nguồn: MISA qua Vietnam.vn[24]; KiotViet, Sapo, POS365 qua Alodev[25]; Base.vn qua The Leader[27]. Ghi chú: số do doanh nghiệp tự công bố, thời điểm khác nhau.

### 2.3 Giá thấp, trả trước, chuyển khoản

Giá niêm yết của SaaS cho doanh nghiệp nhỏ tại Việt Nam thường chỉ vài triệu đồng mỗi năm:

| Sản phẩm | Giá niêm yết | Cách thu tiền |
|---|---|---|
| KiotViet bán lẻ | "Từ 8.000đ/ngày"; gói từ 270.000đ/tháng[12] | Trả trước theo năm |
| Sapo Omnichannel | 449.000đ/tháng; phí cài đặt một lần 1-3 triệu đồng[13] | Báo giá theo tháng |
| Base.vn | Từ 59.000đ/tài khoản/tháng[1] | Hợp đồng tối thiểu 12 tháng, thanh toán theo năm[1] |
| MISA AMIS Kế toán (doanh nghiệp) | 4,55 / 5,75 / 6,95 triệu đồng/năm[29] | Theo năm |
| MISA AMIS Kế toán hộ kinh doanh | 2,4 / 3,2 / 3,8 triệu đồng/năm[30] | Theo năm |
| MISA meInvoice | Phí khởi tạo 1 triệu đồng; gói 300 hóa đơn 450.000đ[31] | Gói hóa đơn trả trước, chưa dùng hết được chuyển sang kỳ sau[31] |
| 1Office | Từ 40.000đ/người dùng/tháng[2] | Thanh toán tối thiểu 1 năm[2] |

**Bảng 2.2.** Giá niêm yết của một số SaaS phổ biến tại Việt Nam. Nguồn: trang báo giá của nhà cung cấp và trang so sánh như trích dẫn, giá tham khảo năm 2025-2026.

Nhận định của tác giả: quy đổi theo tỷ giá khoảng 26.000 đồng/USD, gói cao nhất của MISA AMIS Kế toán (6,95 triệu đồng/năm) chỉ khoảng 270 USD, tức thấp hơn khoảng 45 lần ngưỡng 12.000 USD của nhóm hợp đồng nhỏ nhất trong khảo sát SaaS Capital. SaaS cho doanh nghiệp nhỏ ở Việt Nam là thị trường "hợp đồng siêu nhỏ": kinh tế đơn vị chỉ bền vững khi chi phí có khách hàng và chi phí phục vụ đều rất thấp.

**Hình 2.3. Một gói SaaS CHO DOANH nghiệp nhỏ ở việt NAM thường chỉ vài triệu đồng mỗi năm** (Khoảng giá niêm yết theo năm từ gói thấp nhất đến cao nhất, triệu đồng). Nguồn: MISA[29][30], KiotViet[12], GetFly qua Diễn Đàn Số[32]. Ghi chú: giá KiotViet theo năm quy đổi từ 270.000-490.000đ/tháng; GetFly là giá do bên thứ ba tổng hợp.

Về cách thu tiền, chuyển khoản và mã QR chiếm ưu thế. Trong 10 tháng đầu năm 2025, giao dịch VietQR tăng 52% lên 3,6 tỷ giao dịch và tăng 85% về giá trị[33]. Cổng thanh toán như payOS tạo mã VietQR động cho từng hóa đơn và báo kết quả tự động về hệ thống của doanh nghiệp[34]; liên kết ví MoMo cho phép trừ tiền định kỳ nhưng hạn mức mặc định chỉ 250.000đ mỗi ngày cho mỗi đơn vị chấp nhận thanh toán[35]. Nhận định của tác giả: phần lớn doanh nghiệp SaaS Việt Nam thu tiền theo từng kỳ hóa đơn thay vì trừ thẻ tự động, nên tỷ lệ "rời bỏ vì thanh toán thất bại" thường thấp, còn tỷ lệ "không gia hạn" mới là vấn đề chính.

### 2.4 Khung pháp lý người làm dữ liệu SaaS cần biết

**Hình 2.4. Từ 2025 đến 2026, năm văn bản THAY đổi cách SaaS THU thập dữ liệu và xuất hóa đơn** (Mốc có hiệu lực của các văn bản). Nguồn: Thư viện Pháp luật[36], Chính phủ[37], Thị trường Tài chính Tiền tệ[38], Luật 71/2025/QH15[39].

| Văn bản | Điểm chính liên quan đến phân tích | Hiệu lực |
|---|---|---|
| Luật Bảo vệ dữ liệu cá nhân, số 91/2025/QH15 | Áp dụng với mọi tổ chức xử lý dữ liệu cá nhân tại Việt Nam; phạt tới 5% doanh thu năm trước khi chuyển dữ liệu ra nước ngoài trái phép[38] | 1/1/2026 |
| Nghị định 356/2025/NĐ-CP | Hướng dẫn luật, thay thế Nghị định 13/2023; có thời gian chuyển tiếp cho doanh nghiệp nhỏ và khởi nghiệp[40] | 1/1/2026 |
| Luật Dữ liệu, số 60/2024/QH15 | Dữ liệu là tài sản; dữ liệu cốt lõi, dữ liệu quan trọng có quy định riêng khi chuyển, xử lý ra nước ngoài[36] | 1/7/2025 |
| Nghị định 70/2025/NĐ-CP | Sửa Nghị định 123/2020 về hóa đơn điện tử; hộ kinh doanh doanh thu trên 1 tỷ đồng/năm dùng hóa đơn từ máy tính tiền kết nối cơ quan thuế[37] | 1/6/2025 |
| Thông tư 152/2025/TT-BTC | Mẫu sổ kế toán mới cho hộ kinh doanh, tạo nhu cầu mới cho phần mềm kế toán[41] | 2025 |
| Luật Công nghiệp công nghệ số, số 71/2025/QH15 | Sản xuất phần mềm thuộc ngành nghề được ưu đãi đầu tư đặc biệt; ưu đãi thuế cho doanh nghiệp công nghệ số[39][42] | 1/1/2026 |
| Chuẩn mực kế toán (VAS) và lộ trình IFRS | Tiền thu trước ghi vào tài khoản 3387 "Doanh thu chưa thực hiện"; lộ trình áp dụng IFRS bắt buộc chưa có thời điểm chính thức[3] | Đang áp dụng |

**Bảng 2.3.** Các văn bản pháp lý ảnh hưởng trực tiếp đến dữ liệu và chỉ số SaaS. Nguồn: như trích dẫn.

Hai hệ quả thực tế cho người phân tích. Thứ nhất, các luồng dữ liệu gửi hành vi người dùng Việt Nam sang công cụ phân tích, CRM hay kho dữ liệu đặt ở nước ngoài giờ mang rủi ro pháp lý gắn với doanh thu; nên ẩn danh hóa mã người dùng trước khi gửi và lưu hồ sơ đánh giá tác động. Thứ hai, doanh thu theo báo cáo tài chính có thể lệch kỳ nếu doanh nghiệp ghi nhận cả gói nhiều kỳ vào một kỳ. Chính MISA mô tả trong tài liệu hướng dẫn rằng trước phiên bản R41, phí SaaS và phí gia hạn cho nhiều kỳ được hạch toán doanh thu một lần[43]. Vì vậy, luôn đối chiếu ba con số: tiền thu (billings), doanh thu chưa thực hiện (3387) và doanh thu đã ghi nhận (511).

### 2.5 Dữ liệu của doanh nghiệp SaaS nằm ở đâu?

| Nhóm phân tích | Hệ thống phổ biến trên thế giới | Hệ thống thường gặp ở Việt Nam | Bảng, trường dữ liệu chính |
|---|---|---|---|
| A. Tài chính và doanh thu | Stripe Billing, Chargebee, Recurly, Zuora, NetSuite | Phần mềm kế toán (tài khoản 511, 3387, 632), hóa đơn điện tử, cổng thanh toán, sao kê ngân hàng | Thuê bao (ngày bắt đầu, kết thúc, gói, số người dùng), hóa đơn, thanh toán, điều khoản hợp đồng |
| B. Bán hàng và marketing | Salesforce, HubSpot, Google Ads, Meta Ads, GA4 | CRM trong nước, Zalo OA, Zalo Ads, biểu mẫu Facebook, bảng theo dõi của đại lý | Lead, cơ hội (giai đoạn, thời điểm), nguồn, mã đối tác, chi phí bán hàng và marketing theo tháng |
| C. Giữ chân và thành công khách hàng | Gainsight, ChurnZero, Vitally, Zendesk, Intercom | Lịch sử chat Zalo OA, tổng đài, công cụ ticket, nhắc gia hạn trong CRM | Ngày gia hạn, lý do hủy, ticket (phản hồi đầu tiên, giải quyết, mở lại), khảo sát |
| D. Sản phẩm và mức độ sử dụng | Mixpanel, Amplitude, PostHog, GA4, Segment | PostHog tự cài đặt hoặc nhật ký sự kiện nội bộ | Sự kiện (mã người dùng, mã tài khoản, sự kiện, thời điểm, gói), mốc kích hoạt |
| Lớp kho dữ liệu | BigQuery, Snowflake, Databricks | Như bên cạnh, thêm cloud trong nước khi cần lưu dữ liệu tại Việt Nam | Mã tài khoản thống nhất giữa billing, CRM, sản phẩm và hỗ trợ |

**Bảng 2.4.** Hệ thống chứa dữ liệu cho 35 phân tích. Nguồn: tổng hợp của tác giả.

Nhận định của tác giả: dữ liệu hóa đơn điện tử và giao dịch ngân hàng thường sạch hơn dữ liệu CRM, nên dựng MRR từ hóa đơn cộng kỳ dịch vụ, đối chiếu với tài khoản 3387, trên một mã khách hàng thống nhất.

> **ĐIỂM CẦN NHỚ**
> Quy mô thị trường SaaS Việt Nam năm 2025 chỉ có ước tính thứ cấp, khoảng 211-240 triệu USD.
> Giá thấp và trả trước theo năm là đặc điểm định hình mọi chỉ số.
> Luật Bảo vệ dữ liệu cá nhân 2025 đòi hỏi thiết kế lại luồng dữ liệu gửi ra nước ngoài.
> Đối chiếu tiền thu, doanh thu chưa thực hiện và doanh thu ghi nhận hằng tháng.

## Chương 8. Bộ chỉ số SaaS 2027, tác động của AI và lộ trình triển khai

Bộ 35 phân tích là nền móng. Bối cảnh 2026-2027 thêm vào ba yêu cầu mới: chỉ số giữ chân phải được đo theo phân khúc giá trị hợp đồng, sản phẩm AI phải được đo cả doanh thu lẫn chi phí theo mức sử dụng, và luồng dữ liệu khách hàng phải tuân thủ khung pháp lý về dữ liệu cá nhân.

### 8.1 Mười hai chỉ số nên bổ sung cho năm 2027

Bảng 8.1 tổng hợp các chỉ số chưa có hoặc chưa được nhấn mạnh trong khung gốc, nhưng đang được thị trường quan tâm. Nhiều chỉ số đã xuất hiện ở dạng bổ sung trong các phân tích tương ứng.

| Chỉ số | Định nghĩa | Số liệu tham chiếu | Phân tích liên quan |
|---|---|---|---|
| GRR | Doanh thu giữ lại sau giảm gói và rời bỏ / Doanh thu đầu kỳ | Trung vị 91% (SaaS Capital 2025)[4] | 21, 22, 23 |
| NRR theo nhóm ACV | NRR tính riêng cho từng khoảng giá trị hợp đồng | 98% (dưới 12.000 USD) đến 106% (trên 250.000 USD)[4] | 3, 22 |
| CAC ratio | Chi phí bán hàng và marketing / ARR mới | Trung vị 1,30; 1,63 nếu chỉ tính khách hàng mới[5] | 14, 16 |
| Tỷ lệ kích hoạt | Người đạt mốc kích hoạt / Người đăng ký | SaaS: trung bình 36%, trung vị 30%[6] | 18, 30, 31 |
| Rời bỏ bị động | Doanh thu mất do thanh toán thất bại / Doanh thu đầu kỳ | 1,06% trong tổng 3,22% (Recurly)[44] | 23 |
| Biên lợi nhuận gộp của tính năng AI | (Doanh thu từ tính năng AI - Chi phí tính toán) / Doanh thu từ tính năng AI | Nhóm AI tăng nhanh khoảng 25%, nhóm SaaS tốt khoảng 60%[45] | 1, 10 |
| ARR trên mỗi FTE | ARR / Số FTE | 1,13 triệu USD (AI tăng nhanh) và 164.000 USD (SaaS tốt)[45] | 11 |
| Chênh lệch tiền thu và doanh thu ghi nhận | Đối chiếu tài khoản 3387: đầu kỳ + tiền thu - doanh thu = cuối kỳ | Đo nội bộ; chênh lệch phải bằng 0 | 2, 5 |
| Tỷ lệ thu tiền tự động | Kỳ thu tiền qua liên kết ví, ủy quyền trích nợ hoặc webhook đối soát / Tổng kỳ thu | Đo nội bộ; lưu ý hạn mức liên kết ví[35] | 5, 21, 23 |
| Tỷ trọng khách hàng qua đối tác | Khách hàng mới qua đối tác / Tổng khách hàng mới | Chưa có số công bố; đo nội bộ | 14, 19 |
| Tỷ lệ dữ liệu người dùng được ẩn danh trước khi chuyển ra ngoài | Luồng dữ liệu đã ẩn danh / Tổng luồng gửi sang công cụ ở nước ngoài | Đo nội bộ; gắn với Luật Bảo vệ dữ liệu cá nhân 2025[38] | 29, 33 |
| Rule of 40 | Tốc độ tăng doanh thu (%) + Biên lợi nhuận (%) | Chưa có số công bố cho Việt Nam; đo nội bộ | 2, 11 |

**Bảng 8.1.** Bộ chỉ số bổ sung đề xuất cho năm 2027. Nguồn: tổng hợp của tác giả từ các nguồn đã dẫn.

### 8.2 AI đang thay đổi SaaS và cách phân tích SaaS như thế nào?

AI tác động đến doanh nghiệp SaaS theo hai hướng cùng lúc. Về phía khách hàng, nhu cầu tăng nhanh: báo cáo e-Conomy SEA 2025 ghi nhận doanh thu ứng dụng AI tại Việt Nam tăng mạnh trong nửa đầu năm 2025[46]. Về phía nhà cung cấp, mô hình kinh doanh thay đổi: mỗi lượt dùng tính năng AI phát sinh chi phí tính toán, nên biên lợi nhuận gộp của nhóm doanh nghiệp AI tăng trưởng nhanh chỉ khoảng 25%, so với khoảng 60% ở nhóm SaaS tăng trưởng tốt truyền thống; đổi lại, doanh thu trên mỗi nhân viên cao hơn nhiều lần[45]. Hình 8.1 thể hiện sự đánh đổi này.

**Hình 8.1. DOANH nghiệp AI đổi biên lợi nhuận gộp thấp lấy DOANH THU trên mỗi nhân viên CAO** (Biên lợi nhuận gộp (%) và ARR trên mỗi FTE (nghìn USD), hai nhóm doanh nghiệp). Nguồn: Bessemer Venture Partners, The State of AI 2025[45].

Hệ quả cho người phân tích: các chỉ số của nhóm A và D phải được đo ở mức tính năng và mức sử dụng, không chỉ ở mức gói. Giá theo mức sử dụng (số lượt, số tín chỉ AI) làm MRR biến động hơn, nên cần tách phần cam kết cố định và phần phát sinh theo sử dụng khi dự báo.

Với chính đội phân tích dữ liệu, AI tạo giá trị rõ nhất ở năm nhóm việc dưới đây.

| Nhóm việc | AI hỗ trợ gì | Phân tích liên quan | Điều kiện để dùng an toàn |
|---|---|---|---|
| Hỏi đáp chỉ số | Trả lời câu hỏi về MRR, NRR, rời bỏ bằng ngôn ngữ tự nhiên | 2, 22, 23 | Định nghĩa chỉ số thống nhất, một nguồn số liệu chính thức |
| Phân loại phản hồi | Gom chủ đề từ câu trả lời NPS, ticket, lý do hủy | 23, 25, 26, 28 | Ẩn thông tin cá nhân trước khi xử lý |
| Cảnh báo rủi ro rời bỏ | Kết hợp tín hiệu sử dụng, hỗ trợ và gia hạn | 21, 23, 33, 34 | Dữ liệu nối về cùng mã khách hàng; người quyết định cuối cùng là đội CS |
| Dự báo doanh thu | Dự báo theo ba lớp: đang chạy, gia hạn, bán mới | 7, 9 | Giữ lịch sử dự báo để đo độ chính xác |
| Tóm tắt và báo cáo | Viết diễn giải cho dashboard hằng tuần | Mọi nhóm | Số liệu lấy từ hệ thống chuẩn, không để AI tự tính lại |

**Bảng 8.2.** Năm nhóm việc AI hỗ trợ đội phân tích SaaS. Nguồn: nhận định của tác giả.

> AI chỉ trả lời đúng về MRR hay NRR khi cả công ty đã dùng chung một định nghĩa cho hai con số đó.

### 8.3 Lộ trình ba giai đoạn cho đội phân tích SaaS

Nhận định của tác giả: thứ tự triển khai quan trọng hơn tốc độ. Mỗi giai đoạn tạo nền cho giai đoạn sau.

1. **Giai đoạn 1 (tháng 0-3): Chuẩn hóa nền doanh thu.** Bảng thuê bao chuẩn theo kỳ dịch vụ, mã khách hàng thống nhất giữa billing, CRM, hóa đơn điện tử và kế toán, MRR bridge, đối chiếu tài khoản 3387.
2. **Giai đoạn 2 (tháng 3-9): Đo giữ chân và kinh tế đơn vị.** Gia hạn theo đợt hết hạn, GRR và NRR theo nhóm ACV, CAC và thời gian hoàn vốn theo kênh và đối tác.
3. **Giai đoạn 3 (tháng 9-18): Nối dữ liệu sản phẩm, dự báo và AI.** Kế hoạch theo dõi sự kiện, mốc kích hoạt, cảnh báo rủi ro rời bỏ, dự báo ba lớp, hỏi đáp chỉ số bằng AI trên nền dữ liệu chuẩn.

**Hình 8.2. Lộ trình BA GIAI đoạn: chuẩn hóa DOANH THU trước, đo giữ chân SAU, AI đến cuối cùng** (Lộ trình đề xuất, tháng). Nguồn: nhận định của tác giả.

### 8.4 Năm sai lầm thường gặp khi phân tích dữ liệu SaaS

1. **Lấy tiền thu làm MRR.** Với gói trả trước theo năm, MRR sẽ nhảy vọt vào tháng gia hạn rồi tụt xuống, che mất xu hướng thật (PT 02, PT 05).
2. **Đưa khách hàng mới vào mẫu số của tỷ lệ rời bỏ hoặc giữ chân.** Tỷ lệ sẽ bị làm đẹp khi doanh nghiệp tăng trưởng nhanh (PT 23, PT 34).
3. **So NRR với con số trung bình chung.** SaaS hợp đồng nhỏ có NRR thấp hơn tự nhiên; phải so với nhóm ACV tương ứng (PT 22).
4. **Tính thời gian hoàn vốn CAC trên doanh thu.** Phần giá vốn không dùng để hoàn vốn được; phải dùng lợi nhuận gộp (PT 17).
5. **Gửi dữ liệu hành vi người dùng ra nước ngoài nguyên trạng.** Từ 1/1/2026, đây là rủi ro pháp lý gắn với doanh thu[38]; nên ẩn danh hóa và chỉ gửi trường cần thiết (PT 33).

### 8.5 Điều bạn cần tin để đầu tư mạnh vào phân tích dữ liệu SaaS năm 2027

- Doanh nghiệp SMB Việt Nam sẽ tiếp tục chuyển sang phần mềm thuê bao, nhờ chính sách số hóa và các yêu cầu bắt buộc về hóa đơn, sổ sách[37][22].
- Khác biệt cạnh tranh sẽ đến từ giữ chân và chi phí phục vụ, không chỉ từ số khách hàng đăng ký.
- Dữ liệu billing, hóa đơn và sản phẩm có thể được nối về một mã khách hàng trong vòng một năm.
- Đội ngũ dùng chung một định nghĩa cho các chỉ số then chốt trước khi đưa AI vào hỏi đáp.

> **ĐIỂM CẦN NHỚ**
> Bổ sung GRR, NRR theo nhóm ACV, CAC ratio và tỷ lệ kích hoạt vào bộ chỉ số 2027.
> Sản phẩm AI cần đo biên lợi nhuận gộp ở mức tính năng và mức sử dụng.
> Đi theo thứ tự: chuẩn hóa doanh thu, đo giữ chân, rồi mới đến dự báo và AI.

## Độ tin cậy, số liệu vênh và khoảng trống

**Khung tham khảo.** Cấu trúc 35 phân tích dựa trên khung tham khảo của Umbrex[U]. MDA biên soạn lại bằng tiếng Việt, bổ sung phần kiến thức ngành, bảng dữ liệu theo hệ thống nguồn, chỉ số bổ sung và bối cảnh Việt Nam. Mốc tham chiếu của khung gốc được giữ nguyên và ghi nguồn; số liệu khảo sát quốc tế mới và các điều chỉnh cho Việt Nam được ghi rõ nguồn hoặc ghi là nhận định của tác giả.

**Thời điểm dữ liệu.** Số liệu cập nhật đến tháng 12/2026. Giá niêm yết của nhà cung cấp có thể thay đổi; số khách hàng là số do doanh nghiệp tự công bố tại các thời điểm khác nhau.

**Các điểm cần lưu ý khi trích dẫn.**

| Chủ đề | Lưu ý |
|---|---|
| Quy mô thị trường SaaS Việt Nam | Ba ước tính 211-240 triệu USD năm 2025 từ công ty nghiên cứu, không công bố phương pháp chi tiết; có nguồn khác đưa số lớn hơn nhiều do gộp phạm vi rộng, ebook không dùng. |
| Cơ cấu thị trường | MarkNtel (doanh nghiệp lớn trên 70%) và The Report Cubes (doanh nghiệp vừa và nhỏ 63-66%) mâu thuẫn, có thể do khác cách đo. |
| Số khách hàng của nhà cung cấp | Số do doanh nghiệp tự công bố, có thể đếm theo tài khoản đăng ký thay vì khách hàng đang trả phí. Base.vn công bố khác nhau theo thời điểm (hơn 5.000 năm 2021, hơn 9.000 sau đó). |
| NRR | SaaS Capital (trung vị 101%) và ChartMogul (B2B 82%) khác mẫu khảo sát và cách tính. |
| Thời gian hoàn vốn CAC | Benchmarkit và Aleph cho trung vị 16 tháng; một số tổng hợp dẫn KeyBanc khoảng 24 tháng, nhưng có nguồn lưu ý báo cáo gốc không công bố trực tiếp con số này. |
| Tỷ lệ rời bỏ của Recurly | Các tổng hợp không thống nhất kỳ đo của tỷ lệ 3,22%; cần ghi kỳ khi trích. |
| Chuyển đổi dùng thử | Tỷ lệ dùng thử không cần thẻ khác nhau giữa các tổng hợp (khoảng 4-12%). |
| Công thức tỷ lệ giữ chân | Khung gốc chia tổng khách hàng cuối kỳ cho khách hàng đầu kỳ; ebook dùng khách hàng đầu kỳ còn ở lại để không lẫn khách hàng mới. |
| Magic Number | Khung gốc ghi (chênh lệch ARR × 4) / chi phí; vì ARR đã năm hóa, ebook bỏ hệ số 4 và ghi rõ có thể dùng chi phí quý trước. |
| Số liệu chưa có | Chưa có benchmark công khai đáng tin cậy cho Việt Nam về tỷ lệ rời bỏ, NPS, CAC, DAU/MAU, tỷ trọng đối tác, chu kỳ bán hàng, Magic Number, FCR và thời gian tới giá trị. |

**Bảng C.1.** Các điểm cần lưu ý về số liệu và nguồn.
