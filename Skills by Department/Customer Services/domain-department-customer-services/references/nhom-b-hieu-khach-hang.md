Số trong mục "Ví dụ minh họa" là **số giả định**, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Hiểu khách hàng và hành động: dòng 15-18
- Cây chỉ số nhóm B: Hiểu khách hàng và hành động: dòng 19-38
- PT 06. Phân khúc và chân dung khách hàng (Customer Demographics): dòng 39-109
- PT 07. Tiếng nói khách hàng (Voice of the Customer): dòng 110-173
- PT 08. Chuyển hiểu biết thành hành động (Converting Customer Insights into Action): dòng 174-236
- PT 09. Bản đồ hành trình khách hàng (Journey Mapping): dòng 237-309

# Phần 3. Nhóm B: Hiểu khách hàng và hành động

**Câu hỏi của nhóm:** Doanh nghiệp có đang nghe đúng khách hàng, và sau khi nghe có làm gì không?

## Tổng quan nhóm Hiểu khách hàng và hành động

Bộ phận chăm sóc khách hàng nắm nguồn dữ liệu khách hàng nhiều nhất doanh nghiệp: hàng trăm nghìn cuộc gọi, đoạn chat và khảo sát mỗi năm. Bốn phân tích trong nhóm này kiểm tra dữ liệu đó có được thu thập đủ, hiểu đúng và biến thành thay đổi thật hay không.

## Cây chỉ số nhóm B: Hiểu khách hàng và hành động

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Thay đổi từ khách hàng [hoàn thành mỗi năm]
  - Phát hiện ghi nhận
    - Nguồn lắng nghe [PT 07]
    - Độ phủ hành trình [PT 09]
  - (×) Tỷ lệ thành hành động [PT 08]
    - Có người phụ trách [PT 08]
    - (×) Hoàn thành [PT 08]

Yếu tố bao quanh: Phân khúc, chân dung [PT 06]; Báo lại khách hàng [PT 08].

### Đọc cây chỉ số này thế nào

Gốc của cây là **số thay đổi xuất phát từ khách hàng được hoàn thành mỗi năm**. Nó bằng **số phát hiện được ghi nhận nhân với tỷ lệ chuyển thành hành động**. Số phát hiện phụ thuộc số nguồn lắng nghe đang được phân tích (PT 07) và độ phủ của bản đồ hành trình (PT 09). Tỷ lệ chuyển thành hành động là tích của tỷ lệ phát hiện có người phụ trách và tỷ lệ hoàn thành trong số đã có người phụ trách (PT 08). Hai yếu tố bao quanh là chất lượng phân khúc (PT 06), thứ quyết định phát hiện có đủ cụ thể để hành động không, và việc báo lại cho khách, thứ quyết định lần sau khách còn góp ý nữa không.

**Ví dụ truy vết (minh họa).** Công ty Bán lẻ Minh Họa ghi nhận 1.860 phát hiện trong năm nhưng chỉ hoàn thành 186 thay đổi (10%). Đi xuống cây, số phát hiện không ít; vấn đề nằm ở nhánh chuyển đổi: 28% phát hiện có người phụ trách, và trong số đó 35,8% được hoàn thành (28% × 35,8% = 10%). Tách tiếp nhánh đầu, 720 phát hiện đã được phân loại nhưng không phòng ban nào nhận. Kết luận: cần quy định phòng ban chịu trách nhiệm mặc định cho từng chủ đề, không cần mở thêm khảo sát.

## PT 06. Phân khúc và chân dung khách hàng (Customer Demographics)

**Câu hỏi kinh doanh:** Nhóm khách nào dùng nhiều nguồn lực phục vụ so với giá trị mang lại, và nhóm nào cần được ưu tiên?
**Ai dùng:** Marketing, chăm sóc khách hàng, phân tích dữ liệu.

### Mục tiêu phân tích

Đánh giá doanh nghiệp biết rõ khách hàng của mình tới đâu, phân khúc có dùng được để ra quyết định phục vụ không, và nhóm nào đang dùng nhiều nguồn lực chăm sóc so với giá trị mang lại.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Hồ sơ khách: khu vực, ngày bắt đầu, kênh ưa thích | Theo khách | CRM |
| Lịch sử giao dịch 12 đến 24 tháng | Theo đơn | Đơn hàng |
| Lịch sử liên hệ có mã khách | Theo lượt | CRM, tổng đài |
| Tài liệu phân khúc, chân dung hiện có | Theo phiên bản | Tài liệu marketing |

### Cách tính

```
Độ đầy đủ của trường (%) = Số hồ sơ có giá trị hợp lệ / Tổng số hồ sơ × 100
Lượt liên hệ trên khách = Số lượt liên hệ của phân khúc / Số khách của phân khúc
Tỷ trọng liên hệ so với doanh thu = Tỷ trọng lượt liên hệ của phân khúc / Tỷ trọng doanh thu của phân khúc
```

Phân khúc theo hành vi trước (độ mới, tần suất, giá trị mua, thâm niên), rồi mới dùng nhân khẩu học để mô tả từng phân khúc. Đối chiếu chân dung khách hàng hiện có với dữ liệu thật và đánh dấu giả định không còn đúng.

### Lưu ý khi phân tích

- **Khách dùng nhiều số điện thoại** tạo hồ sơ trùng, làm sai số lượt trên mỗi khách.
- **Dữ liệu cá nhân** chỉ được thu thập và dùng khi có căn cứ hợp pháp, nhất là sự đồng ý của khách.
- **Phân khúc quá chi tiết** khiến tuyến đầu không áp dụng được.

### Định dạng kết quả đầu ra

Biểu đồ phân tán đặt từng phân khúc theo doanh thu trên khách và số lượt liên hệ trên khách, kích thước điểm theo số khách, kèm bảng độ đầy đủ dữ liệu theo trường.

Tiêu đề biểu đồ mẫu (số giả định): "Khách mới chi tiêu thấp nhất nhưng liên hệ nhiều hơn mức bình quân".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định):

| Phân khúc | Khách hàng | Doanh thu (tỷ đồng) | Doanh thu trên khách (triệu đồng) | Lượt liên hệ | Lượt trên khách |
|---|---|---|---|---|---|
| Trung thành giá trị cao | 50.400 | 504,0 | 10,00 | 240.000 | 4,76 |
| Mua thường xuyên | 147.000 | 504,0 | 3,43 | 420.000 | 2,86 |
| Mua thỉnh thoảng | 138.600 | 163,8 | 1,18 | 276.000 | 1,99 |
| Mới dưới 6 tháng | 84.000 | 88,2 | 1,05 | 264.000 | 3,14 |
| **Tổng** | **420.000** | **1.260,0** | **3,00** | **1.200.000** | **2,86** |

Khách mới liên hệ 3,14 lượt mỗi người dù chi tiêu thấp nhất, thường là dấu hiệu khâu hướng dẫn ban đầu còn thiếu. Nhóm giá trị cao chiếm 12% số khách, 40% doanh thu và 20% số lượt; để nhóm này chờ chung hàng với mọi khách là rủi ro doanh thu. Độ đầy đủ dữ liệu: số điện thoại 96%, email 58%, ngày sinh 41%, kênh ưa thích 12%, nên chưa thể cá nhân hóa kênh liên hệ.

### Tham chiếu và bối cảnh Việt Nam

- Khoảng 60% dân số Việt Nam tham gia mua sắm trực tuyến năm 2025,[3] nên tệp khách của nhà bán lẻ đa kênh trải rộng về tuổi và vùng miền.
- Từ 1/1/2026, việc xử lý dữ liệu cá nhân chịu sự điều chỉnh của Luật Bảo vệ dữ liệu cá nhân và Nghị định 356/2025/NĐ-CP, trong đó có danh mục dữ liệu cơ bản và dữ liệu nhạy cảm.[25][28]
- Chưa có số liệu công khai về số lượt liên hệ trên mỗi khách theo phân khúc tại Việt Nam.

### Bổ sung kỹ thuật 2027

Hợp nhất hồ sơ trùng bằng so khớp mờ trên số điện thoại, email, địa chỉ. Dùng mô hình dự báo để gắn cho mỗi khách xác suất liên hệ trong 30 ngày tới, làm đầu vào cho hướng dẫn chủ động và dự báo khối lượng (PT 31).

### Hành động cải thiện chỉ số

1. Lập hàng chờ ưu tiên cho nhóm trung thành giá trị cao.
2. Gửi chuỗi hướng dẫn chủ động trong 30 ngày đầu cho khách mới.
3. Hợp nhất hồ sơ trùng theo số điện thoại và email.
4. Cho nhân viên hỏi và ghi kênh ưa thích ngay trong cuộc gọi; cập nhật chân dung khách hàng ít nhất mỗi năm.

## PT 07. Tiếng nói khách hàng (Voice of the Customer)

**Câu hỏi kinh doanh:** Công ty đang nghe khách qua những nguồn nào, và người trả lời khảo sát có đại diện cho toàn bộ khách không?
**Ai dùng:** Trưởng nhóm trải nghiệm khách hàng, chăm sóc khách hàng, sản phẩm.

### Mục tiêu phân tích

Đánh giá doanh nghiệp đang lắng nghe khách qua những nguồn nào, dữ liệu có đại diện không, và tiếng nói khách hàng (VoC, Voice of the Customer) có được chia sẻ và đo tác động hay không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Kết quả khảo sát, tỷ lệ trả lời | Theo kênh, phân khúc | Khảo sát sau tương tác |
| Ghi âm, nội dung chat, bình luận | Theo lượt | Tổng đài, chat, mạng xã hội |
| Đặc điểm người trả lời so với toàn bộ khách | Theo khách | CRM |
| Danh sách phòng ban nhận báo cáo và hành động phát sinh | Theo kỳ | Báo cáo quản trị |

### Cách tính

```
Độ phủ nguồn (%) = Số nguồn được phân tích thường xuyên / Số nguồn hiện có × 100
NPS (Net Promoter Score) = % người ủng hộ (điểm 9-10) − % người phản đối (điểm 0-6)
CSAT (%) = Số phản hồi 4-5 trên thang 5 / Tổng số phản hồi × 100
Tỷ lệ trả lời (%) = Số khảo sát được trả lời / Số khảo sát đã gửi × 100
```

NPS đo mức sẵn lòng giới thiệu, CSAT (Customer Satisfaction Score) đo mức hài lòng sau tương tác; hai công thức trên trùng với cách tính Salesforce công bố.[31] Sau khi tính, kiểm tra thiên lệch bằng cách so tỷ lệ giải quyết ngay lần đầu, phân khúc và kênh của người trả lời với toàn bộ khách.

### Lưu ý khi phân tích

- **Khảo sát chỉ phản ánh người chịu trả lời**; kết quả cao có thể do mẫu lệch.
- **Nhân viên xin điểm cao** làm hỏng dữ liệu.
- **Hỏi quá nhiều** gây mệt mỏi khảo sát và kéo tỷ lệ trả lời xuống.

### Định dạng kết quả đầu ra

Thanh xếp chồng cơ cấu người ủng hộ, trung lập, phản đối, kèm bản đồ nguồn lắng nghe theo giai đoạn hành trình và biểu đồ Pareto chủ đề phản hồi.

Tiêu đề biểu đồ mẫu (số giả định): "Người ủng hộ nhiều hơn người phản đối 18 điểm phần trăm".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): có 7 nguồn lắng nghe, 3 nguồn được phân tích thường xuyên (42,9%). Khảo sát sau tương tác nhận 91.200 phản hồi trên 800.000 vấn đề, tỷ lệ trả lời 11,4%. NPS: 42% ủng hộ, 34% trung lập, 24% phản đối, NPS = +18. CSAT 76%. Tỷ lệ giải quyết ngay lần đầu ở người trả lời là 74%, toàn bộ là 68%.

Người trả lời có trải nghiệm tốt hơn mặt bằng 6 điểm phần trăm về tỷ lệ giải quyết, nên CSAT 76% nhiều khả năng cao hơn thực tế. Bốn nguồn chưa được phân tích (ghi âm, chat, mạng xã hội, ghi chú tuyến đầu) là nơi khách nói tự nhiên nhất.

### Tham chiếu và bối cảnh Việt Nam

- 74% doanh nghiệp được khảo sát có đo trải nghiệm khách hàng nhưng phần lớn chỉ dừng ở chỉ số cảm nhận.[10]
- Một ngân hàng cho biết đã nhận hơn 20.000 ý kiến qua chương trình tiếng nói khách hàng trong năm 2025.[11]
- Chưa có số liệu công khai về tỷ lệ trả lời khảo sát sau tương tác tại Việt Nam.

### Bổ sung kỹ thuật 2027

Phân loại chủ đề và cảm xúc trên toàn bộ ghi âm, chat bằng mô hình ngôn ngữ thay vì chỉ đọc mẫu, rồi kiểm tra tay khoảng 400 mẫu để đo độ chính xác. Báo cáo NPS, CSAT kèm khoảng tin cậy và so sánh mẫu với toàn bộ.

### Hành động cải thiện chỉ số

1. Phân tích chủ đề từ cuộc gọi và chat trước khi mở thêm khảo sát.
2. Báo cáo CSAT kèm tỷ lệ trả lời và so sánh mẫu với toàn bộ.
3. Rút khảo sát còn 2 đến 3 câu, giới hạn tần suất gửi cho mỗi khách.
4. Lập một báo cáo tiếng nói khách hàng hợp nhất hằng tháng, có chủ sở hữu cho từng chủ đề.

## PT 08. Chuyển hiểu biết thành hành động (Converting Customer Insights into Action)

**Câu hỏi kinh doanh:** Bao nhiêu phản hồi của khách đi được tới thay đổi thật, và tắc ở bước nào?
**Ai dùng:** Ban điều hành, chủ sở hữu quy trình, trưởng nhóm trải nghiệm khách hàng.

### Mục tiêu phân tích

Đo bao nhiêu phản hồi của khách đi hết chặng từ ghi nhận tới thay đổi thực tế và báo lại cho khách, đồng thời tìm khâu bị tắc.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh sách phát hiện có thể hành động | Theo phát hiện, ngày ghi nhận | Báo cáo quản trị, CRM |
| Người phụ trách, hạn, trạng thái, ngày hoàn thành | Theo phát hiện | Hệ thống theo dõi công việc |
| Số lượt liên hệ cùng chủ đề trước và sau | Theo chủ đề, tuần | CRM, tổng đài |
| Lịch sử liên hệ lại với khách đã phản hồi | Theo khách | CRM |

### Cách tính

```
Tỷ lệ chuyển thành hành động (%) = Số phát hiện hoàn thành / Tổng số phát hiện ghi nhận × 100
Tỷ lệ báo lại khách (%) = Số phát hiện đã báo lại khách / Tổng số phát hiện ghi nhận × 100
Thời gian chu trình = Trung vị (Ngày hoàn thành − Ngày ghi nhận)
```

Dựng phễu năm bước: ghi nhận, phân loại, giao người phụ trách, hoàn thành, báo lại khách. Phân tích riêng vòng lặp trong (xử lý cho từng khách) và vòng lặp ngoài (sửa nguyên nhân hệ thống).

### Lưu ý khi phân tích

- **Nhiều phản hồi về cùng một gốc** bị đếm thành nhiều phát hiện; cần gộp trước khi đếm.
- **"Hoàn thành" có thể chỉ là đóng phiếu**, chưa sửa nguyên nhân; kiểm tra số lượt liên hệ cùng chủ đề có giảm không.
- **Thay đổi nhỏ** khó tách tác động khỏi biến động thông thường.

### Định dạng kết quả đầu ra

Biểu đồ phễu từ ghi nhận tới báo lại khách, kèm thời gian giữa các bước và bảng phát hiện quá hạn theo phòng ban.

Tiêu đề biểu đồ mẫu (số giả định): "Chỉ 10% phát hiện đi tới hoàn thành, mất nhiều nhất ở bước giao người phụ trách".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 1.860 phát hiện được ghi nhận; 1.240 đã phân loại (66,7%); 520 có người phụ trách (28,0%); 186 hoàn thành (10,0%); 74 đã báo lại khách (4,0%). Thời gian chu trình trung vị 118 ngày.

Nơi mất nhiều nhất là giữa phân loại và giao người phụ trách: 720 phát hiện dừng ở đây. Vấn đề nằm ở trách nhiệm, không ở thiếu dữ liệu. Chỉ 4% phát hiện được báo lại cho khách, nên phần lớn khách không biết góp ý của mình có tác dụng, và điều này làm giảm tỷ lệ trả lời khảo sát về sau.

### Tham chiếu và bối cảnh Việt Nam

- Dưới 5% doanh nghiệp được khảo sát đo được tác động của trải nghiệm khách hàng lên kết quả kinh doanh.[10]
- "Không thương lượng với người tiêu dùng" là hành vi bị phản ánh nhiều nhất năm 2025, chiếm 26,9% số vụ việc.[7] Nhận định của tác giả: đây là dấu hiệu vòng lặp trong chưa đóng ở nhiều doanh nghiệp.
- Chưa có số liệu công khai về tỷ lệ chuyển phản hồi thành hành động.

### Bổ sung kỹ thuật 2027

Tự động gộp các phản hồi trùng gốc bằng phân cụm ngữ nghĩa, rồi xếp ưu tiên theo số lượt liên hệ mà mỗi cụm gây ra. Dùng dự báo để hành động trước khi khách phàn nàn, ví dụ phát hiện lô hàng có tỷ lệ hỏi bảo hành tăng bất thường.

### Hành động cải thiện chỉ số

1. Quy định mỗi chủ đề phản hồi có một phòng ban chịu trách nhiệm mặc định.
2. Họp rà soát hai tuần một lần, chỉ bàn mục chưa có người nhận và mục quá hạn.
3. Tự động báo lại khách khi vấn đề họ nêu đã được sửa.
4. Công bố tỷ lệ chuyển thành hành động theo phòng ban hằng quý.

## PT 09. Bản đồ hành trình khách hàng (Journey Mapping)

**Câu hỏi kinh doanh:** Giai đoạn nào trong hành trình vừa quan trọng với khách vừa đang làm khách thất vọng nhất?
**Ai dùng:** Sản phẩm, vận hành, chăm sóc khách hàng.

### Mục tiêu phân tích

Kiểm tra bản đồ hành trình có đầy đủ, đúng với trải nghiệm thật và có dữ liệu khách hàng đi kèm hay không, từ đó chọn giai đoạn cần ưu tiên cải thiện.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Bản đồ hành trình hiện có, ngày cập nhật | Theo hành trình | Tài liệu sản phẩm |
| Điểm chạm thực tế | Theo phiên, đơn, lượt | Web, ứng dụng, CRM, tổng đài |
| Điểm hài lòng và mức quan trọng theo giai đoạn | Theo giai đoạn | Khảo sát khách hàng |
| Lý do liên hệ gắn với giai đoạn | Theo lượt | CRM |

### Cách tính

```
Độ phủ bản đồ (%) = Số điểm chạm có trên bản đồ / Số điểm chạm thực tế × 100
Điểm ưu tiên = Mức quan trọng (1-5) × (100 − Điểm hài lòng)
```

Điểm ưu tiên là một cách xếp hạng kinh nghiệm, không phải chuẩn ngành. Chọn một phân khúc và một mục tiêu cụ thể của khách cho mỗi bản đồ, dùng nhật ký hệ thống để liệt kê điểm chạm thật, rồi xác nhận bản đồ với 8 đến 10 khách hàng thật trước khi dùng để quyết định.

### Lưu ý khi phân tích

- **Bản đồ vẽ trong phòng họp** thường mô tả quy trình nội bộ, không phải hành trình của khách.
- **Khách đi nhiều đường**; một bản đồ duy nhất dễ đơn giản hóa quá mức.
- **Mức quan trọng khách tự khai** có thể khác mức ảnh hưởng thật tới việc mua lại.

### Định dạng kết quả đầu ra

Thanh ngang xếp hạng điểm ưu tiên theo giai đoạn, kèm bản đồ hành trình có đường cảm xúc và danh sách điểm chạm bị bỏ sót.

Tiêu đề biểu đồ mẫu (số giả định): "Đổi trả, hoàn tiền có điểm ưu tiên cao nhất, bỏ xa giao hàng".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định):

| Giai đoạn | Hài lòng | Quan trọng | Điểm ưu tiên |
|---|---|---|---|
| Đổi trả, hoàn tiền | 49 | 5 | 255 |
| Giao hàng | 71 | 5 | 145 |
| Hỗ trợ | 68 | 4 | 128 |
| Sử dụng | 77 | 4 | 92 |
| Thanh toán | 79 | 4 | 84 |
| Mua lại | 74 | 3 | 78 |
| Tìm hiểu | 82 | 3 | 54 |
| Đặt hàng | 85 | 3 | 45 |

Đổi trả, hoàn tiền có điểm ưu tiên 255, cao hơn 76% so với giai đoạn đứng thứ hai là giao hàng. Có 42 điểm chạm thực tế nhưng chỉ 27 có trên bản đồ (64,3%); điểm chạm không được vẽ ra thì thường cũng không có người chịu trách nhiệm.

### Tham chiếu và bối cảnh Việt Nam

- Thương mại điện tử chiếm 21,3% số vụ việc người tiêu dùng phản ánh năm 2025; bưu chính, vận tải hàng hóa chiếm 3,9%.[7]
- 15 trên 18 ngành cho biết thời gian chờ lâu là vấn đề ảnh hưởng đáng kể tới trải nghiệm.[11]
- Chưa có số liệu công khai về mức hài lòng theo giai đoạn hành trình của khách mua sắm trực tuyến tại Việt Nam.

### Bổ sung kỹ thuật 2027

Gắn tự động dữ liệu lý do liên hệ và điểm hài lòng vào từng giai đoạn để bản đồ tự cập nhật hằng tuần. Dùng phân tích chuỗi sự kiện để tìm các đường đi thật của khách, kể cả đường đi kết thúc bằng một cuộc gọi tới tổng đài.

### Hành động cải thiện chỉ số

1. Làm lại bản đồ đổi trả, hoàn tiền trước, có sự tham gia của chăm sóc khách hàng, kho và kế toán.
2. Bổ sung 15 điểm chạm còn thiếu và gán chủ sở hữu.
3. Gắn dữ liệu lý do liên hệ tự động vào bản đồ.
4. Đặt lịch rà soát bản đồ mỗi 6 tháng.
