# Nhóm B. Phát triển sản phẩm

**Câu hỏi cốt lõi:** Sản phẩm xây ra có đúng yêu cầu, đúng giá, đúng chuẩn và đo được thành công không?

Bảy phân tích trong nhóm này đi theo một lần phát triển sản phẩm: kết quả sau ra mắt có như cam kết không, giá có phản ánh giá trị không, thiết kế có bắt đầu từ người dùng không, đặc tả có đủ rõ không, thành công được đo bằng chỉ số nào, và sản phẩm có đáp ứng yêu cầu bền vững, tuân thủ không. Nhóm này là nơi quyết định của khâu khám phá biến thành tiền thật, chi phí thật.

**Trong file này** (đọc riêng một mục: `awk '/^## PT 05\./{f=1;print;next} /^## /{f=0} f' FILE`)

- PT 05. Kết quả phát triển sản phẩm (Product Results Analysis)
- PT 06. Định giá và mô hình doanh thu (Pricing and Revenue Modeling Analysis)
- PT 07. Tư duy thiết kế (Design Thinking Analysis)
- PT 08. Đặc tả sản phẩm (Product Specifications Analysis)
- PT 09. Thước đo thành công (Success Measurements Analysis)
- PT 10. Tính bền vững của sản phẩm (Sustainability Analysis)
- PT 11. Tuân thủ trong phát triển sản phẩm (Compliance Analysis)

## Cây chỉ số nhóm B

```
Lợi nhuận đóng góp (của một lần ra mắt, PT 05)
├─ [ ] Doanh thu tăng thêm
│  ├─ [ ] Người dùng đủ điều kiện
│  ├─ [×] Tỷ lệ sử dụng tính năng (PT 05, 07)
│  └─ [×] Doanh thu mỗi người dùng (PT 06)
└─ [−] Chi phí
   ├─ [ ] Chi phí phát triển (PT 08)
   ├─ [+] Chi phí làm lại (PT 07, 08)
   └─ [+] Chi phí tuân thủ (PT 10, 11)
```

Yếu tố bao quanh, không nằm trong công thức: Thước đo thành công (PT 09); Bền vững (PT 10); Tuân thủ (PT 11).

Gốc của cây là **lợi nhuận đóng góp của một lần ra mắt**, bằng **doanh thu tăng thêm trừ chi phí**. Doanh thu tăng thêm bằng số người dùng đủ điều kiện × tỷ lệ sử dụng tính năng × doanh thu mỗi người dùng; tỷ lệ sử dụng phụ thuộc chất lượng thiết kế (PT 07), còn doanh thu mỗi người dùng phụ thuộc giá (PT 06). Chi phí gồm chi phí phát triển, chi phí làm lại do đặc tả và thiết kế (PT 07, 08) và chi phí tuân thủ (PT 10, 11). Thước đo thành công (PT 09) bao quanh cả cây: nếu chỉ số được chọn sai, mọi nhánh đều được đọc sai.

**Ví dụ truy vết (minh họa).** Đề xuất đầu tư cho tính năng ví trả sau của Minh Họa cam kết doanh thu 7,2 tỷ đồng mỗi năm (400.000 người dùng đủ điều kiện × 30% sử dụng × 60.000 đồng) với chi phí 3,5 tỷ đồng, tức lợi nhuận đóng góp 3,7 tỷ đồng. Sau 180 ngày, kết quả quy năm là âm 0,94 tỷ đồng, thấp hơn cam kết 4,64 tỷ đồng. Đi xuống cây, doanh thu chỉ đạt 3,36 tỷ đồng vì tỷ lệ sử dụng là 14% thay vì 30%, làm hụt 3,84 tỷ đồng. Chi phí tăng từ 3,5 lên 4,3 tỷ đồng, riêng làm lại tăng 0,8 tỷ đồng. Hai phần cộng lại đúng bằng 4,64 tỷ đồng. Kết luận: nguyên nhân chính là giả định về tỷ lệ sử dụng chưa từng được kiểm chứng với người dùng (PT 07), không phải năng lực phát triển.

## PT 05. Kết quả phát triển sản phẩm (Product Results Analysis)

### Mục tiêu phân tích

Đánh giá sản phẩm sau khi ra mắt có đúng yêu cầu ban đầu, đạt chất lượng, được người dùng sử dụng và tạo ra tác động kinh doanh như đã cam kết hay không. Kết quả cho biết chênh lệch nằm ở giả định thị trường, đặc tả, thực thi hay khâu ra mắt.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Đề xuất đầu tư: lợi ích cam kết, chi phí, thời hạn | Theo lần ra mắt | Tài liệu đề xuất, ngân sách |
| Yêu cầu ban đầu và tính năng thực giao | Theo yêu cầu | Quản lý công việc |
| Lỗi: số lượng, mức nghiêm trọng, thời điểm phát hiện | Theo lỗi | Quản lý công việc, giám sát sự cố |
| Mức sử dụng theo tính năng | Theo người dùng, tuần | Phân tích sản phẩm |
| Điểm hài lòng trước và sau ra mắt | Theo phân khúc | Khảo sát |
| Doanh thu, chi phí thực tế | Theo lần ra mắt, tháng | Kế toán, tính cước |

### Cách tính

- `Tỷ lệ hiện thực hóa lợi ích (%) = Lợi ích thực tế / Lợi ích trong đề xuất ban đầu × 100`
- `Tỷ lệ sử dụng tính năng (%) = Số người dùng hoạt động đã dùng tính năng trong kỳ / Số người dùng hoạt động đủ điều kiện trong kỳ × 100`
- `Tỷ lệ hoàn thành yêu cầu (%) = Số yêu cầu đã giao đúng đặc tả / Tổng số yêu cầu cam kết × 100`
- `Tỷ lệ lỗi lọt (%) = Số lỗi phát hiện sau ra mắt / Tổng số lỗi phát hiện trước và sau ra mắt × 100`
- `Điểm sẵn lòng giới thiệu, NPS (Net Promoter Score) = % người ủng hộ (cho 9-10 điểm) − % người phản đối (cho 0-6 điểm)`

Chọn 5 đến 10 lần ra mắt gần nhất đã đủ thời gian đo, gồm cả thành công lẫn thất bại. Với mỗi lần, đối chiếu yêu cầu, chất lượng, mức sử dụng và lợi ích tài chính với đề xuất, rồi gán chênh lệch vào một trong bốn nguyên nhân: giả định thị trường, đặc tả, thực thi, khâu ra mắt.

### Lưu ý khi phân tích

- **Không có đề xuất ban đầu** để đối chiếu tự nó đã là một phát hiện quan trọng.
- **Mẫu số của tỷ lệ sử dụng** phải là người dùng đủ điều kiện, không phải toàn bộ người dùng.
- **Điểm hài lòng trung bình** có thể che một phân khúc đang giảm mạnh; luôn tách theo phân khúc và ghi biên sai số.
- **Mốc đánh giá 30, 90, 180 ngày** là quy ước thực hành, nên chọn theo chu kỳ sử dụng tự nhiên của sản phẩm.

### Định dạng kết quả đầu ra

Biểu đồ quả tạ đặt lợi ích cam kết cạnh lợi ích thực tế của từng lần ra mắt. Kèm ma trận bốn ô "giao đúng yêu cầu × đạt kết quả" và biểu đồ Pareto nguyên nhân chênh lệch.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): năm lần ra mắt cam kết tổng lợi ích 24,1 tỷ đồng mỗi năm, thực tế đạt 15,8 tỷ đồng, tức 66%. Thanh toán một chạm đạt 110% và báo cáo cho chủ shop đạt 96%; ví trả sau đạt 47%, gợi ý mua lại 57% và trợ lý AI 30%.

Ví trả sau giao đúng 92% yêu cầu nhưng chỉ đạt 47% lợi ích: yêu cầu được làm đúng, nhưng là yêu cầu sai. Gốc nằm ở khâu khám phá (nhóm A), không ở đội phát triển. Trợ lý AI có tỷ lệ lỗi lọt 15% và chưa có thước đo chất lượng câu trả lời, nên chưa thể tách kết quả thấp là do nhu cầu yếu hay do chất lượng kém.

### Tham chiếu và bối cảnh Việt Nam

- Theo Pendo, ở sản phẩm trung bình chỉ 6,4% số tính năng tạo ra 80% lượt click.[31] Chỉ số này đếm tính năng, không đếm người dùng, nên không so trực tiếp với tỷ lệ sử dụng tính năng.
- Một mốc công bố tại Việt Nam: tính năng soạn tin bằng giọng nói của Zalo có 14 triệu người dùng thường xuyên hằng tháng trên tổng 82,6 triệu, khoảng 17% (tính toán của tác giả).[17][19]
- Chưa tìm thấy số liệu công khai về tỷ lệ hiện thực hóa lợi ích của các lần ra mắt sản phẩm tại Việt Nam.

### Bổ sung kỹ thuật 2027

Đo thêm ba chiều của mức sử dụng: thời gian từ ra mắt tới lần dùng đầu, tần suất dùng trên mỗi người, và tỷ lệ người đã dùng quay lại dùng ở kỳ sau. Với tính năng AI, bổ sung tỷ lệ tác vụ thành công, tỷ lệ cần người can thiệp và chi phí mỗi tác vụ vào đánh giá sau ra mắt.

### Hành động cải thiện chỉ số

1. Bắt buộc mỗi đề xuất nêu kết quả kỳ vọng, chỉ số đo và thời điểm đo lại.
2. Tổ chức đánh giá sau ra mắt theo mốc cố định và công bố kết quả cho mọi đội.
3. Đưa chất lượng và mức sử dụng vào tiêu chí hoàn thành, không chỉ "đã phát hành".
4. Đặt quy tắc gỡ bỏ hoặc làm lại tính năng có mức sử dụng thấp kéo dài.
5. Chuyển bài học của từng lần ra mắt thành thay đổi cụ thể trong quy trình khám phá và đặc tả.

### Mức trưởng thành

- Mức 1, sơ khai: "Đã phát hành" là kết thúc.
- Mức 4, tối ưu: Đánh giá sau ra mắt theo lịch, tính năng kém được sửa hoặc gỡ.

## PT 06. Định giá và mô hình doanh thu (Pricing and Revenue Modeling Analysis)

### Mục tiêu phân tích

Đánh giá giá bán và mô hình doanh thu có phản ánh đúng giá trị khách hàng nhận được, phù hợp phân khúc và bảo vệ được biên lợi nhuận hay không. Kết quả cho biết giá thực thu so với giá niêm yết và mỗi khách hàng mới mất bao lâu để hoàn vốn.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Giá niêm yết, chiết khấu, giá thực thu | Theo giao dịch, khách hàng | Tính cước, CRM |
| Doanh thu định kỳ theo thành phần | Theo khách hàng, tháng | Tính cước thuê bao |
| Chi phí thu hút khách hàng | Theo kênh, tháng | Kế toán, ngân sách marketing |
| Giá vốn dịch vụ | Theo sản phẩm, tháng | Kế toán |
| Khách hàng hủy, gia hạn, nâng gói | Theo khách hàng, tháng | Tính cước thuê bao |
| Giá và gói của đối thủ, mức sẵn lòng chi trả | Theo phân khúc | Khảo sát, báo cáo ngành |

### Cách tính

- `Tỷ lệ thực thu giá (%) = Giá bán thực tế sau chiết khấu / Giá niêm yết × 100`
- `Giá trị vòng đời khách hàng, LTV (Lifetime Value) = Doanh thu bình quân mỗi khách hàng mỗi tháng × Biên lợi nhuận gộp / Tỷ lệ rời bỏ hằng tháng`
- `Thời gian hoàn vốn chi phí thu hút khách hàng, CAC (Customer Acquisition Cost), tính bằng tháng = CAC / (Doanh thu định kỳ hằng tháng mỗi khách hàng mới × Biên lợi nhuận gộp)`
- `Tỷ lệ giữ chân doanh thu ròng, NRR (Net Revenue Retention), % = (Doanh thu định kỳ đầu kỳ + Mở rộng − Thu hẹp − Mất đi) / Doanh thu định kỳ đầu kỳ × 100`
- `Tỷ lệ giữ chân doanh thu gộp, GRR (Gross Revenue Retention), % = (Doanh thu định kỳ đầu kỳ − Thu hẹp − Mất đi) / Doanh thu định kỳ đầu kỳ × 100`

NRR và GRR được tính trên cùng một tập khách hàng đầu kỳ; GRR không vượt 100%. Dựng thác nước từ giá niêm yết xuống giá thực thu để thấy từng khoản giảm.

### Lưu ý khi phân tích

- **Ngưỡng LTV/CAC lớn hơn 3** của David Skok áp cho công thức LTV chưa nhân biên gộp, với biên gộp từ 80% trở lên;[30] khi đã nhân biên gộp, ngưỡng này khắt khe hơn bản gốc.
- **Tỷ lệ rời bỏ rất thấp** làm LTV phình to; nên giới hạn vòng đời tối đa và ưu tiên tính theo cohort.
- **Ghi rõ rời bỏ tính theo số khách hàng hay theo doanh thu**; hai cách cho hai con số khác nhau.
- **Độ co giãn theo giá** chỉ đúng quanh mức giá hiện tại và khi các yếu tố khác không đổi.

### Định dạng kết quả đầu ra

Biểu đồ thác nước từ giá niêm yết xuống giá thực thu. Kèm bảng kinh tế đơn vị theo phân khúc (LTV, CAC, thời gian hoàn vốn, NRR, GRR) và biểu đồ phân tán chiết khấu theo quy mô khách hàng.

### Cách diễn giải kết quả

**Ví dụ minh họa** (phần mềm bán hàng của Minh Họa, số giả định): giá thực thu bằng 77% giá niêm yết sau chiết khấu đại lý 8 điểm, khuyến mại 6 điểm, giảm giá đàm phán 7 điểm và hoàn tiền 2 điểm. Mỗi khách hàng trả bình quân 200.000 đồng mỗi tháng, biên gộp 75%, tỷ lệ rời bỏ 2,5% mỗi tháng, CAC 2,4 triệu đồng. LTV là 6 triệu đồng, LTV/CAC là 2,5, thời gian hoàn vốn CAC là 16 tháng. NRR đạt 94% và GRR 88%, tính theo năm.

Giảm giá đàm phán gần bằng chiết khấu kênh và không đi theo quy mô khách hàng, nghĩa là mức giảm do kỹ năng mặc cả quyết định chứ không do chính sách. Nếu tính LTV chưa nhân biên gộp như bản gốc của Skok, tỷ lệ là 3,3, vừa qua ngưỡng 3. GRR 88% cao hơn mức suy ra từ tỷ lệ rời bỏ 2,5% mỗi tháng, vì khách rời đi chủ yếu là hộ nhỏ trả ít tiền (PT 23). NRR dưới 100% cho thấy doanh thu từ khách hàng cũ đang co lại, nên tăng trưởng hoàn toàn phụ thuộc vào khách hàng mới có thời gian hoàn vốn 16 tháng.

### Tham chiếu và bối cảnh Việt Nam

- Khảo sát Benchmarkit với doanh nghiệp phần mềm thuê bao tư nhân (dữ liệu năm 2025): trung vị thời gian hoàn vốn CAC là 16 tháng, so với 18 tháng năm 2024 và 14 tháng năm 2023; trung vị NRR 102%, GRR 84%, LTV/CAC 4,1 lần.[40] Đây là khảo sát tự báo cáo, chủ yếu ở Bắc Mỹ.
- Skok viết ngưỡng hoàn vốn dưới 12 tháng từ năm 2011 và chính ông ghi nhận nhiều doanh nghiệp bán cho khách hàng lớn có thể ở mức khoảng 20 tháng.[30]
- Chưa tìm thấy khảo sát công khai tương đương cho doanh nghiệp phần mềm thuê bao tại Việt Nam.

### Bổ sung kỹ thuật 2027

Đo mức sẵn lòng chi trả bằng khảo sát bốn câu hỏi về giá của Van Westendorp hoặc phân tích kết hợp (conjoint) trước mỗi lần đổi gói. Với sản phẩm AI có chi phí biến đổi theo mức dùng, thử các mô hình tính theo người dùng cộng mức dùng, theo tín dụng hoặc theo kết quả, và theo dõi biên gộp theo từng khách hàng.

### Hành động cải thiện chỉ số

1. Chỉ định một người chịu trách nhiệm về giá và lập hội đồng giá gồm sản phẩm, tài chính, bán hàng, marketing.
2. Đặt khung chiết khấu theo quy mô và cam kết của khách hàng, kèm thẩm quyền phê duyệt.
3. Thiết kế lại các gói theo giá trị sử dụng thay vì theo số lượng tính năng.
4. Theo dõi NRR, GRR và thời gian hoàn vốn CAC hằng tháng theo phân khúc và kênh.
5. Rà soát giá theo lịch cố định, tối thiểu mỗi năm một lần.

### Mức trưởng thành

- Mức 1, sơ khai: Giá đặt theo đối thủ hoặc cảm tính, chiết khấu tùy người bán.
- Mức 4, tối ưu: Giá theo giá trị, theo dõi NRR, hoàn vốn CAC theo phân khúc.

## PT 07. Tư duy thiết kế (Design Thinking Analysis)

### Mục tiêu phân tích

Kiểm tra đội có thật sự bắt đầu từ người dùng, định nghĩa đúng vấn đề, xem xét nhiều phương án, kiểm thử sớm và lặp lại dựa trên phản hồi hay không. Kết quả cho thấy kiểm chứng sớm tiết kiệm được bao nhiêu công làm lại.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Phát biểu vấn đề, chân dung người dùng, bản đồ hành trình | Theo dự án | Tài liệu thiết kế |
| Lịch sử prototype và kết quả kiểm thử | Theo vòng, số người tham gia | Thiết kế, nghiên cứu người dùng |
| Phát hiện từ kiểm thử và thay đổi tương ứng | Theo phát hiện | Nghiên cứu người dùng |
| Giờ công làm lại do sai thiết kế | Theo dự án | Quản lý công việc |
| Mức sử dụng tính năng sau ra mắt | Theo tính năng | Phân tích sản phẩm |

### Cách tính

- `Tỷ lệ dự án có prototype được kiểm thử (%) = Số dự án kiểm thử prototype với người dùng thật trước khi phát triển / Tổng số dự án × 100`
- `Tỷ lệ phát hiện được xử lý (%) = Số phát hiện kiểm thử dẫn tới thay đổi thiết kế / Tổng số phát hiện quan trọng × 100`
- `Tỷ lệ làm lại do thiết kế (%) = Giờ công làm lại do sai thiết kế / Tổng giờ công phát triển × 100`

Chọn 3 đến 5 dự án gần đây và truy lại hành trình thiết kế từ vấn đề tới giải pháp: số lần tiếp xúc trực tiếp với người dùng, số phương án được xem xét nghiêm túc, số vòng lặp. So nhóm dự án có kiểm chứng sớm với nhóm không kiểm chứng.

### Lưu ý khi phân tích

- **Phát biểu vấn đề có sẵn tên tính năng** là dấu hiệu nhảy thẳng vào giải pháp.
- **Chân dung người dùng và bản đồ hành trình** không được dẫn chiếu trong quyết định nào thì chỉ có giá trị trang trí.
- **Giờ làm lại** phải được gắn nhãn nguyên nhân ngay khi phát sinh; phân loại hồi cứu thường thiếu chính xác.
- **Hai nhóm dự án khác độ phức tạp** sẽ làm lệch so sánh; so trong cùng loại dự án.

### Định dạng kết quả đầu ra

Hai khung nhỏ đặt cạnh nhau so nhóm có kiểm thử sớm với nhóm không kiểm thử trên tỷ lệ làm lại và mức sử dụng sau ra mắt. Kèm bản đồ quy trình thiết kế của từng dự án và bộ ví dụ "phản hồi nào đã đổi thiết kế nào".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): trong 12 dự án của năm, 5 dự án kiểm thử prototype với người dùng thật trước khi phát triển, tức 42%. Nhóm này có giờ làm lại do thiết kế bằng 8% tổng giờ phát triển và tỷ lệ sử dụng tính năng sau 90 ngày là 34%; nhóm còn lại là 23% và 15%. Ở nhóm kiểm thử sớm, 31 trên 40 phát hiện quan trọng dẫn tới thay đổi thiết kế, tức 78%.

Chênh lệch 15 điểm phần trăm về giờ làm lại là bằng chứng nội bộ mạnh nhất để đầu tư vào kiểm chứng sớm. Số liệu của 12 dự án chưa đủ để khẳng định quan hệ nhân quả, nhưng đủ để biến kiểm thử prototype thành điều kiện bắt buộc với dự án lớn rồi đo lại sau hai quý.

### Tham chiếu và bối cảnh Việt Nam

- Chưa tìm thấy số liệu công khai về tỷ lệ kiểm thử prototype hay tỷ lệ làm lại do thiết kế tại Việt Nam; các tỷ lệ trên là chỉ số nội bộ, không có ngưỡng chuẩn.
- Báo cáo DORA 2025 ghi nhận 90% người trả lời dùng AI trong công việc.[27] Prototype làm bằng AI nhanh hơn nhiều, nhưng vẫn phải được kiểm thử với người dùng thật trước khi được coi là bằng chứng.

### Bổ sung kỹ thuật 2027

Dùng công cụ AI để dựng nhiều phương án prototype trong một buổi, rồi kiểm thử từng phương án với một nhóm nhỏ người dùng mỗi vòng. Lưu mọi phát hiện vào kho nghiên cứu dùng chung, gắn với tính năng và phân khúc, để đội sau tra cứu được.

### Hành động cải thiện chỉ số

1. Thêm cổng kiểm soát: phát biểu vấn đề phải được duyệt trước khi bàn giải pháp.
2. Yêu cầu tối thiểu ba phương án cho mỗi vấn đề lớn.
3. Kiểm thử prototype đơn giản với nhóm nhỏ người dùng, làm nhiều vòng ngắn.
4. Cho kỹ sư và Product Manager trực tiếp quan sát phiên nghiên cứu người dùng.
5. Theo dõi giờ làm lại do thiết kế như một chỉ số chính thức.

### Mức trưởng thành

- Mức 1, sơ khai: Giải pháp có trước, vấn đề viết sau.
- Mức 4, tối ưu: Kiểm thử prototype là điều kiện trước khi phát triển.

## PT 08. Đặc tả sản phẩm (Product Specifications Analysis)

### Mục tiêu phân tích

Đánh giá đặc tả có đủ rõ, đủ chi tiết, khớp mục tiêu kinh doanh và nhu cầu người dùng, và được cập nhật khi có thông tin mới hay không. Kết quả chỉ ra mục nào thiếu đang gây ra câu hỏi làm rõ, lỗi và làm lại.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Đặc tả sản phẩm và lịch sử phiên bản | Theo đặc tả | Tài liệu, wiki |
| Câu hỏi làm rõ sau khi bàn giao | Theo đặc tả, câu hỏi | Quản lý công việc |
| Yêu cầu thêm, sửa, xóa sau khi chốt | Theo yêu cầu, nguyên nhân | Quản lý công việc |
| Lỗi và giờ làm lại theo nguyên nhân | Theo tính năng | Quản lý công việc |
| Người tham gia viết và duyệt | Theo đặc tả | Tài liệu |

### Cách tính

- `Điểm đầy đủ (%) = Số mục đạt / Tổng số mục trong danh mục chuẩn × 100`
- `Tỷ lệ truy vết yêu cầu (%) = Số yêu cầu có liên kết tới mục tiêu / Tổng số yêu cầu × 100`
- `Tỷ lệ biến động yêu cầu (%) = (Yêu cầu thêm + sửa + xóa sau khi chốt) / Tổng số yêu cầu khi chốt × 100`

Chọn 10 đến 20 đặc tả từ nhiều đội và chấm theo danh mục chuẩn: vấn đề và người dùng, mục tiêu đo được, phạm vi và ngoài phạm vi, tiêu chí chấp nhận, trường hợp ngoại lệ, yêu cầu phi chức năng, phụ thuộc. Tách biến động do học được điều mới với biến động do thiếu sót ban đầu, rồi so điểm đầy đủ với giờ làm lại.

### Lưu ý khi phân tích

- **Biến động yêu cầu cao không hẳn xấu**: thay đổi do phản hồi người dùng là bình thường, thay đổi do quên yêu cầu mới là lãng phí.
- **Đặc tả dài** không đồng nghĩa với rõ; đếm câu hỏi làm rõ để đo độ rõ.
- **Cùng một mục thiếu ở nhiều đội** là lỗi của mẫu; thiếu rải rác là lỗi kỹ năng.
- **Không có ngưỡng chung** cho các tỷ lệ này; theo dõi xu hướng trong chính doanh nghiệp.

### Định dạng kết quả đầu ra

Bản đồ nhiệt đặt các đội theo hàng và các mục của danh mục theo cột, tô màu ô chưa đạt. Kèm biểu đồ phân tán điểm đầy đủ so với giờ làm lại và mẫu đặc tả đề xuất.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định, danh mục rút gọn năm mục): điểm đầy đủ bình quân của đội Thanh toán và đội Bán hàng là 72%, đội Mua sắm 56%, đội Tăng trưởng 42%. Ba mục tiêu chí chấp nhận, trường hợp ngoại lệ và yêu cầu phi chức năng dưới 80% ở cả bốn đội. Một đặc tả có 60 yêu cầu khi chốt, sau đó thêm 9, sửa 12, xóa 3, tức biến động 40%; trong 24 thay đổi, 10 đến từ phản hồi người dùng và 14 đến từ thiếu sót.

Ba mục cùng yếu ở mọi đội cho thấy lỗi nằm ở mẫu đặc tả, không ở từng người viết. Đội Tăng trưởng có bình quân 11 câu hỏi làm rõ mỗi đặc tả so với 4 câu ở đội Thanh toán, khớp với điểm đầy đủ thấp nhất. Phần 14 thay đổi do thiếu sót là phần có thể giảm ngay bằng buổi rà soát chung trước khi chốt.

### Tham chiếu và bối cảnh Việt Nam

- Luật Trí tuệ nhân tạo yêu cầu báo cho người dùng biết khi họ tương tác với hệ thống AI và gắn nhãn máy đọc được cho nội dung âm thanh, hình ảnh, video do AI tạo ra.[26] Hai yêu cầu này cần thành mục bắt buộc trong đặc tả của mọi tính năng AI.
- Luật Bảo vệ dữ liệu cá nhân có hiệu lực từ 1/1/2026,[25] nên đặc tả cần nêu dữ liệu cá nhân nào được thu thập và cho mục đích gì.
- Chưa tìm thấy số liệu công khai về chất lượng đặc tả tại Việt Nam.

### Bổ sung kỹ thuật 2027

Đặc tả cho tính năng AI cần thêm bốn mục: mục tiêu chất lượng đầu ra, bộ đánh giá chất lượng (evals, xem PT 31) dùng trước và sau phát hành, giới hạn chi phí mỗi tác vụ, và phương án để người can thiệp khi AI trả lời sai. Dùng AI rà đặc tả theo danh mục chuẩn trước buổi duyệt để phát hiện mục thiếu.

### Hành động cải thiện chỉ số

1. Ban hành một mẫu đặc tả ngắn, dùng chung, có ví dụ mẫu lấy từ chính doanh nghiệp.
2. Áp dụng tiêu chí sẵn sàng: chưa đủ mục bắt buộc thì chưa đưa vào phát triển.
3. Cho kỹ thuật, thiết kế và kiểm thử cùng rà soát trước khi chốt.
4. Viết tiêu chí chấp nhận dưới dạng kiểm chứng được, có tình huống cụ thể.
5. Phân loại nguyên nhân của mỗi thay đổi sau khi chốt và rà soát hằng tháng.

### Mức trưởng thành

- Mức 1, sơ khai: Mỗi người viết đặc tả một kiểu.
- Mức 4, tối ưu: Mẫu chung, tiêu chí sẵn sàng, theo dõi nguyên nhân thay đổi.

## PT 09. Thước đo thành công (Success Measurements Analysis)

### Mục tiêu phân tích

Đánh giá doanh nghiệp có chọn đúng thước đo cho thành công của sản phẩm, đo một cách đáng tin cậy và dùng kết quả để ra quyết định hay không. Phân tích này xem xét việc chọn và dùng thước đo; năng lực dữ liệu nền tảng nằm ở PT 21.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh sách chỉ số đang báo cáo, lý do chọn | Theo chỉ số | Dashboard, tài liệu |
| Định nghĩa, công thức, nguồn, chủ sở hữu | Theo chỉ số | Kho dữ liệu, tài liệu |
| Báo cáo sản phẩm 6-12 tháng | Theo kỳ | Dashboard |
| Mục tiêu kinh doanh và mục tiêu trải nghiệm | Theo năm, quý | Tài liệu kế hoạch |
| Quyết định có dẫn chiếu chỉ số | Theo cuộc họp | Biên bản |
| Dữ liệu gốc để tính lại | Theo sự kiện | Phân tích sản phẩm |

### Cách tính

- `Tỷ lệ chỉ số gắn mục tiêu (%) = Số chỉ số có liên kết rõ với mục tiêu / Tổng số chỉ số đang báo cáo × 100`
- `Sai lệch chỉ số (%) = |Giá trị báo cáo − Giá trị tính lại| / Giá trị tính lại × 100`
- `Tỷ lệ báo cáo dẫn tới hành động (%) = Số kỳ báo cáo có quyết định đi kèm / Tổng số kỳ báo cáo × 100`

Liệt kê toàn bộ chỉ số và chia bốn loại: chỉ số kết quả (doanh thu, giữ chân), chỉ số dẫn dắt (kích hoạt, tần suất dùng), chỉ số bảo vệ (lỗi, khiếu nại) và chỉ số phù phiếm (lượt tải lũy kế, lượt xem). Dựng cây từ mục tiêu kinh doanh xuống chỉ số kim chỉ nam (North Star Metric) rồi xuống chỉ số dẫn dắt mà từng đội tác động được. Tính lại ba đến năm chỉ số quan trọng từ dữ liệu gốc.

### Lưu ý khi phân tích

- **Cùng tên, khác định nghĩa** giữa các phòng ban phải được xử lý trước mọi phân tích khác.
- **Quá nhiều chỉ số** thường tệ hơn quá ít: khi mọi thứ đều quan trọng thì không gì định hướng quyết định.
- **Thiếu chỉ số bảo vệ** khiến đội có thể đạt mục tiêu bằng cách làm hại trải nghiệm.
- **Quy tắc "một chỉ số kim chỉ nam và ba đến năm chỉ số dẫn dắt"** là kinh nghiệm thực hành, không phải chuẩn.

### Định dạng kết quả đầu ra

Thanh xếp chồng so cơ cấu chỉ số hiện tại với bộ chỉ số đề xuất theo bốn loại. Kèm cây chỉ số, từ điển chỉ số và bảng "giữ, bỏ, sửa, thêm".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): Minh Họa đang báo cáo 38 chỉ số, gồm 9 chỉ số kết quả, 6 chỉ số dẫn dắt, 2 chỉ số bảo vệ và 21 chỉ số phù phiếm (55%). Chỉ 17 chỉ số gắn được với một mục tiêu, tức 45%. Số người dùng hoạt động hằng tháng trên báo cáo là 1,05 triệu, tính lại từ dữ liệu gốc được 0,98 triệu, lệch 7,1%. Trong 12 kỳ báo cáo tháng, 3 kỳ có quyết định đi kèm, tức 25%.

Hơn một nửa bộ chỉ số không dẫn tới quyết định nào, và chỉ có hai chỉ số bảo vệ cho cả ba sản phẩm. Sai lệch 7,1% đến từ việc marketing đếm theo thiết bị còn đội sản phẩm đếm theo tài khoản. Bộ đề xuất 14 chỉ số bỏ toàn bộ nhóm phù phiếm và tăng chỉ số bảo vệ từ 2 lên 4.

### Tham chiếu và bối cảnh Việt Nam

- Cùng là "người dùng", các công bố tại Việt Nam dùng định nghĩa khác nhau: Zalo công bố người dùng thường xuyên hằng tháng,[17] còn MoMo công bố số người dùng được phục vụ mà không nêu kỳ hoạt động.[21]
- Chính định nghĩa của nhà cung cấp cũng khác nhau: Amplitude định nghĩa kích hoạt là tỷ lệ người dùng mới quay lại vào một ngày cụ thể sau lần đầu,[32] khác với cách hiểu phổ biến là đạt mốc giá trị đầu tiên.
- Bộ chỉ số chuẩn cũng thay đổi: DORA đã chuyển sang năm chỉ số và từ năm 2025 bỏ bốn mức xếp hạng.[27]

### Bổ sung kỹ thuật 2027

Áp dụng khung HEART (Happiness, Engagement, Adoption, Retention, Task success: hài lòng, gắn bó, chấp nhận, giữ chân, hoàn thành tác vụ) theo trình tự mục tiêu, tín hiệu, chỉ số. Gắn cho mỗi chỉ số mục tiêu ít nhất một chỉ số đối trọng, vì khi một chỉ số trở thành mục tiêu, nó dễ bị tối ưu theo cách làm mất ý nghĩa đo lường.

### Hành động cải thiện chỉ số

1. Chọn một chỉ số kim chỉ nam và một nhóm nhỏ chỉ số dẫn dắt cho mỗi sản phẩm.
2. Ban hành từ điển chỉ số dùng chung, mỗi chỉ số có một chủ sở hữu.
3. Gắn chỉ số bảo vệ vào mọi mục tiêu tăng trưởng.
4. Loại bỏ chỉ số không dẫn tới quyết định nào trong hai quý liên tiếp.
5. Kết thúc mỗi kỳ báo cáo bằng một quyết định, một người chịu trách nhiệm và một thời hạn.

### Mức trưởng thành

- Mức 1, sơ khai: Báo cáo nhiều số, ít quyết định.
- Mức 4, tối ưu: Một cây chỉ số, mỗi chỉ số có chủ sở hữu và chỉ số đối trọng.

## PT 10. Tính bền vững của sản phẩm (Sustainability Analysis)

### Mục tiêu phân tích

Đánh giá mức độ doanh nghiệp đưa yếu tố môi trường và xã hội vào phát triển sản phẩm, đo được tác động và cải thiện theo thời gian. Kết quả chỉ ra giai đoạn nào của vòng đời tạo ra phần lớn tác động và tuyên bố bền vững có bằng chứng hay không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Dữ liệu vòng đời: vật liệu, năng lượng, vận chuyển, sử dụng, thải bỏ | Theo giai đoạn | Tài liệu, báo cáo phát thải |
| Với sản phẩm số: tính toán, lưu trữ, truyền dữ liệu | Theo dịch vụ, tháng | Báo cáo đám mây, năng lượng |
| Hệ số phát thải | Theo loại hoạt động | Nguồn bên ngoài |
| Mục tiêu bền vững và kết quả | Theo năm | Tài liệu kế hoạch |
| Tuyên bố bền vững trong truyền thông | Theo tuyên bố | Tài liệu marketing, pháp chế |

### Cách tính

- `Phát thải (kg CO₂ tương đương) = Lượng hoạt động × Hệ số phát thải`
- `Cường độ phát thải = Tổng phát thải / Số đơn vị sản phẩm hoặc số người dùng hoạt động`
- `Tiến độ mục tiêu (%) = (Giá trị cơ sở − Giá trị hiện tại) / (Giá trị cơ sở − Giá trị mục tiêu) × 100`
- `Tỷ lệ dự án có tiêu chí bền vững (%) = Số dự án có tiêu chí bền vững trong đặc tả / Tổng số dự án × 100`

Liệt kê tác động môi trường và xã hội của sản phẩm, xếp hạng theo mức tác động và mức quan tâm của các bên. Lập đường cơ sở theo từng giai đoạn vòng đời với dữ liệu tốt nhất hiện có, ghi rõ phần ước tính. So các tuyên bố công khai với bằng chứng nội bộ.

### Lưu ý khi phân tích

- **Có mục tiêu nhưng không có đường cơ sở** thì không thể kết luận tiến bộ.
- **Cường độ giảm nhưng tổng phát thải tăng** nghĩa là hiệu quả cải thiện chưa bù được tăng trưởng.
- **Hệ số phát thải** khác nhau theo quốc gia và năm; ghi rõ nguồn và phiên bản.
- **Tuyên bố công khai vượt quá bằng chứng** là rủi ro danh tiếng và pháp lý, cần xử lý ngay.

### Định dạng kết quả đầu ra

Thanh ngang xếp hạng phát thải theo nguồn hoặc giai đoạn vòng đời. Kèm ma trận trọng yếu, bảng mục tiêu, tiến độ và chủ sở hữu.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): ứng dụng của Minh Họa phát thải ước tính 1.000 tấn CO₂ tương đương mỗi năm, gồm 460 tấn từ điện mà thiết bị người dùng tiêu thụ khi dùng ứng dụng, 350 tấn từ hạ tầng đám mây, 110 tấn từ văn phòng và 80 tấn từ đi lại. Với 1 triệu người dùng hoạt động, cường độ là 1 kg mỗi người dùng mỗi năm. Mục tiêu là giảm từ 1.000 xuống 800 tấn; hiện ở mức 950 tấn, tức tiến độ 25%.

Hai nguồn lớn nhất chiếm 81% và đều nằm ngoài văn phòng, nên nỗ lực tiết kiệm điện văn phòng chỉ chạm tới phần nhỏ. Cả hai đều do quyết định sản phẩm chi phối: dung lượng ứng dụng, tần suất đồng bộ, chất lượng hình ảnh mặc định. Chỉ 2 trên 12 dự án có tiêu chí bền vững trong đặc tả, tức 17%.

### Tham chiếu và bối cảnh Việt Nam

- Sau gói Omnibus I của EU, có hiệu lực từ 18/3/2026, chỉ thị CSRD chỉ còn áp dụng với doanh nghiệp có trên 1.000 lao động và trên 450 triệu euro doanh thu thuần.[46] Doanh nghiệp Việt Nam cung cấp sản phẩm cho các tập đoàn thuộc diện này vẫn có thể bị yêu cầu cung cấp dữ liệu.
- Chưa tìm thấy số liệu công khai về phát thải của sản phẩm số tại Việt Nam. Quy định trong nước về kiểm kê khí nhà kính cần được tra tại văn bản gốc.

### Bổ sung kỹ thuật 2027

Với phần mềm, tính cường độ carbon theo đặc tả Software Carbon Intensity của Green Software Foundation:[64] lấy năng lượng tiêu thụ nhân cường độ carbon của lưới điện, cộng phát thải gắn với phần cứng, rồi chia cho một đơn vị chức năng như số người dùng hoặc số giao dịch. Chỉ số này cho phép so sánh giữa các phiên bản của cùng một sản phẩm.

### Hành động cải thiện chỉ số

1. Chọn hai đến ba vấn đề trọng yếu nhất để làm trước thay vì dàn trải.
2. Lập đường cơ sở, công khai phương pháp và phần dữ liệu còn thiếu.
3. Thêm tiêu chí bền vững vào mẫu đặc tả và cổng phê duyệt.
4. Rà soát pháp lý mọi tuyên bố bền vững trước khi công bố.
5. Gắn mục tiêu bền vững với người chịu trách nhiệm và báo cáo cùng chỉ số sản phẩm.

### Mức trưởng thành

- Mức 1, sơ khai: Chưa đo, chỉ có tuyên bố.
- Mức 4, tối ưu: Có đường cơ sở, mục tiêu và tiêu chí trong đặc tả.

## PT 11. Tuân thủ trong phát triển sản phẩm (Compliance Analysis)

### Mục tiêu phân tích

Kiểm tra doanh nghiệp có nhận biết đủ yêu cầu pháp lý và tiêu chuẩn áp dụng cho sản phẩm, có biện pháp kiểm soát đang vận hành và xử lý được rủi ro trước khi ra thị trường hay không. Kết quả là danh sách khoảng trống xếp theo mức rủi ro, nêu rõ khoảng trống nào phải chặn ra mắt.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục luật, quy định, tiêu chuẩn áp dụng | Theo sản phẩm, thị trường | Pháp chế, tuân thủ |
| Biện pháp kiểm soát và chủ sở hữu | Theo nghĩa vụ | Pháp chế, sổ đăng ký rủi ro |
| Phát hiện kiểm toán, sự cố tuân thủ | Theo phát hiện, hạn xử lý | Kiểm toán, tuân thủ |
| Hồ sơ đào tạo | Theo nhân viên | Nhân sự |
| Quy trình phê duyệt pháp lý trước ra mắt | Theo lần ra mắt | Tài liệu, pháp chế |

### Cách tính

- `Độ phủ kiểm soát (%) = Số nghĩa vụ có biện pháp kiểm soát đang vận hành / Tổng số nghĩa vụ áp dụng × 100`
- `Điểm rủi ro = Khả năng xảy ra (1-5) × Mức tác động (1-5)`
- `Tỷ lệ khắc phục đúng hạn (%) = Số phát hiện đóng đúng hạn / Tổng số phát hiện đến hạn × 100`
- `Tỷ lệ hoàn thành đào tạo (%) = Số người hoàn thành / Số người thuộc diện bắt buộc × 100`

Lập danh mục nghĩa vụ theo từng thị trường: dữ liệu cá nhân, AI, thanh toán, quảng cáo, ghi nhãn, khả năng tiếp cận, quy định chuyên ngành, và nhờ pháp chế xác nhận. Đối chiếu từng nghĩa vụ với biện pháp kiểm soát, rồi xác định tuân thủ được xem xét ở giai đoạn nào: khám phá, đặc tả, kiểm thử hay ngay trước ra mắt.

### Lưu ý khi phân tích

- **Điểm trung bình tốt không bù được một lỗ hổng nghiêm trọng**; đọc từng ô, không đọc bình quân.
- **Ma trận 5×5 là công cụ bán định lượng**, dễ xếp hạng sai rủi ro hiếm gặp nhưng tác động rất lớn.
- **Không có sự cố nào được ghi nhận** có thể là tuân thủ tốt, cũng có thể là không giám sát.
- **Phát hiện lặp lại nhiều kỳ** cho thấy doanh nghiệp sửa triệu chứng, chưa sửa nguyên nhân.

### Định dạng kết quả đầu ra

Bản đồ nhiệt rủi ro đặt nghĩa vụ theo hàng và sản phẩm theo cột, ba mức cao, trung bình, thấp. Kèm ma trận nghĩa vụ, biện pháp kiểm soát và chủ sở hữu, cùng danh sách khoảng trống phải xử lý trước lần ra mắt tới.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): Minh Họa có 32 nghĩa vụ áp dụng, 26 nghĩa vụ đã có biện pháp kiểm soát đang vận hành, độ phủ 81%. Trong 14 phát hiện kiểm toán đến hạn, 9 phát hiện đóng đúng hạn, tức 64%. Có 88 trên 120 người thuộc diện bắt buộc hoàn thành đào tạo, tức 73%.

Độ phủ 81% trông ổn, nhưng sáu nghĩa vụ chưa có kiểm soát tập trung ở trợ lý AI: chưa có thông báo cho người dùng rằng họ đang trao đổi với AI, và chưa có hồ sơ đánh giá việc xử lý dữ liệu cá nhân trong các câu hỏi. Hai ô rủi ro cao này phải được xử lý trước mọi cải tiến khác. Tuân thủ hiện chỉ xuất hiện ở bước phê duyệt cuối, khớp với ba lần đổi phạm vi muộn ở PT 04.

### Tham chiếu và bối cảnh Việt Nam

- Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP có hiệu lực từ 1/1/2026, thay thế Nghị định 13/2023/NĐ-CP.[25]
- Luật Trí tuệ nhân tạo số 134/2025/QH15 có hiệu lực từ 1/3/2026; hệ thống AI đã vận hành phải đáp ứng trước 1/3/2027, riêng tài chính, y tế, giáo dục trước 1/9/2027.[26]
- Tại EU, nghĩa vụ minh bạch theo Điều 50 của Đạo luật AI áp dụng từ 2/8/2026; nghĩa vụ với hệ thống rủi ro cao thuộc Phụ lục III lùi tới 2/12/2027.[47]

### Bổ sung kỹ thuật 2027

Đưa kiểm tra tuân thủ vào quy trình phát hành dưới dạng danh mục tự động: tính năng mới thu thập dữ liệu cá nhân hoặc gọi mô hình AI sẽ bị chặn cho tới khi có hồ sơ đánh giá tương ứng. Áp dụng nguyên tắc bảo vệ quyền riêng tư từ khâu thiết kế, tức chỉ thu thập dữ liệu cần cho mục đích đã nêu.

### Hành động cải thiện chỉ số

1. Lập và duy trì danh mục nghĩa vụ theo thị trường, có người theo dõi thay đổi quy định.
2. Đưa rà soát tuân thủ vào khâu khám phá và đặc tả thay vì chỉ ở bước phê duyệt cuối.
3. Áp dụng mẫu đánh giá rủi ro ngắn cho mọi dự án, mẫu đầy đủ cho dự án rủi ro cao.
4. Phân tích nguyên nhân gốc với mọi phát hiện lặp lại.
5. Đào tạo theo vai trò bằng tình huống thật của sản phẩm.

### Mức trưởng thành

- Mức 1, sơ khai: Pháp chế xem ở bước cuối.
- Mức 4, tối ưu: Kiểm tra tuân thủ nằm trong quy trình phát hành.
