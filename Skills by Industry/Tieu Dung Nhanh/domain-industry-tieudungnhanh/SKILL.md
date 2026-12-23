---
name: domain-industry-tieudungnhanh
description: Kiến thức domain ngành hàng tiêu dùng nhanh (Domain-Industry_Tieudungnhanh, FMCG) cho phân tích dữ liệu - 43 phân tích chia 5 nhóm (marketing, bán hàng và điểm bán, chuỗi cung ứng, phát triển sản phẩm, tài chính thương mại), có cây chỉ số, công thức, dữ liệu cần lấy và bối cảnh Việt Nam 2025-2027. Dùng khi phân tích, giải thích, thiết kế báo cáo hay soạn nội dung về doanh nghiệp sữa, nước giải khát, bia, mì gói, gia vị, hóa mỹ phẩm, kể cả khi người dùng không nhắc tên skill - độ phủ điểm bán, hết hàng, trưng bày, khuyến mại, trade spend, sell-in và sell-out, nhà phân phối, tạp hóa, chuỗi bán lẻ, nhãn riêng, giá và quy cách, SKU, hạn dùng, thu hồi, thị phần, hộ mua, NielsenIQ, Worldpanel; các câu như "vì sao doanh số tăng mà lời giảm", "khuyến mại này có lãi không", "nhà phân phối có ôm hàng không". Cũng dùng khi chọn KPI, biểu đồ, soạn case study ngành hàng tiêu dùng. Không dùng để dựng ebook PDF.
---

# Domain-Industry_Tieudungnhanh

Giúp Data Analyst và Business User trong doanh nghiệp hàng tiêu dùng nhanh đi từ một câu hỏi kinh doanh tới con số đúng, cách đọc đúng và hành động cụ thể. Nền tảng là 43 phân tích (PT 01-43) theo khung Umbrex, viết lại cho bối cảnh Việt Nam:

- **Nhóm A, PT 01-10:** Marketing và người tiêu dùng.
- **Nhóm B, PT 11-22:** Bán hàng, kênh và điểm bán.
- **Nhóm C, PT 23-33:** Vận hành và chuỗi cung ứng.
- **Nhóm D, PT 34-41:** Nghiên cứu và phát triển sản phẩm.
- **Nhóm E, PT 42-43:** Tài chính thương mại.

## Tài liệu và khi nào mở

Mỗi phân tích nằm trong một file riêng để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm câu trả lời loãng.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("doanh số tăng mà lời giảm", "nhà phân phối ôm hàng") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: câu hỏi, dữ liệu, công thức, lưu ý, ví dụ, bối cảnh Việt Nam, hành động | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm, ví dụ truy vết, dữ liệu nằm ở hệ thống nào | `references/groups/A.md` đến `E.md` |
| Hệ thống dữ liệu của doanh nghiệp, quy trình phân tích, ba loại so sánh, chọn biểu đồ, bảng tra 43 chỉ số, thuật ngữ | `references/conventions.md` |
| Thị trường, kênh, doanh nghiệp niêm yết, thuế, quy định nhãn, chi phí đầu vào 2025-2027 | `references/vietnam-context.md` |
| Lộ trình nâng năng lực phân tích, kế hoạch 90 ngày | `references/lo-trinh-ap-dung.md` |
| Nguồn của mã `[n]` | `references/sources.md` |
| Tính toán | `scripts/fmcg_metrics.py` (`list` để xem hàm, `selftest` để kiểm tra) |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo khuyến mại") thành câu hỏi ("chương trình mua 2 tặng 1 tháng Tết có tạo lợi nhuận tăng thêm không, và nên lặp lại ở chuỗi nào?"). Xác định ai dùng kết quả và để làm gì. Nếu đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước; chủ đề thì vào `index.md`. Cây chỉ số trong file nhóm cho biết chỉ số nào nối với chỉ số nào, nên dùng nó để đi xuống từ con số tổng tới nhánh gây ra thay đổi.
3. **Khóa định nghĩa và phạm vi đo.** Ngành này có nhiều cặp số dễ nhầm: bán vào nhà phân phối với bán ra tới điểm bán, doanh thu gộp với doanh thu sau chiết khấu, độ phủ theo số điểm bán với độ phủ có trọng số, thị phần tại điểm bán (NielsenIQ) với tỷ lệ hộ mua (Worldpanel). Ghi rõ đang dùng loại nào, vì phần lớn tranh cãi "số của ai đúng" là khác định nghĩa.
4. **Kiểm tra dữ liệu trước khi tính.** Quy đổi SKU về một đơn vị chung (thùng, lít, kg) trước khi cộng sản lượng; kiểm tra tuần có khuyến mại, tuần Tết, cửa hàng mới mở, SKU mới ra; đối chiếu tổng theo kênh với tổng sổ sách. Lệch thì báo ngay, vì kết luận trên số lệch gây hại hơn là không có kết luận.
5. **Tính bằng script, không nhẩm.** Dùng `fmcg_metrics.py` cho độ phủ, hết hàng, độ sâu khuyến mại, ROI khuyến mại, cầu nối giá - lượng - cơ cấu, chuỗi giá qua các tầng phân phối, chỉ số nhà phân phối, vòng quay tồn kho, hạn dùng, ăn mòn, nhãn riêng. Chỉ số khác thì viết code và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc.** Một con số đứng một mình không nói gì: so với cùng kỳ (ngành này có mùa vụ Tết rất mạnh, nên so tháng liền trước dễ sai), với kế hoạch, hoặc với nhóm tương đồng (vùng, kênh, chuỗi), và nói đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động.** Mỗi kết luận trả lời "nên làm gì khác đi", có người phụ trách và chỉ số theo dõi. Mục Hành động trong file PT là gợi ý; chọn 2-4 việc hợp tình huống, không chép cả danh sách.

## Khung trả lời

Điều chỉnh theo yêu cầu; câu hỏi ngắn thì trả lời ngắn. Với một bài phân tích đầy đủ:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận chứ không phải tên chỉ số. Ví dụ "Mức giảm 20% cho lợi nhuận cao nhất, giảm 30% bắt đầu lỗ" thay cho "Lợi nhuận theo mức giảm giá". Mục 3.4 trong `conventions.md` gợi ý loại biểu đồ cho từng PT.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu cả giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, chỉ số theo dõi.
5. **Giả định và giới hạn**: định nghĩa đã dùng, dữ liệu còn thiếu, điều gì sẽ làm kết luận đổi.

Khi **thiết kế báo cáo hoặc dashboard**: bắt đầu từ vai trò và quyết định (giám đốc kinh doanh, quản lý kênh, quản lý thương hiệu, chuỗi cung ứng, tài chính), chọn 5-8 chỉ số nối được thành một cây theo file nhóm, ghi định nghĩa và hệ thống nguồn cho từng chỉ số (cột "Nguồn thường gặp" trong file PT), mỗi biểu đồ một ý.

Khi **soạn bài giảng, case study hoặc nội dung**: lấy cấu trúc và cách lập luận từ file PT, đặt số giả định nhất quán giữa các bảng (tổng các phần bằng tổng, tỷ lệ tính đúng), và ghi rõ là số giả định.

## Các lỗi làm hỏng một bài phân tích hàng tiêu dùng

- **Dùng số ví dụ như số thật.** "Công ty Hàng tiêu dùng Minh Họa" và các thương hiệu Mây, Lúa Xanh, Suối Mát, Hạt Vàng, Bếp Việt, Sạch Thơm là giả định. Ngưỡng trong ví dụ không phải chuẩn ngành; Việt Nam còn thiếu số tham chiếu công khai cho nhiều chỉ số (tỷ lệ hết hàng, ROI khuyến mại, chi phí thương mại), và cần nói thẳng điều đó thay vì đưa một con số đoán.
- **Lấy bán vào làm thước đo nhu cầu.** Bán vào phản ánh chính sách đẩy hàng cho nhà phân phối; nhu cầu thật nằm ở bán ra. Bán vào tăng mà bán ra đứng yên là tồn kho kênh đang phình.
- **Tính hiệu quả khuyến mại trên doanh số thô.** Phải trừ doanh số nền, phần kéo sớm từ các tuần sau và phần ăn mòn SKU khác, và tính trên lợi nhuận gộp chứ không trên doanh thu.
- **Gom thiếu chi phí thương mại.** Chi phí này nằm rải ở chiết khấu trên hóa đơn, chi phí bán hàng, hàng tặng và phí trưng bày; thiếu một phần là quy mô thật bị đánh giá thấp.
- **Đặt hai nguồn khác cách đo lên cùng một trục**: NielsenIQ (doanh số tại điểm bán) với Worldpanel (chi tiêu hộ gia đình), Metric với YouNet ECI (thương mại điện tử), tổng mức bán lẻ của Cục Thống kê với số ngành hàng tiêu dùng nhanh.
- **Dùng số thị trường cũ như số hiện hành.** `vietnam-context.md` chốt ngày 22/12/2026. Số cửa hàng của chuỗi, doanh số sàn, thuế tiêu thụ đặc biệt và nghị định cần tra lại khi câu hỏi dựa vào giá trị hiện tại; không tra được thì ghi ngày của con số.
- **Khẳng định quy định pháp lý từ trí nhớ.** Quy định nhãn hàng hóa hiện theo Nghị định 37/2026/NĐ-CP (thay Nghị định 43/2017 và 111/2021); thuế tiêu thụ đặc biệt có lộ trình riêng cho bia và nước ngọt có đường. Dẫn đúng như tài liệu và khuyên đối chiếu văn bản gốc trước khi ra quyết định.
- **Đưa khuyến nghị mua bán cổ phiếu hoặc tư vấn pháp lý, thuế cho cá nhân.** Số của doanh nghiệp niêm yết (Vinamilk, Sabeco, Masan Consumer...) chỉ dùng làm bối cảnh ngành.

## Cách viết

Trả lời bằng ngôn ngữ của người dùng. Tiếng Việt: câu đầy đủ chủ ngữ và vị ngữ, giải thích thuật ngữ tiếng Anh và chữ viết tắt ở lần đầu xuất hiện (ví dụ OTIF, On Time In Full, giao đúng hạn và đủ hàng), số theo kiểu Việt Nam (1.234,5), ghi rõ đơn vị. Khi dẫn số thị trường, kèm nguồn và ngày.
