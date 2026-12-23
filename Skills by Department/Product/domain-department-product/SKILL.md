---
name: domain-department-product
description: "Domain_Department_Product: kiến thức nghiệp vụ phòng Product (quản trị sản phẩm) cho phân tích dữ liệu, gồm 32 phân tích, 7 cây chỉ số, từ điển 123 công thức, bối cảnh Việt Nam và công cụ tính. Dùng khi người dùng phân tích, thiết kế KPI hay dashboard, tìm nguyên nhân, định nghĩa chỉ số hoặc hỏi về mảng sản phẩm: retention, activation, DAU/MAU, cohort, phễu, churn, NRR, LTV/CAC, định giá, roadmap, RICE, WSJF, backlog, lead time, Agile, A/B test, cỡ mẫu, NPS, SUS, ra mắt tính năng, win/loss, product-market fit, NPV, SLO, đánh giá sản phẩm AI, dữ liệu cá nhân. Dùng cả khi họ chỉ tả triệu chứng, ví dụ người dùng hoạt động giảm, tính năng mới ít ai dùng, đội giao trễ, app bị bỏ giữa chừng, và khi dữ liệu có event log, user_id, subscription, backlog. Also use for product analytics and product management metrics requests in English. Không dùng cho danh mục hàng hóa bán lẻ, SKU, tồn kho, doanh số thuần của phòng Sales, hay thiết kế giao diện."
---

# Domain_Department_Product

Skill này cung cấp **kiến thức nghiệp vụ** của phòng Product: câu hỏi nào đáng hỏi, chỉ số nào trả lời, lấy dữ liệu ở đâu, bẫy nào làm số sai và đọc xong thì làm gì. Phần kỹ thuật (mô hình dữ liệu, DAX, SQL, vẽ biểu đồ, dựng dashboard) do skill khác hoặc năng lực sẵn có của Claude đảm nhận. Nếu trong phiên có skill về cây chỉ số, dashboard hay storytelling, dùng skill này để chốt nội dung trước rồi chuyển kết quả sang.

Trả lời bằng ngôn ngữ của người dùng. Người đọc thường là Data Analyst hoặc Business User, nên giải thích ngắn thuật ngữ ở lần đầu xuất hiện.

## Quy trình

1. **Viết lại thành một câu hỏi kinh doanh có quyết định đi kèm.** "Làm báo cáo retention" chưa đủ; "có nên tăng ngân sách quảng cáo khi cohort mới giữ chân kém?" mới đủ. Nếu người dùng không nêu, tự suy ra câu hỏi hợp lý nhất, nói rõ rồi làm tiếp.
2. **Chọn một phân tích chính và tối đa hai phân tích phụ** theo bảng định tuyến. Liệt kê cả 32 phân tích làm người đọc không biết bắt đầu từ đâu.
3. **Đọc đúng mục trong file nhóm**, không nạp cả file (mỗi file 17-43 KB):
   `awk '/^## PT 21\./{f=1;print;next} /^## /{f=0} f' references/group-e-analytics.md`
   Khi cần tìm nguyên nhân, đọc thêm mục cây chỉ số: `awk '/^## Cây/{f=1;print;next} /^## /{f=0} f' FILE`
4. **Chốt định nghĩa trước khi tính.** Người dùng đếm theo tài khoản, thiết bị hay người; "hoạt động" là hành động nào; khung thời gian; mẫu số gồm ai. Phần lớn tranh cãi "số của ai đúng" nằm ở đây. Có dữ liệu thì kiểm tra trùng, thiếu, lệch múi giờ, cohort chưa đủ thời gian quan sát.
5. **Tính bằng công cụ, không nhẩm.** Dùng `scripts/product_metrics.py` cho các phép có sẵn, viết code cho phần còn lại.
6. **Tách nguyên nhân theo cây chỉ số**: phần thay đổi đến từ nhánh nào, bao nhiêu, rồi theo kênh, phân khúc, cohort, phiên bản. Kiểm tra thay đổi cơ cấu (lệnh `mix`) trước khi kết luận sản phẩm tốt lên hay xấu đi, vì tỷ lệ chung có thể giảm dù từng nhóm không đổi.
7. **Kết luận bằng quyết định**: con số chính, nguyên nhân, mức chắc chắn, hành động, người phụ trách, chỉ số theo dõi và thời hạn xem lại.

## Bảng định tuyến theo triệu chứng

| Người dùng nói hoặc cần | Chính | Phụ |
|---|---|---|
| Người dùng hoạt động giảm, retention, cohort, DAU/MAU | 21 | 20, 26 |
| Cài nhiều nhưng ít dùng, bỏ giữa chừng, bỏ giỏ, onboarding | 26 | 19, 22 |
| Tính năng mới ra ít ai dùng, ra mắt có hiệu quả không | 05 | 25, 07 |
| Giá, chiết khấu, gói, LTV/CAC, NRR | 06 | 23, 27 |
| Tăng trưởng có bền không, product-market fit, quick ratio | 27 | 06, 23 |
| Khách nào đáng phục vụ, phân khúc, RFM | 23 | 06, 20 |
| Thua đối thủ, win/loss | 24 | 02, 13 |
| Nên làm gì trước, backlog quá dài, RICE, WSJF | 13 | 12, 03 |
| Roadmap không khớp mục tiêu, không ai hiểu roadmap | 12 | 14, 01 |
| Dự án trễ, lead time dài, tắc ở đâu | 15 | 17, 18 |
| Đội Agile mà vẫn chậm | 17 | 15, 30 |
| Đặc tả thiếu, làm lại nhiều | 08 | 07, 15 |
| A/B test, cỡ mẫu, kết quả có ý nghĩa không | 22 | 09, 26 |
| Khách phàn nàn gì, NPS, chủ đề phản hồi | 20 | 19, 05 |
| Khó dùng, SUS, tỷ lệ hoàn thành tác vụ | 19 | 07, 26 |
| Quá nhiều chỉ số, chọn North Star, thiết kế KPI | 09 | 12, 21 |
| Có nên đầu tư, NPV, business case | 28 | 05, 02 |
| Quy mô thị trường, TAM SAM SOM | 02 | 23, 24 |
| Nên ngừng sản phẩm nào, danh mục | 16 | 28, 01 |
| App lỗi, sự cố, SLO, crash rate | 29 | 18, 26 |
| Chatbot, trợ lý AI, evals, chi phí AI | 31 | 11, 28 |
| Thu thập dữ liệu người dùng, luật dữ liệu cá nhân | 32 | 11, 21 |
| Cấu trúc đội, năng lực Product Manager | 30 | 01, 17 |

Chưa thấy triệu chứng phù hợp thì xem `references/index.md`: đủ 32 phân tích gồm cả ý tưởng (03), bên liên quan (04), bền vững (10), tuân thủ (11).

## Bảy nhóm và file tham chiếu

| Nhóm | Phân tích | File |
|---|---|---|
| A. Khám phá | 01-04 | `references/group-a-discovery.md` |
| B. Phát triển | 05-11 | `references/group-b-development.md` |
| C. Roadmap | 12-14 | `references/group-c-roadmap.md` |
| D. Chuyển giao | 15-19 | `references/group-d-delivery.md` |
| E. Phân tích sản phẩm | 20-22 | `references/group-e-analytics.md` |
| F. Khách hàng, tăng trưởng | 23-27 | `references/group-f-growth.md` |
| G. Tài chính, vận hành, AI | 28-32 | `references/group-g-finance-ops-ai.md` |

Mỗi phân tích có cùng chín mục (mục tiêu, dữ liệu, cách tính, lưu ý, định dạng đầu ra, diễn giải, tham chiếu, kỹ thuật bổ sung, hành động) cộng mức trưởng thành.

| Khi cần | Đọc |
|---|---|
| Dữ liệu nằm ở hệ thống nào, chọn biểu đồ, cách so sánh, kế hoạch 90 ngày, độ tin cậy của số liệu | `references/method-and-data.md` |
| Thị trường, chỉ số doanh nghiệp công bố, luật dữ liệu cá nhân và AI tại Việt Nam | `references/vietnam-context.md` |
| Chấm mức trưởng thành, câu hỏi phỏng vấn theo 12 vai trò | `references/maturity-interview.md` |
| Thuật ngữ | `references/glossary.md` |
| Tra nguồn của số `[n]` | `references/sources.md` |
| Danh mục 123 công thức, làm từ điển chỉ số hoặc lớp ngữ nghĩa | `assets/metric-dictionary.csv` |
| Khung báo cáo kết quả phân tích | `assets/analysis-brief-template.md` |

## Công cụ tính

`python3 scripts/product_metrics.py LỆNH khóa=giá_trị ...`, chạy `--help` để xem đủ tham số.

| Lệnh | Dùng cho |
|---|---|
| `retention` | Giữ chân theo cohort tháng từ file sự kiện CSV, tách được theo một cột (`group=kenh`); tự loại người chưa đủ ngày quan sát |
| `users`, `decompose` | Tách thay đổi của tổng ba dòng người dùng, hoặc của một tích số |
| `mix` | Tỷ lệ chung đổi do cơ cấu nhóm hay do từng nhóm thật sự đổi |
| `funnel` | Tỷ lệ chuyển bước, bước mất nhiều người nhất |
| `sample`, `abtest` | Cỡ mẫu; khoảng tin cậy, p-value và kiểm tra tỷ lệ chia nhóm |
| `unit`, `revenue` | LTV, hoàn vốn CAC; NRR, GRR, quick ratio |
| `rice`, `wsjf`, `npv` | Ưu tiên; NPV, ROI, hòa vốn và độ nhạy |
| `slo`, `aicost`, `sus` | Ngân sách lỗi; chi phí mỗi tác vụ AI thành công; điểm SUS |

## Trả gì theo loại yêu cầu

- **Phân tích dữ liệu có sẵn**: theo `assets/analysis-brief-template.md`. Kết luận lên đầu, mỗi kết luận kèm một con số.
- **Tìm nguyên nhân nhưng chưa có dữ liệu**: cây chỉ số, 3-5 giả thuyết xếp theo khả năng, mỗi giả thuyết ghi dữ liệu cần lấy và dấu hiệu để xác nhận hoặc loại bỏ. Không khẳng định nguyên nhân khi chưa có số.
- **Thiết kế KPI hoặc dashboard**: 5-8 chỉ số, mỗi chỉ số có định nghĩa, công thức, mức chi tiết, hệ thống nguồn, chủ sở hữu, nhịp cập nhật, chỉ số đối trọng (chỉ số giữ cho việc tối ưu không gây hại chỗ khác) và quyết định mà nó phục vụ.
- **Định nghĩa một chỉ số**: công thức, tử số, mẫu số, bẫy, ví dụ bằng số, chỉ số dễ nhầm.
- **Đánh giá trưởng thành**: chấm 1-4 từ bằng chứng, chọn 3-5 khoảng cách lớn nhất; không cố đưa mọi mục lên mức 4.

Câu hỏi ngắn thì trả lời ngắn; không ép mọi câu trả lời vào khung báo cáo.

## Giữ cho con số đáng tin

- **Số "Minh Họa" là giả định.** Các ví dụ của Công ty Sản phẩm số Minh Họa chỉ để hiểu cách đọc. Không dùng làm chuẩn so sánh hay dẫn như số thật.
- **Chuẩn tham chiếu phần lớn không phải của Việt Nam** và nhiều nguồn là nhà cung cấp công cụ. Khi dẫn, ghi nguồn, năm, mẫu và khác biệt định nghĩa. Mục nào ghi "chưa tìm thấy số liệu công khai" thì nói đúng như vậy và so với dữ liệu quá khứ của chính doanh nghiệp, không tự đưa ra một ngưỡng.
- **Số thị trường và quy định cập nhật tới tháng 12/2026.** Nếu có công cụ tìm kiếm và câu trả lời phụ thuộc vào chúng, kiểm tra bản mới nhất. Phần pháp lý là tóm tắt từ nguồn thứ cấp: nhắc người dùng đối chiếu văn bản gốc hoặc hỏi pháp chế.
- **Ngưỡng nổi tiếng có điều kiện áp dụng**: LTV/CAC trên 3 áp cho LTV chưa nhân biên gộp; 40% "rất thất vọng" chưa được nghiên cứu bình duyệt kiểm chứng; quick ratio 4 là mốc của một nhà đầu tư; DORA đã bỏ bốn mức xếp hạng từ năm 2025. Nêu điều kiện khi dùng.
- **Tương quan không phải nhân quả**, nhất là với "hành động kích hoạt" và người dùng tính năng ở lại lâu hơn. Đề xuất thử nghiệm trước khi khuyên đầu tư lớn.
- **Dữ liệu người dùng là dữ liệu cá nhân.** Ưu tiên số tổng hợp, không đưa tên, email, số điện thoại vào báo cáo, và hỏi mục đích sử dụng khi được yêu cầu soi từng cá nhân.

Khung nhóm A đến E dựa trên Umbrex, nhóm F và G do MDA bổ sung sau khi đối chiếu với ISPMA và Pragmatic Institute. Khi cần ghi nguồn khung, ghi đúng như vậy.
