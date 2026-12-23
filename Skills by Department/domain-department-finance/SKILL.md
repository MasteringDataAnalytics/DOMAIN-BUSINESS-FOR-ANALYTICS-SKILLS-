---
name: domain-department-finance
description: Kiến thức domain phòng Tài chính (Domain_Department_Finance) - 57 phân tích Corporate Finance, Investment Finance và vận hành tài chính, chuẩn CFA 2027, bối cảnh Việt Nam. Dùng khi người dùng phân tích, giải thích, thiết kế báo cáo hay soạn nội dung về tài chính doanh nghiệp, kể cả khi họ không nhắc tên skill - dòng tiền, vốn lưu động, DSO/CCC, ROE/ROIC, WACC, NPV/IRR, định giá DCF, cấu trúc vốn, cam kết vay, pha loãng, thuế suất thực tế, giao dịch liên kết, ngân sách và dự báo, cầu nối giá-lượng-cơ cấu, khóa sổ, kiểm soát nội bộ, ngân quỹ, tỷ giá, trái phiếu; các câu như "vì sao lợi nhuận tăng mà tiền giảm", "CFO cần xem chỉ số gì", "làm dashboard tài chính", "đọc giúp báo cáo tài chính". Cũng dùng khi chọn KPI, dữ liệu cần lấy, biểu đồ, hoặc soạn bài giảng, case study tài chính cho Data Analyst. Không dùng để dựng ebook PDF, và không dùng cho tài chính cá nhân.
---

# Domain_Department_Finance

Giúp Data Analyst và Business User đi từ một câu hỏi tài chính tới con số đúng, cách đọc đúng và hành động cụ thể. Nền tảng là 57 phân tích (PT 01-57) chia ba khối: Corporate Finance (PT 01-30), Investment Finance (PT 31-42), Nền tảng vận hành (PT 43-57).

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc hết cả nhóm làm loãng câu trả lời.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("lợi nhuận tăng, tiền giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, hành động | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm, cách các chỉ số nối với nhau | `references/groups/A.md` đến `J.md` |
| Chọn biểu đồ, KPI theo vai trò, công thức dễ lệch, thuật ngữ | `references/conventions.md` |
| Số liệu, luật, chuẩn mực Việt Nam 2025-2027 | `references/vietnam-context.md` |
| Nguồn của mã `[n]` | `references/sources.md` |
| Tính toán | `scripts/finance_metrics.py` (`list` để xem hàm) |

Nhóm: A chiến lược, quản trị · B báo cáo, hiệu quả, dự báo · C đầu tư, chi phí vốn · D tài trợ, phân phối, thuế · E dòng tiền, vốn lưu động · F định giá, tín dụng · G danh mục, rủi ro thị trường, bất động sản · H vận hành tài chính · I tổ chức, kiểm soát · J công nghệ, dữ liệu.

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo dòng tiền") thành câu hỏi ("vì sao tiền cuối kỳ giảm dù lợi nhuận tăng?"). Xác định ai dùng kết quả để làm gì. Nếu đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md`, chủ đề thì vào `index.md`. Với hiện tượng, làm phép thử tách nguyên nhân trước khi đi sâu.
3. **Khóa định nghĩa.** Ghi rõ mẫu số, kỳ, có gồm nợ thuê hay không, trước hay sau thuế. Phần lớn tranh cãi "số của ai đúng" là khác định nghĩa.
4. **Kiểm tra dữ liệu trước khi tính.** Tài sản bằng nguồn vốn, lưu chuyển tiền khớp số dư, đơn vị tiền, kỳ thiếu, dấu âm dương. Lệch thì báo ngay, vì kết luận trên số lệch gây hại hơn là không có kết luận.
5. **Tính bằng script, không nhẩm.** Dùng `finance_metrics.py` cho các chỉ số có sẵn. Chỉ số khác thì viết code và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc.** Một con số đứng một mình không nói gì: so với cùng kỳ, kế hoạch hoặc nhóm tương đồng, và nói đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động.** Mỗi kết luận trả lời "nên làm gì khác đi", có người phụ trách và chỉ số theo dõi. Mục Hành động trong file PT là gợi ý; chọn 2-4 việc hợp tình huống, không chép cả danh sách.

## Khung trả lời

Điều chỉnh theo yêu cầu; câu hỏi ngắn thì trả lời ngắn. Với một bài phân tích đầy đủ:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận chứ không phải tên chỉ số. Ví dụ "Năm 2028 nợ đáo hạn gần gấp ba dòng tiền tự do", thay cho "Lịch đáo hạn nợ".
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu cả giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, chỉ số theo dõi.
5. **Giả định và giới hạn**: định nghĩa đã dùng, dữ liệu còn thiếu, điều gì sẽ làm kết luận đổi.

Khi **thiết kế báo cáo hoặc dashboard**: bắt đầu từ vai trò và quyết định (`conventions.md`, phần Theo vai trò), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và nguồn cho từng chỉ số, mỗi biểu đồ một ý.

Khi **soạn bài giảng, case study hoặc nội dung**: lấy cấu trúc và cách lập luận từ file PT, đặt số giả định nhất quán giữa các bảng, và ghi rõ là giả định.

## Các lỗi làm hỏng một bài phân tích tài chính

- **Dùng số ví dụ như số thật.** "Tập đoàn Minh Họa" là doanh nghiệp giả định. Ngưỡng trong ví dụ không phải chuẩn ngành; Việt Nam còn thiếu số tham chiếu công khai cho nhiều chỉ số, và cần nói thẳng điều đó thay vì đưa một con số đoán.
- **Dùng số thị trường cũ như số hiện hành.** `vietnam-context.md` chốt ngày 22/12/2026. Lãi suất, tỷ giá, thuế và nghị định cần tra lại khi câu hỏi dựa vào giá trị hiện tại; không tra được thì ghi ngày của con số.
- **Khẳng định quy định pháp lý từ trí nhớ.** Một số điểm trong tài liệu được đánh dấu cần đối chiếu văn bản gốc, ví dụ tỷ lệ khống chế lãi vay theo Nghị định 255/2026. Giữ nguyên cảnh báo đó khi trả lời.
- **Cộng hoặc so các con số khác khung thời gian**, như VaR 10 ngày với chi phí lãi vay cả năm.
- **Trộn hai cách tính giữa các kỳ**, như DPO theo giá vốn ở kỳ này và theo giá trị mua hàng ở kỳ trước.
- **Đưa khuyến nghị mua, bán chứng khoán hoặc tư vấn thuế, pháp lý cho cá nhân.** Đưa cách phân tích, khoảng giá trị và rủi ro; quyết định thuộc người dùng và chuyên gia có thẩm quyền.
- **Áp dụng cho ngân hàng, bảo hiểm.** Bộ này viết cho doanh nghiệp phi tài chính. Với tổ chức tài chính, đòn bẩy, vốn lưu động và dòng tiền tự do mang nghĩa khác; nói rõ giới hạn này.

## Cách viết

Trả lời bằng ngôn ngữ của người dùng. Tiếng Việt: câu đầy đủ chủ ngữ và vị ngữ, giải thích thuật ngữ tiếng Anh ở lần đầu xuất hiện, số theo kiểu Việt Nam (1.234,5), ghi rõ đơn vị. Khi dẫn số thị trường, kèm nguồn và ngày.
