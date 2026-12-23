Số trong mục "Ví dụ minh họa" là **số giả định**, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Thiết kế và cung cấp dịch vụ: dòng 16-19
- Cây chỉ số nhóm C: Thiết kế và cung cấp dịch vụ: dòng 20-38
- PT 10. Quy trình thiết kế và triển khai nội bộ (Design and Implementation: Internal Process): dòng 39-100
- PT 11. Quy trình phục vụ nhìn từ phía khách hàng (Design and Implementation: External Process): dòng 101-170
- PT 12. Quản lý kỳ vọng khách hàng (Managing Customer Expectations): dòng 171-233
- PT 13. Năng lực dịch vụ khách hàng (Customer Service): dòng 234-295
- PT 14. Cải tiến hành trình khách hàng (Customer Journey Iteration): dòng 296-356

# Phần 4. Nhóm C: Thiết kế và cung cấp dịch vụ

**Câu hỏi của nhóm:** Dịch vụ khách thật sự nhận được có dễ dùng và đúng như đã báo không?

## Tổng quan nhóm Thiết kế và cung cấp dịch vụ

Năm phân tích trong nhóm này đi từ cách doanh nghiệp thiết kế quy trình bên trong tới những gì khách nhận được bên ngoài: thay đổi được triển khai thế nào, quy trình bắt khách tốn bao nhiêu công sức, thông tin báo cho khách có đúng không, bộ phận chăm sóc khách hàng có đủ quy chuẩn và công cụ không, và hành trình có được cải tiến đúng chỗ không.

## Cây chỉ số nhóm C: Thiết kế và cung cấp dịch vụ

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Lượt liên hệ phát sinh [từ thiết kế dịch vụ]
  - Số giao dịch qua quy trình
  - (×) Lượt liên hệ mỗi giao dịch
    - Quy trình nhiều bước [PT 11]
    - (+) Thông tin sai lệch [PT 12]
    - (+) Thay đổi thiếu chuẩn bị [PT 10]

Yếu tố bao quanh: Quy chuẩn xử lý [PT 13]; Nhịp cải tiến hành trình [PT 14].

### Đọc cây chỉ số này thế nào

Gốc của cây là **số lượt liên hệ phát sinh từ thiết kế dịch vụ**, tức phần khối lượng tổng đài mà chính quy trình tạo ra. Nó bằng **số giao dịch đi qua quy trình nhân với số lượt liên hệ trên mỗi giao dịch**. Số lượt trên mỗi giao dịch tăng lên vì ba nguyên nhân cộng dồn: quy trình nhiều bước (PT 11), thông tin báo cho khách sai lệch (PT 12) và thay đổi được triển khai khi tuyến đầu chưa sẵn sàng (PT 10). Hai yếu tố bao quanh là quy chuẩn xử lý của bộ phận (PT 13) và nhịp cải tiến hành trình (PT 14).

**Ví dụ truy vết (minh họa).** Quy trình đổi trả, hoàn tiền của Công ty Bán lẻ Minh Họa có 128.000 vấn đề trong năm nhưng tạo ra 240.000 lượt liên hệ, tức gần 1,9 lượt mỗi vấn đề. Đi xuống cây, số vấn đề đổi trả đi theo doanh số và không bất thường; phần bất thường là số lượt trên mỗi vấn đề. Tách tiếp: quy trình có 7 bước, cam kết hoàn tiền ghi 5 ngày trong khi thực tế trung vị 8,2 ngày. Nếu khách chỉ cần liên hệ một lần, số lượt giảm 112.000. Kết luận: rút bước và sửa thông tin cam kết có tác dụng lớn hơn thêm người trực.

## PT 10. Quy trình thiết kế và triển khai nội bộ (Design and Implementation: Internal Process)

**Câu hỏi kinh doanh:** Thay đổi dịch vụ mất bao lâu để triển khai, và thiếu tiếng nói của tuyến đầu gây thêm bao nhiêu lượt liên hệ?
**Ai dùng:** Vận hành, sản phẩm, giám đốc chăm sóc khách hàng.

### Mục tiêu phân tích

Đánh giá cách doanh nghiệp thiết kế, phê duyệt và triển khai thay đổi dịch vụ: có cấu trúc không, có dùng phản hồi của khách không, và tuyến đầu có được tham gia từ sớm không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh sách thay đổi dịch vụ, chính sách, quy trình | Theo thay đổi | Hệ thống theo dõi công việc |
| Mốc đề xuất, duyệt, bắt đầu, hoàn thành, sửa lại | Theo thay đổi | Quản lý dự án |
| Phòng ban tham gia ở từng bước | Theo thay đổi | Biên bản họp |
| Lượt liên hệ 30 ngày trước và sau thay đổi | Theo chủ đề, ngày | CRM, tổng đài |

### Cách tính

```
Tỷ lệ đúng hạn (%) = Số thay đổi đúng hạn / Tổng số thay đổi × 100
Tỷ lệ làm lại (%) = Số thay đổi phải sửa sau triển khai / Tổng số thay đổi × 100
Hiệu suất dòng chảy (%) = Thời gian làm việc thực / Tổng thời gian từ đề xuất tới triển khai × 100
```

Đánh dấu thay đổi nào có dùng phản hồi của khách và có bộ phận chăm sóc khách hàng tham gia từ khâu thiết kế, rồi so mức tăng lượt liên hệ sau thay đổi giữa hai nhóm.

### Lưu ý khi phân tích

- **Thay đổi có tuyến đầu tham gia** có thể vốn đã đơn giản hơn; so sánh trong cùng nhóm độ phức tạp.
- **Thay đổi nhỏ** thường không được ghi nhận.
- **Mùa cao điểm** làm tăng lượt liên hệ, dễ quy nhầm cho thay đổi.

### Định dạng kết quả đầu ra

Biểu đồ thác nước phân rã thời gian từ đề xuất tới triển khai thành thời gian làm việc và thời gian chờ, kèm bảng so sánh lượt liên hệ trước và sau thay đổi.

Tiêu đề biểu đồ mẫu (số giả định): "35 trong 46 ngày triển khai một thay đổi là thời gian chờ".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): trong 62 thay đổi, 37 đúng hạn (59,7%) và 19 phải làm lại (30,6%); 21 thay đổi dùng phản hồi của khách (33,9%), 14 có bộ phận chăm sóc khách hàng tham gia từ khâu thiết kế (22,6%). Lượt liên hệ 30 ngày sau thay đổi tăng 3% khi có tham gia và tăng 21% khi không có. Thời gian trung vị 46 ngày, trong đó 11 ngày làm việc thực, hiệu suất dòng chảy 23,9%.

Chênh lệch 18 điểm phần trăm là lập luận mạnh để đưa tuyến đầu vào khâu thiết kế, nhưng nhóm có tham gia chỉ gồm 14 thay đổi nên cần theo dõi thêm. 35 trong 46 ngày là chờ đợi; rút ngắn khâu duyệt sẽ hiệu quả hơn yêu cầu làm nhanh hơn.

### Tham chiếu và bối cảnh Việt Nam

- Luật Thương mại điện tử và Nghị định 248/2026/NĐ-CP cùng có hiệu lực từ 1/7/2026,[24] là ví dụ về một đợt thay đổi chính sách mà tuyến đầu cần được chuẩn bị trước.
- Chưa có số liệu công khai về tỷ lệ thay đổi dịch vụ phải làm lại tại doanh nghiệp Việt Nam.

### Bổ sung kỹ thuật 2027

Trước khi triển khai, dùng dữ liệu lịch sử để dự báo số lượt liên hệ phát sinh cho từng loại thay đổi và đưa con số đó vào hồ sơ đề xuất. Sau triển khai, so thực tế với dự báo bằng chuỗi thời gian có loại mùa vụ.

### Hành động cải thiện chỉ số

1. Thêm bước bộ phận chăm sóc khách hàng xác nhận vào mọi thay đổi có ảnh hưởng tới khách.
2. Đặt thời hạn duyệt tối đa, quá hạn tự chuyển lên cấp trên.
3. Thử nghiệm ở phạm vi nhỏ trước khi triển khai toàn bộ.
4. Đánh giá sau 30 ngày cho mỗi thay đổi lớn.

## PT 11. Quy trình phục vụ nhìn từ phía khách hàng (Design and Implementation: External Process)

**Câu hỏi kinh doanh:** Quy trình nào bắt khách tốn nhiều công sức nhất, và sự cố nào khách phải tự phát hiện?
**Ai dùng:** Vận hành, sản phẩm, chăm sóc khách hàng.

### Mục tiêu phân tích

Đánh giá các quy trình khách phải đi qua có dễ dàng và chủ động không: khách tốn bao nhiêu bước, bao nhiêu lần liên hệ, và khi có sự cố thì doanh nghiệp báo trước hay để khách tự phát hiện.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Số bước, số lần liên hệ, thời gian của từng quy trình | Theo yêu cầu | CRM, đơn hàng |
| Điểm nỗ lực và mức hài lòng theo quy trình | Theo phản hồi | Khảo sát sau tương tác |
| Sự cố và thời điểm khách được thông báo | Theo đơn | Đơn hàng, giao vận |
| Quy định quyền hạn của tuyến đầu | Theo loại việc | Tài liệu chính sách |

### Cách tính

```
CES (%) = Số khách chọn 5, 6 hoặc 7 trên thang đồng ý 7 điểm / Tổng số phản hồi × 100
Số lần liên hệ mỗi vấn đề = Tổng số lượt liên hệ của quy trình / Số vấn đề của quy trình
Tỷ lệ thông báo chủ động (%) = Số sự cố khách được báo trước khi hỏi / Tổng số sự cố × 100
```

Điểm nỗ lực của khách hỏi mức đồng ý với một phát biểu về việc doanh nghiệp đã làm cho việc xử lý vấn đề trở nên dễ dàng. Cách tính theo tỷ lệ chọn 5-7 là cách Gartner khuyến nghị; nhiều nơi báo cáo điểm trung bình nên khó so sánh,[40] vì vậy nên báo cáo cả hai. Chọn 4 đến 6 quy trình khách dùng nhiều nhất và tự đi thử như một khách hàng.

### Lưu ý khi phân tích

- **Nhân viên nội bộ đi thử** dễ bỏ qua bước khó vì đã biết trước quy trình.
- **Khách bỏ cuộc giữa chừng** không xuất hiện trong dữ liệu hài lòng.
- **Kết quả bị từ chối** cũng làm điểm thấp, không riêng gì quy trình.

### Định dạng kết quả đầu ra

Bản đồ nhiệt so sánh các quy trình trên bốn chỉ số: số bước, số lần liên hệ, số ngày và điểm nỗ lực, kèm danh sách cơ hội thông báo chủ động.

Tiêu đề biểu đồ mẫu (số giả định): "Quy trình càng nhiều bước và nhiều lần liên hệ, điểm nỗ lực càng thấp".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định):

| Quy trình | Số bước | Lần liên hệ | Số ngày (trung vị) | CES |
|---|---|---|---|---|
| Đổi địa chỉ giao | 3 | 1,2 | 0,2 | 83% |
| Điều chỉnh hóa đơn | 5 | 1,5 | 4,1 | 62% |
| Bảo hành | 6 | 1,7 | 9,5 | 55% |
| Đổi trả, hoàn tiền | 7 | 1,9 | 8,2 | 41% |

Trong bốn quy trình, quy trình cần nhiều lần liên hệ hơn có điểm nỗ lực thấp hơn. Bốn điểm dữ liệu chưa đủ để kết luận thống kê nhưng là gợi ý rõ về nơi cần đơn giản hóa. Về mức chủ động: 289.800 đơn giao trễ (13,8% của 2,1 triệu đơn), chỉ 52.164 đơn được báo trước cho khách (18%). Doanh nghiệp đã biết đơn trễ trong hệ thống nhưng để 82% khách tự phát hiện và gọi tới.

### Tham chiếu và bối cảnh Việt Nam

- Salesforce mô tả điểm nỗ lực theo thang 1-5 lấy trung bình,[31] khác cách tính theo tỷ lệ 5-7 ở trên; cần ghi rõ thang đo khi báo cáo.
- Năm 2025 có hơn 4,1 tỷ bưu gửi được chuyển phát tại Việt Nam,[20] nên sự cố giao hàng là nguồn liên hệ lớn của ngành bán lẻ.
- Chưa có số liệu công khai về tỷ lệ đơn giao trễ và tỷ lệ thông báo chủ động.

### Bổ sung kỹ thuật 2027

Dùng dữ liệu hành vi để đoán trước nhu cầu, ví dụ khách hay hỏi gì sau khi mua 7 ngày, rồi gửi hướng dẫn trước. Tự động phát hiện đơn sắp trễ từ dữ liệu vận đơn và gửi thông báo kèm thời gian giao mới.

### Hành động cải thiện chỉ số

1. Gửi thông báo tự động khi hệ thống phát hiện đơn trễ, kèm thời gian giao mới.
2. Cắt bớt bước trong quy trình đổi trả, mục tiêu khách chỉ liên hệ một lần.
3. Cho khách tự theo dõi trạng thái hoàn tiền.
4. Kiểm tra quy trình bằng khách hàng thật mỗi quý.

## PT 12. Quản lý kỳ vọng khách hàng (Managing Customer Expectations)

**Câu hỏi kinh doanh:** Thời gian và kết quả báo cho khách có khớp với thực tế và nhất quán giữa các kênh không?
**Ai dùng:** Marketing, nội dung, chăm sóc khách hàng.

### Mục tiêu phân tích

Xác định khách được báo gì, qua kênh nào, có nhất quán và đúng thực tế không, và khi thông tin sai thì ai sửa, mất bao lâu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Nội dung khách đọc hoặc nghe | Theo kênh, chủ đề | Marketing, kịch bản tổng đài |
| Thời gian và kết quả dịch vụ thực tế | Theo yêu cầu | Đơn hàng, kế toán |
| Câu hỏi "kết quả có đúng như được thông báo không" | Theo phản hồi | Khảo sát khách hàng |
| Khiếu nại gắn nhãn sai khác thông tin | Theo vụ việc | CRM |

### Cách tính

```
Tỷ lệ nội dung mâu thuẫn (%) = Số nội dung mâu thuẫn giữa các kênh / Tổng số nội dung rà soát × 100
Tỷ lệ đúng như thông báo (%) = Số khách xác nhận đúng / Tổng số khách trả lời × 100
Thời gian nên cam kết = Phân vị 80 hoặc 90 của thời gian thực tế
```

So thời gian đã thông báo với phân bố thời gian thực tế. Dùng phân vị 80 hoặc 90 thay cho trung bình, vì trung bình khiến khoảng một nửa số khách nhận kết quả chậm hơn lời hứa.

### Lưu ý khi phân tích

- **Kỳ vọng còn đến từ đối thủ** và trải nghiệm ngoài ngành.
- **Thông báo thời gian quá dài** để an toàn sẽ giảm khiếu nại nhưng có thể làm mất đơn hàng.
- **Nhân viên hứa miệng** ngoài kịch bản thường không để lại dữ liệu.

### Định dạng kết quả đầu ra

Biểu đồ quả tạ thể hiện khoảng thời gian mỗi kênh thông báo, đặt trên cùng thước đo với thời gian thực tế, kèm bảng nội dung mâu thuẫn theo kênh.

Tiêu đề biểu đồ mẫu (số giả định): "Không kênh nào báo thời gian hoàn tiền bao được phân vị 90 của thực tế".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): trong 120 nội dung được rà soát, 26 nội dung mâu thuẫn (21,7%). Thời gian hoàn tiền có ba phiên bản: website ghi 5 ngày, tổng đài báo 5-7 ngày, email ghi 7-10 ngày, trong khi thực tế trung vị 8,2 ngày và phân vị 90 là 12 ngày. 64% khách nói kết quả đúng như được thông báo. 18.720 trên 48.000 khiếu nại (39%) có yếu tố thực tế khác thông tin đã báo.

Chỉ phiên bản trong email bao được mức trung vị, và không phiên bản nào bao được phân vị 90. Khách đọc website là nhóm thất vọng nhiều nhất. 39% khiếu nại có thể giảm bằng cách sửa nội dung, chi phí thấp hơn nhiều so với cải tạo vận hành.

### Tham chiếu và bối cảnh Việt Nam

- Cung cấp thông tin không đầy đủ, không chính xác chiếm 9,2% số vụ việc người tiêu dùng phản ánh năm 2025.[7]
- Từ 1/7/2026, Luật Thương mại điện tử yêu cầu công khai quy trình tiếp nhận, giải quyết phản ánh, yêu cầu, khiếu nại của người tiêu dùng.[23]
- Chưa có số liệu công khai về thời gian hoàn tiền thực tế của các nhà bán lẻ Việt Nam.

### Bổ sung kỹ thuật 2027

Lưu nội dung cam kết trong một nguồn chuẩn duy nhất và cho AI agent, chatbot chỉ trả lời từ nguồn đó. Dùng mô hình ngôn ngữ quét ghi âm, chat để phát hiện lời hứa ngoài kịch bản.

### Hành động cải thiện chỉ số

1. Lập một nguồn thông tin chuẩn duy nhất cho mọi kênh, có người phụ trách.
2. Đổi cam kết hoàn tiền theo phân vị 90 của thực tế, rút ngắn dần khi quy trình tốt lên.
3. Thông báo trạng thái ở từng mốc thay vì chỉ báo lúc đầu.
4. Cho nhân viên báo lỗi nội dung bằng một nút trong hệ thống.

## PT 13. Năng lực dịch vụ khách hàng (Customer Service)

**Câu hỏi kinh doanh:** Tình huống nào chưa có hướng dẫn đúng, và nhân viên mất bao nhiêu thời gian tra cứu trong mỗi tương tác?
**Ai dùng:** Giám đốc chăm sóc khách hàng, trưởng nhóm, đào tạo.

### Mục tiêu phân tích

Đánh giá tổng thể bộ phận chăm sóc khách hàng trên năm mặt: quy chuẩn xử lý, đào tạo, khả năng giải quyết, sử dụng phản hồi và công cụ. Kết quả cho biết cần đi sâu vào phân tích nào ở nhóm G và H.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Quy chuẩn, kịch bản, bài viết hướng dẫn | Theo tình huống, ngày cập nhật | Cơ sở tri thức |
| Hồ sơ đào tạo | Theo nhân viên | Nhân sự, đào tạo |
| Tương tác 12 tháng: kênh, chủ đề, kết quả | Theo lượt | CRM, tổng đài |
| Thời gian tra cứu, chuyển màn hình, nhập liệu | Theo mẫu 30-50 tương tác | Quan sát, ghi màn hình ứng dụng |

### Cách tính

```
Độ phủ quy chuẩn còn đúng (%) = Số tình huống có hướng dẫn còn đúng / Tổng số tình huống phổ biến × 100
Tỷ trọng tra cứu (%) = Thời gian tra cứu / Thời gian xử lý × 100
```

Lập danh sách các tình huống chiếm khoảng 80% khối lượng và đối chiếu với quy chuẩn hiện có. Quan sát 30 đến 50 tương tác để phân rã một tương tác thành các phần: xác minh, tra cứu, trao đổi, nhập liệu.

### Lưu ý khi phân tích

- **Nhân viên bị quan sát** thường làm đúng quy trình hơn bình thường.
- **Quy chuẩn nằm rải rác** trong nhóm chat, khó xác định bản hiện hành.
- **Nhân viên giỏi bù cho công cụ kém**, che lấp vấn đề hệ thống.

### Định dạng kết quả đầu ra

Thanh xếp chồng phân rã thời gian của một tương tác thành các phần, đặt cạnh mức mục tiêu, kèm bảng tình huống phổ biến và tình trạng hướng dẫn.

Tiêu đề biểu đồ mẫu (số giả định): "Tra cứu chiếm 2,6 trong 6,8 phút của một cuộc gọi".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): trong 48 tình huống phổ biến, 31 có hướng dẫn (64,6%), trong đó 19 còn đúng (39,6% tổng số). Mỗi nhân viên được đào tạo 22 giờ mỗi năm. Tỷ lệ giải quyết ngay lần đầu 68%. Nhân viên dùng 5 hệ thống; tra cứu chiếm 38% thời gian xử lý, khoảng 2,6 trong 6,8 phút của mỗi cuộc gọi.

Với 60,4% tình huống còn lại, câu trả lời phụ thuộc vào từng nhân viên. Đào tạo thêm khó tạo khác biệt nếu hướng dẫn sai và công cụ rời rạc vẫn giữ nguyên.

### Tham chiếu và bối cảnh Việt Nam

- SQM Group ghi nhận tỷ lệ giải quyết ngay lần đầu bình quân 71% trong đối chuẩn tổng đài Bắc Mỹ năm 2022, đo bằng khảo sát sau cuộc gọi.[36] Số này khác thị trường và khác cách đo với ví dụ minh họa.
- KCS v6 coi việc tạo và sửa bài viết tri thức là một phần của quá trình giải quyết yêu cầu, không phải việc làm thêm.[37]
- Chưa có số liệu công khai về tỷ trọng thời gian tra cứu tại tổng đài Việt Nam.

### Bổ sung kỹ thuật 2027

Hợp nhất hồ sơ khách, đơn hàng và lịch sử liên hệ trong một màn hình, rồi mới thử công cụ gợi ý câu trả lời bằng AI. AI gợi ý trên một kho tri thức sai sẽ nhân sai sót lên nhanh hơn (xem PT 37).

### Hành động cải thiện chỉ số

1. Viết lại hướng dẫn cho 29 tình huống chưa có hoặc đã sai, bắt đầu từ nhóm nhiều lượt nhất.
2. Hợp nhất màn hình làm việc: hồ sơ khách, đơn hàng, lịch sử liên hệ trong một giao diện.
3. Gán chủ sở hữu và ngày hết hạn cho từng bài trong cơ sở tri thức.
4. Chỉ thử AI gợi ý câu trả lời sau khi kho tri thức đã được làm sạch.

## PT 14. Cải tiến hành trình khách hàng (Customer Journey Iteration)

**Câu hỏi kinh doanh:** Cải tiến có đang diễn ra ở giai đoạn khách cần nhất, và có đo được kết quả trước, sau không?
**Ai dùng:** Sản phẩm, vận hành, trưởng nhóm trải nghiệm khách hàng.

### Mục tiêu phân tích

Đo tần suất và chất lượng của việc cập nhật hành trình khách hàng, xem bản đồ hành trình có dẫn tới thay đổi thật hay chỉ là tài liệu trưng bày.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lịch sử cập nhật của từng hành trình | Theo hành trình | Tài liệu sản phẩm |
| Cải tiến đã triển khai và nguồn khởi phát | Theo cải tiến | Hệ thống theo dõi công việc |
| Kết quả trước và sau của từng cải tiến | Theo cải tiến | Báo cáo quản trị |
| Điểm ưu tiên theo giai đoạn (từ PT 09) | Theo giai đoạn | Khảo sát khách hàng |

### Cách tính

```
Tuổi trung bình của hành trình (tháng) = Tổng số tháng kể từ lần cập nhật cuối / Số hành trình
Tỷ lệ cải tiến được đo (%) = Số cải tiến có kết quả trước và sau / Tổng số cải tiến × 100
```

Đếm số cải tiến trong 12 tháng theo nguồn khởi phát (phản hồi, dữ liệu, đối thủ, yêu cầu lãnh đạo), rồi tìm khoảng trống: giai đoạn có điểm ưu tiên cao ở PT 09 nhưng không có cải tiến nào.

### Lưu ý khi phân tích

- **Cập nhật tài liệu** khác với thay đổi trải nghiệm.
- **Thay đổi quá dày** khiến tuyến đầu không theo kịp và khách bối rối.
- **Nhiều cải tiến cùng lúc** làm không tách được tác động từng cái.

### Định dạng kết quả đầu ra

Ma trận đặt từng hành trình theo điểm ưu tiên và số cải tiến đã làm, kèm dòng thời gian cải tiến và bảng kết quả đo.

Tiêu đề biểu đồ mẫu (số giả định): "Hành trình cần cải tiến nhất lại không có cải tiến nào".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 5 hành trình chính có tuổi trung bình 17 tháng, chỉ 1 hành trình được cập nhật trong 12 tháng qua. Có 9 cải tiến đã triển khai, 3 cải tiến được đo trước và sau (33,3%). Đổi trả, hoàn tiền có điểm ưu tiên cao nhất nhưng không có cải tiến nào.

Cải tiến đang diễn ra ở nơi dễ làm, không phải nơi khách cần nhất. Hai phần ba số cải tiến không được đo, nên doanh nghiệp không biết nên nhân rộng hay dừng cái nào.

### Tham chiếu và bối cảnh Việt Nam

- Điểm trưởng thành trải nghiệm khách hàng của doanh nghiệp Việt Nam chỉ nhích từ 3,0 lên 3,05 trên thang 5 sau một năm.[11]
- Chưa có số liệu công khai về tần suất cập nhật hành trình khách hàng tại doanh nghiệp Việt Nam.

### Bổ sung kỹ thuật 2027

Với luồng số và AI agent, thử nghiệm A/B từng thay đổi nhỏ thay vì triển khai đồng loạt. Giữ một bảng theo dõi chung: mỗi cải tiến có số đo nền, số đo sau 30 và 90 ngày.

### Hành động cải thiện chỉ số

1. Lập nhóm liên phòng ban cho hành trình đổi trả với mục tiêu 90 ngày.
2. Đặt nhịp rà soát hành trình hằng quý.
3. Không triển khai cải tiến nào nếu chưa có số đo nền.
4. Dừng các cải tiến không cho kết quả sau hai kỳ đo.
