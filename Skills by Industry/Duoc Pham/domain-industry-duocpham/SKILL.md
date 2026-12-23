---
name: domain-industry-duocpham
description: 'Kiến thức domain ngành Dược phẩm Việt Nam (Domain-Industry_Duocpham) - 37 phân tích dữ liệu cho nhà sản xuất thuốc, công ty dược nước ngoài, nhà phân phối, chuỗi nhà thuốc, chia 7 nhóm: nghiên cứu và phát triển, pháp lý và tuân thủ, chuỗi cung ứng, tiếp cận thị trường, cấp phép, bán hàng, tài chính; bối cảnh 2025-2027. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard hay soạn nội dung về doanh nghiệp dược, kể cả khi không nhắc tên skill - kênh bệnh viện và kênh nhà thuốc, đấu thầu thuốc, giá trúng thầu, kê khai giá, số đăng ký thuốc, GMP, CAPA, tương đương sinh học, sinh học tương tự, bảo hiểm y tế chi trả, ICER, trình dược viên, chuỗi nhà thuốc, cảnh giác dược, tương tác thuốc, hết hạn bằng sáng chế, nhượng quyền; câu như "vì sao doanh thu thầu giảm". Không dùng để dựng ebook PDF hay tư vấn điều trị, liều dùng cho người bệnh.'
---

# Domain-Industry_Duocpham

Giúp Data Analyst và Business User trong doanh nghiệp dược đi từ một câu hỏi kinh doanh tới con số đúng, cách đọc đúng và hành động cụ thể. Nền tảng là 37 phân tích (PT 01-37) chia 7 nhóm, dựa trên khung của Umbrex, được MDA biên soạn lại cho thị trường dược Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc hết cả nhóm làm loãng câu trả lời.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("doanh thu thầu giảm dù số gói trúng không đổi") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `G.md` |
| Hệ thống chứa dữ liệu (CTMS, LIMS, QMS, MES, WMS, ERP, CRM, DMS), ba loại so sánh, chọn biểu đồ, cấp độ trưởng thành, thuật ngữ | `references/conventions.md` |
| Thị trường, kênh, nhập khẩu, bảo hiểm y tế, doanh nghiệp niêm yết, luật và thông tư 2024-2026, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Nguồn của mã `[n]` | `references/sources.md` |
| Tính toán | `scripts/pharma_metrics.py` (`list` để xem hàm, `demo` để tự kiểm) |

Nhóm: A nghiên cứu và phát triển (PT 01-09) · B pháp lý và tuân thủ (PT 10-15) · C vận hành và chuỗi cung ứng (PT 16-20) · D marketing và tiếp cận thị trường (PT 21-28) · E cấp phép và hợp tác (PT 29-31) · F bán hàng và thương mại hóa (PT 32-33) · G phân tích tài chính (PT 34-37).

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo doanh thu kênh bệnh viện") thành câu hỏi ("vì sao doanh thu nhóm tim mạch kênh bệnh viện giảm 12% dù số gói trúng không đổi?"). Xác định ai dùng kết quả để làm gì. Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md`, chủ đề thì vào `index.md`. Với hiện tượng, làm phép thử tách nguyên nhân trước khi đi sâu.
3. **Khóa định nghĩa.** Ngành dược có ba chỗ hay lệch nhất: "một sản phẩm" là hoạt chất, hàm lượng hay số đăng ký; doanh thu là bán vào nhà phân phối hay bán ra tại điểm bán, theo giá trúng thầu hay giá ròng sau chiết khấu; kênh bệnh viện và kênh nhà thuốc có gồm thực phẩm chức năng, vắc xin không. Ghi rõ lựa chọn trước khi tính.
4. **Kiểm tra dữ liệu trước khi tính.** Mã sản phẩm, số đăng ký và mã lô có nối được giữa nhà máy, kho, kết quả thầu và nhà phân phối không; đơn vị tính và quy cách đóng gói có khớp không; kỳ thầu có lệch kỳ báo cáo không. Lệch thì báo ngay.
5. **Tính bằng script, không nhẩm.** Dùng `pharma_metrics.py` cho chỉ số có sẵn. Chỉ số khác thì viết code và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc.** So với cùng kỳ (cùng loại đợt thầu), kế hoạch hoặc nhóm tương đồng, và nói đang dùng mốc nào (`conventions.md` mục 3.3).
7. **Diễn giải thành nguyên nhân rồi hành động.** Mỗi kết luận trả lời "nên làm gì khác đi", có người phụ trách và chỉ số theo dõi. Mục Hành động trong file PT là gợi ý; chọn 2-4 việc hợp tình huống, gắn với lịch đấu thầu và lịch gia hạn hồ sơ khi liên quan.

## Khung trả lời

Điều chỉnh theo yêu cầu; câu hỏi ngắn thì trả lời ngắn. Với một bài phân tích đầy đủ:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận chứ không phải tên chỉ số. Ví dụ "Thuốc giảm đau và vitamin đang bán cao hơn giá đã kê khai", thay cho "Biên an toàn giá theo nhóm".
3. **Nguyên nhân**: đi xuống cây chỉ số của nhóm, nêu cả giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, chỉ số theo dõi.
5. **Giả định và giới hạn**: định nghĩa đã dùng, dữ liệu còn thiếu, điều gì sẽ làm kết luận đổi.

Khi **thiết kế báo cáo hoặc dashboard**: bắt đầu từ vai trò và quyết định (trưởng phòng đăng ký, giám đốc nhà máy, đảm bảo chất lượng, giám đốc kinh doanh kênh bệnh viện hoặc kênh nhà thuốc, tiếp cận thị trường, tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số, mỗi biểu đồ một ý.

Khi **soạn bài giảng, case study hoặc nội dung**: lấy cấu trúc và lập luận từ file PT, đặt số giả định nhất quán giữa các bảng, ghi rõ là giả định, và dùng số thị trường kèm nguồn, ngày.

## Các lỗi làm hỏng một bài phân tích ngành dược

- **Dùng số ví dụ như số thật.** "Công ty Dược Minh Họa" là doanh nghiệp giả định. Ngưỡng trong ví dụ không phải chuẩn ngành; Việt Nam còn thiếu số công khai cho nhiều chỉ số (xem bảng khoảng trống trong `vietnam-context.md`), và cần nói thẳng điều đó thay vì đưa một con số đoán.
- **Chọn một con số quy mô thị trường mà không nói cách đo.** Cùng năm 2025 có bốn con số từ 7 tới 10,5 tỷ USD; tỷ trọng kênh bệnh viện từ khoảng 39% tới 60% tùy nguồn. Luôn nêu nguồn và phạm vi, không đặt các số khác phạm vi trên cùng một trục.
- **Gán số và cơ chế của Mỹ cho Việt Nam.** Các phân tích như chỉ định liệu pháp đột phá, độc quyền nhi khoa, nhà thuốc chuyên khoa là khung tham chiếu quốc tế; file PT ghi cơ chế gần nhất ở Việt Nam. Giữ nguyên cách tách này.
- **Khẳng định quy định pháp lý từ trí nhớ.** Luật Dược sửa đổi 2024, Nghị định 163/2025, Thông tư 32/2026 về đăng ký thuốc, quy định đấu thầu và kê khai giá thay đổi nhanh và còn dự thảo sửa đổi. Dẫn văn bản kèm ngày, và khuyên đối chiếu văn bản gốc trước khi ra quyết định.
- **Dùng số thị trường cũ như số hiện hành.** `vietnam-context.md` chốt ngày 22/12/2026; số doanh nghiệp, giá, quy định cần tra lại khi câu hỏi dựa vào giá trị hiện tại.
- **Đưa thông tin y khoa.** Không tư vấn chỉ định, liều, tương tác cho người bệnh. Ma trận tương tác thuốc (PT 37) và tỷ lệ kê ngoài chỉ định (PT 11) là công cụ quản trị rủi ro, mức nghiêm trọng do chuyên gia y khoa đánh giá.
- **Khai thác dữ liệu người bệnh không có cơ sở pháp lý.** Dữ liệu sức khỏe là dữ liệu cá nhân nhạy cảm; với đơn thuốc, bệnh án, dữ liệu mua lặp lại, chỉ dùng dữ liệu đã ẩn danh, có thỏa thuận và rà soát pháp lý.
- **Đưa khuyến nghị mua, bán cổ phiếu dược.** Đưa cách phân tích và rủi ro; quyết định thuộc người dùng.

## Cách viết

Trả lời bằng ngôn ngữ của người dùng. Tiếng Việt: câu đầy đủ chủ ngữ và vị ngữ, giải thích thuật ngữ tiếng Anh ở lần đầu xuất hiện, không viết tắt "BHYT", "DN", "TP.HCM" mà viết đầy đủ, số theo kiểu Việt Nam (1.234,5), ghi rõ đơn vị. Khi dẫn số thị trường, kèm nguồn và ngày.
