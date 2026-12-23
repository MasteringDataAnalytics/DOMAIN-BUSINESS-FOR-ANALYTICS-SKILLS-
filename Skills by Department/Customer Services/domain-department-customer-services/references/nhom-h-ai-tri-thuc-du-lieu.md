Số trong mục "Ví dụ minh họa" là **số giả định**, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm AI agent, tri thức và dữ liệu: dòng 14-17
- Cây chỉ số nhóm H: AI agent, tri thức và dữ liệu: dòng 18-36
- PT 36. Hiệu quả AI agent và chuyển giao sang nhân viên (AI Agent Performance and Human Handoff): dòng 37-101
- PT 37. Quản trị tri thức và sức khỏe bài viết (Knowledge Management and Article Health): dòng 102-164
- PT 38. Quản trị dữ liệu và niềm tin cho AI (Data Governance and Trust for AI): dòng 165-228

# Phần 9. Nhóm H: AI agent, tri thức và dữ liệu

**Câu hỏi của nhóm:** AI agent đang thật sự giải quyết được bao nhiêu vấn đề, và nền tri thức, dữ liệu phía sau có đủ tin cậy không?

## Tổng quan nhóm AI agent, tri thức và dữ liệu

Ba phân tích trong nhóm này do MDA bổ sung để theo kịp cách các nền tảng dịch vụ đo lường từ năm 2026: hiệu quả của AI agent và việc chuyển giao sang nhân viên, sức khỏe của kho tri thức mà cả người lẫn máy cùng dùng, và việc quản trị dữ liệu khách hàng khi đưa AI vào hội thoại. Ba phân tích này phụ thuộc nhau: AI agent chỉ đúng khi tri thức đúng, và chỉ được phép chạy khi dữ liệu có căn cứ pháp lý.

## Cây chỉ số nhóm H: AI agent, tri thức và dữ liệu

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Vấn đề AI giải quyết [đã xác minh, PT 36]
  - Phiên AI agent [PT 36]
  - (×) Tỷ lệ chấm đã giải quyết
    - Tri thức còn đúng [PT 37]
    - Dữ liệu, quyền truy cập [PT 38]
  - (×) Tỷ lệ không liên hệ lại [PT 36]

Yếu tố bao quanh: Chuyển giao sang nhân viên [PT 36]; Niềm tin và tuân thủ [PT 38].

### Đọc cây chỉ số này thế nào

Gốc của cây là **số vấn đề AI agent giải quyết đã xác minh**. Nó bằng **số phiên AI nhân với tỷ lệ phiên được chấm là đã giải quyết, nhân với tỷ lệ không liên hệ lại** trong 7 ngày (PT 36). Tỷ lệ phiên được chấm đã giải quyết phụ thuộc hai điều kiện: tri thức AI dùng còn đúng (PT 37) và AI được truy cập đúng dữ liệu của khách (PT 38). Hai yếu tố bao quanh là chất lượng chuyển giao sang nhân viên và mức tuân thủ, thứ quyết định doanh nghiệp có được tiếp tục vận hành AI trong hội thoại với khách hay không.

**Ví dụ truy vết (minh họa).** Trong 6 tháng, AI agent trên kênh chat của Công ty Bán lẻ Minh Họa có 120.000 phiên. Nền tảng chấm 46% số phiên là đã giải quyết, nhưng 25% trong số đó khách vẫn liên hệ lại về cùng vấn đề trong 7 ngày, nên số vấn đề giải quyết đã xác minh là 120.000 × 46% × 75% = 41.400 (34,5%). Đi xuống cây, nhánh tri thức cho thấy chỉ 19 trên 48 tình huống phổ biến có hướng dẫn còn đúng. Kết luận: sửa kho tri thức trước khi mở rộng AI agent sang chủ đề mới.

## PT 36. Hiệu quả AI agent và chuyển giao sang nhân viên (AI Agent Performance and Human Handoff)

**Câu hỏi kinh doanh:** AI agent giải quyết xong bao nhiêu phiên khi kiểm lại bằng việc khách không liên hệ lại, và chuyển giao sang nhân viên có trơn tru không?
**Ai dùng:** Giám đốc chăm sóc khách hàng, sản phẩm AI, phân tích dữ liệu.

### Mục tiêu phân tích

Đo AI agent thật sự giải quyết được bao nhiêu vấn đề, bao nhiêu phiên phải chuyển cho nhân viên hoặc bị khách bỏ dở, và việc chuyển giao có giữ được ngữ cảnh không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Phiên AI: chủ đề, kết quả phiên, điểm chấm | Theo phiên | AI agent, chatbot |
| Lượt liên hệ cùng vấn đề trong 7 ngày sau phiên | Theo khách, chủ đề | CRM, tổng đài, chat |
| Phiên chuyển giao: có kèm nội dung đã trao đổi không | Theo phiên | CRM, chat |
| Mức hài lòng sau phiên AI | Theo phản hồi | Khảo sát sau tương tác |
| Chi phí nền tảng AI | Theo tháng | Kế toán |

### Cách tính

```
Tỷ lệ chuyển giao (%) = Số phiên được chuyển sang nhân viên / Tổng số phiên AI × 100
Tỷ lệ bỏ phiên (%) = Số phiên khách bỏ dở vì không được giải quyết / Tổng số phiên AI × 100
Tỷ lệ giải quyết đã xác minh (%) = (Số phiên được chấm đã giải quyết − Số phiên có liên hệ lại trong 7 ngày) / Tổng số phiên AI × 100
Chi phí mỗi vấn đề AI giải quyết = Chi phí nền tảng AI / Số phiên giải quyết đã xác minh
```

Mỗi phiên chỉ nhận một kết quả. Trong Agent Analytics của Salesforce, từ ngày 16/7/2026 kết quả được xác định theo thứ tự: phiên có chuyển cho nhân viên là Escalated; nếu không, phiên bị mô hình ngôn ngữ đánh giá là khách bỏ dở hoặc có điểm giải quyết dưới 3 trên thang 1-5 là Abandoned; phiên có điểm 4-5 là Deflected; phần còn lại là Ambiguous.[33] Tài liệu thêm một bước: kiểm lại phiên Deflected bằng việc khách có liên hệ lại hay không.

### Lưu ý khi phân tích

- **Kết quả phiên là tín hiệu đại diện**: Salesforce lưu ý một lời cảm ơn của khách có thể bị ghi là đã giải quyết dù vấn đề chưa xong.[34]
- **Thay đổi cách chấm từ 16/7/2026** làm gãy chuỗi số liệu; không so trực tiếp số trước và sau mốc này.
- **Tỷ lệ chuyển giao thấp đi kèm tỷ lệ bỏ phiên cao** là dấu hiệu xấu: khách không tìm được lối tới nhân viên.

### Định dạng kết quả đầu ra

Biểu đồ thác nước đi từ tổng số phiên AI, trừ các phiên chuyển giao, bỏ dở, chưa rõ, tới số phiên được chấm đã giải quyết, rồi trừ tiếp phần có liên hệ lại để ra số giải quyết đã xác minh.

Tiêu đề biểu đồ mẫu (số giả định): "46% phiên được chấm đã giải quyết, còn 34,5% sau khi kiểm lại".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định, 6 tháng): 120.000 phiên AI trên kênh chat, đo riêng với chatbot theo kịch bản ở PT 34. Kết quả phiên: 33.600 chuyển giao (28%), 20.400 bỏ dở (17%), 10.800 chưa rõ (9%), 55.200 được chấm đã giải quyết (46%). Trong 55.200 phiên này, 13.800 phiên có liên hệ lại trong 7 ngày, nên giải quyết đã xác minh là 41.400 phiên (34,5%). Trong các phiên chuyển giao, 65% có kèm nội dung đã trao đổi. Mức hài lòng sau phiên AI là 71%, so với 76% của nhân viên. Chi phí nền tảng 480 triệu đồng, tương đương 4.000 đồng mỗi phiên và khoảng 11.600 đồng mỗi vấn đề giải quyết đã xác minh.

Con số 46% của nền tảng giảm còn 34,5% khi kiểm lại, cùng kiểu chênh lệch với tỷ lệ tự phục vụ danh nghĩa và thực ở PT 34. Chi phí 11.600 đồng mỗi vấn đề thấp hơn nhiều so với 24.000 đồng chi phí biến đổi mỗi lượt của nhân viên, nhưng 17% phiên bỏ dở là 20.400 khách có thể đã bỏ đi mà không ai biết. 35% phiên chuyển giao không kèm ngữ cảnh buộc khách phải kể lại từ đầu.

### Tham chiếu và bối cảnh Việt Nam

- Người làm dịch vụ trong khảo sát State of Service cho biết AI giải quyết 30% yêu cầu năm 2025 và kỳ vọng 50% vào năm 2027;[32] con số thứ hai là kỳ vọng, chưa phải kết quả.
- Theo Gartner, khách có xu hướng dùng công cụ AI tạo sinh của bên thứ ba cho nhu cầu dịch vụ nhiều gấp khoảng ba lần chatbot do doanh nghiệp cung cấp,[42] và 87% cho rằng cần có lựa chọn gặp nhân viên thật.[12]
- Từ 1/3/2026, Luật Trí tuệ nhân tạo yêu cầu hệ thống AI tương tác trực tiếp phải để người dùng nhận biết đang trao đổi với máy.[21]

### Bổ sung kỹ thuật 2027

Dựng bộ câu hỏi kiểm thử chuẩn cho từng chủ đề và chạy lại sau mỗi lần sửa tri thức hoặc sửa hướng dẫn cho AI. Theo dõi theo chủ đề thay vì chỉ một con số chung, vì AI có thể rất tốt ở tra cứu đơn và rất kém ở đổi trả.

### Hành động cải thiện chỉ số

1. Báo cáo song song tỷ lệ của nền tảng và tỷ lệ giải quyết đã xác minh.
2. Đặt lối chuyển sang nhân viên ở mọi bước và luôn chuyển kèm nội dung đã trao đổi.
3. Xác định "hạn mức hành động" của AI: việc nào được tự làm, việc nào phải có nhân viên xác nhận, nhất là quyết định về khiếu nại.
4. Đọc mẫu phiên bỏ dở hằng tuần để tìm chủ đề AI chưa nên xử lý.

## PT 37. Quản trị tri thức và sức khỏe bài viết (Knowledge Management and Article Health)

**Câu hỏi kinh doanh:** Bao nhiêu vấn đề được giải bằng bài viết tri thức còn đúng, và bài nào cần sửa trước?
**Ai dùng:** Quản lý tri thức, trưởng nhóm, đào tạo.

### Mục tiêu phân tích

Đánh giá kho tri thức có phủ đủ tình huống, còn đúng và được dùng trong lúc giải quyết yêu cầu hay không, vì cả nhân viên, cổng tự phục vụ và AI agent đều trả lời từ kho này.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Bài viết: chủ đề, ngày tạo, ngày rà soát, chủ sở hữu | Theo bài viết | Cơ sở tri thức |
| Liên kết giữa yêu cầu hỗ trợ và bài viết | Theo yêu cầu | CRM, cơ sở tri thức |
| Lượt xem, đánh giá hữu ích của bài viết | Theo bài viết, kênh | Web, cổng tự phục vụ |
| Kết quả giải quyết của yêu cầu | Theo yêu cầu | CRM |

### Cách tính

```
Tỷ lệ liên kết bài viết (%) = Số vấn đề có gắn ít nhất một bài viết / Tổng số vấn đề × 100
Độ phủ tri thức còn đúng (%) = Số tình huống phổ biến có bài viết còn đúng / Tổng số tình huống phổ biến × 100
Tỷ lệ bài quá hạn rà soát (%) = Số bài quá ngày rà soát / Tổng số bài đang xuất bản × 100
```

Theo KCS (Knowledge-Centered Service), bài viết được tạo và sửa ngay trong lúc giải quyết yêu cầu, và chất lượng bài được kiểm bằng một bảng kiểm chuẩn nội dung.[37] So tỷ lệ giải quyết ngay lần đầu giữa các vấn đề có và không có bài viết đi kèm.

### Lưu ý khi phân tích

- **Gắn bài viết cho có** để đạt chỉ tiêu làm tỷ lệ liên kết cao giả; kiểm tra mẫu xem bài có đúng với vấn đề không.
- **Khi tự phục vụ tốt lên**, những việc dễ không còn tới nhân viên nên tỷ lệ giải quyết ngay lần đầu của nhân viên có thể giảm; KCS coi đó là tín hiệu bình thường.[37]
- **Bài viết trùng lặp** khiến AI và nhân viên trả lời khác nhau cho cùng một câu hỏi.

### Định dạng kết quả đầu ra

Hai khung nhỏ: tình trạng hướng dẫn của các tình huống phổ biến, và tỷ lệ giải quyết ngay lần đầu của vấn đề có và không có bài viết, kèm danh sách bài cần sửa trước.

Tiêu đề biểu đồ mẫu (số giả định): "Vấn đề có gắn bài viết được giải quyết ngay lần đầu nhiều hơn 18 điểm".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): trong 48 tình huống phổ biến, 19 có bài viết còn đúng (39,6%), 12 có bài nhưng đã lỗi thời và 17 chưa có bài. 38,9% số vấn đề có gắn bài viết; tỷ lệ giải quyết ngay lần đầu của nhóm này là 79%, so với 61% của nhóm không gắn bài. Trong 420 bài đang xuất bản, 151 bài quá hạn rà soát (36%). Thời gian trung vị để xuất bản một bài mới là 9 ngày.

Chênh lệch 18 điểm phần trăm cho thấy tri thức đúng là đòn bẩy lớn của tỷ lệ giải quyết, dù một phần chênh lệch có thể do vấn đề có bài viết vốn đã dễ hơn. 29 tình huống chưa có bài hoặc bài sai là nơi cả nhân viên lẫn AI agent phải tự xoay.

### Tham chiếu và bối cảnh Việt Nam

- KCS v6 đổi tên công cụ kiểm tra chất lượng bài viết thành bảng kiểm chuẩn nội dung (Content Standard Checklist) và coi việc bài viết được dùng lại là thước đo giá trị chính.[37]
- Trong khảo sát người tiêu dùng châu Á của Genesys và Twimbit, 75% cho rằng điểm yếu lớn của chatbot là không hiểu vấn đề của họ;[46] khảo sát không gồm Việt Nam.
- Chưa có số liệu công khai về tỷ lệ yêu cầu có liên kết bài viết tri thức tại Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng mô hình ngôn ngữ phát hiện bài viết trùng hoặc mâu thuẫn nhau, và soạn nháp bài mới từ các yêu cầu đã giải quyết để người phụ trách duyệt. Ghi lại bài viết nào AI agent đã dùng trong mỗi phiên để truy được nguồn khi câu trả lời sai.

### Hành động cải thiện chỉ số

1. Viết và sửa 29 tình huống còn thiếu, bắt đầu từ chủ đề nhiều lượt nhất.
2. Gán chủ sở hữu và ngày rà soát cho từng bài; bài quá hạn tự chuyển về trạng thái cần kiểm tra.
3. Cho nhân viên đánh dấu hoặc sửa bài sai ngay trong lúc xử lý yêu cầu.
4. Chỉ cho AI agent trả lời từ các bài đã qua bảng kiểm chuẩn nội dung.

## PT 38. Quản trị dữ liệu và niềm tin cho AI (Data Governance and Trust for AI)

**Câu hỏi kinh doanh:** Dữ liệu khách dùng cho AI có đủ căn cứ pháp lý không, và kênh nào đang chịu rủi ro lộ dữ liệu cao nhất?
**Ai dùng:** Người phụ trách bảo vệ dữ liệu, pháp chế, công nghệ thông tin.

### Mục tiêu phân tích

Kiểm tra dữ liệu khách hàng dùng trong chăm sóc khách hàng và AI có đủ căn cứ pháp lý, được bảo vệ trong hội thoại và được xử lý đúng hạn khi khách yêu cầu hay không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Trạng thái đồng ý theo mục đích xử lý | Theo khách, mục đích | CRM |
| Thông báo ghi âm, thông báo đang trao đổi với AI | Theo kênh, kịch bản | Tổng đài, AI agent |
| Hội thoại có chứa dữ liệu nhạy cảm chưa che | Theo mẫu phiên | Chat, AI agent |
| Yêu cầu của chủ thể dữ liệu: ngày nhận, ngày xử lý | Theo yêu cầu | Hồ sơ pháp chế |
| Sự cố lộ, lọt dữ liệu | Theo sự cố | Hồ sơ pháp chế |

### Cách tính

```
Tỷ lệ có căn cứ đồng ý (%) = Số bản ghi khách có căn cứ hợp lệ cho mục đích đang dùng / Tổng số bản ghi được dùng × 100
Tỷ lệ phiên có che dữ liệu nhạy cảm (%) = Số phiên mẫu không lộ dữ liệu nhạy cảm / Số phiên mẫu kiểm tra × 100
Tỷ lệ xử lý yêu cầu đúng hạn (%) = Số yêu cầu của chủ thể dữ liệu xử lý đúng hạn / Tổng số yêu cầu × 100
```

Lập bảng mục đích xử lý cho từng nguồn dữ liệu tương tác (chăm sóc, tiếp thị, huấn luyện AI) và kiểm tra căn cứ theo từng mục đích, không gộp chung.

### Lưu ý khi phân tích

- **Đồng ý cho chăm sóc không mặc nhiên là đồng ý cho tiếp thị** hay huấn luyện mô hình.
- **Khách tự gõ số thẻ, số giấy tờ** vào khung chat; dữ liệu này đi vào nhật ký nếu không được che.
- **Tài liệu không thay cho tư vấn pháp lý**; mỗi con số cần được người phụ trách bảo vệ dữ liệu xác nhận.

### Định dạng kết quả đầu ra

Bản đồ nhiệt mức rủi ro theo kênh và theo loại rủi ro, kèm bảng mục đích xử lý và căn cứ tương ứng.

Tiêu đề biểu đồ mẫu (số giả định): "Rủi ro dữ liệu tập trung ở cuộc gọi ra và phiên AI".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 96% bản ghi khách có căn cứ cho mục đích chăm sóc nhưng chỉ 58% có căn cứ cho mục đích tiếp thị. Cuộc gọi vào đều có lời thông báo ghi âm; với cuộc gọi ra, tỷ lệ này là 72%. Trong mẫu 400 phiên AI, 81% không lộ dữ liệu nhạy cảm. Có 340 yêu cầu của chủ thể dữ liệu trong năm, 87% được xử lý đúng hạn, và 14 sự cố lộ dữ liệu trong hội thoại.

Rủi ro tập trung ở ba chỗ: dùng dữ liệu chăm sóc cho tiếp thị khi chưa đủ căn cứ, cuộc gọi ra chưa thông báo ghi âm, và phiên AI chưa che hết dữ liệu nhạy cảm. Đây là ba việc phải xử lý trước khi mở rộng AI agent sang kênh mới.

### Tham chiếu và bối cảnh Việt Nam

- Luật Bảo vệ dữ liệu cá nhân có hiệu lực từ 1/1/2026; Nghị định 356/2025/NĐ-CP gồm 5 chương, 42 điều, thay thế Nghị định 13/2023/NĐ-CP và quy định danh mục dữ liệu cá nhân cơ bản, nhạy cảm cùng hồ sơ, thủ tục xử lý.[25][28]
- Luật Bảo vệ quyền lợi người tiêu dùng yêu cầu thông báo rõ mục đích, phạm vi thu thập, sử dụng thông tin trước khi thực hiện.[26]
- Nghị định 142/2026/NĐ-CP hướng dẫn Luật Trí tuệ nhân tạo có hiệu lực từ 1/5/2026, trong đó Điều 18 yêu cầu thông báo khi nội dung do AI tạo ra có thể gây nhầm lẫn, và gắn nhãn âm thanh, hình ảnh, video mô phỏng người thật.[22] Doanh nghiệp dùng giọng nói tổng hợp giống người thật cho cuộc gọi tự động cần rà soát điểm này.

### Bổ sung kỹ thuật 2027

Tự động che dữ liệu nhạy cảm trước khi hội thoại được lưu hoặc gửi tới mô hình ngôn ngữ, và ghi nhật ký mọi lần AI truy cập hồ sơ khách. Thêm chỉ số niềm tin vào dashboard vận hành thay vì để riêng ở bộ phận pháp chế.

### Hành động cải thiện chỉ số

1. Gắn nhãn mục đích xử lý và căn cứ đồng ý cho từng bảng dữ liệu tương tác.
2. Bổ sung lời thông báo ghi âm cho cuộc gọi ra và thông báo "bạn đang trao đổi với AI" ở đầu mỗi phiên.
3. Che tự động số thẻ, số giấy tờ trong chat và phiên AI.
4. Chỉ định người phụ trách bảo vệ dữ liệu tham gia duyệt mọi dự án AI trong chăm sóc khách hàng.
