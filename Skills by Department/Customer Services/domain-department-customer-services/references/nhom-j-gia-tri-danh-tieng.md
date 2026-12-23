Số trong mục "Ví dụ minh họa" là **số giả định**, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Giá trị, danh tiếng và công bằng dịch vụ: dòng 15-18
- Cây chỉ số nhóm J: Giá trị, danh tiếng và công bằng dịch vụ: dòng 19-38
- PT 44. Giữ chân khách và doanh thu từ dịch vụ (Retention and Service-Driven Revenue): dòng 39-101
- PT 45. Bồi hoàn và lạm dụng chính sách (Compensation, Refund Leakage and Policy Abuse): dòng 102-171
- PT 46. Đánh giá công khai và danh tiếng (Public Reviews and Reputation): dòng 172-234
- PT 47. Tiếp cận dịch vụ của khách dễ bị tổn thương (Accessibility and Vulnerable Customers): dòng 235-298

# Phần 11. Nhóm J: Giá trị, danh tiếng và công bằng dịch vụ

**Câu hỏi của nhóm:** Chăm sóc khách hàng đang tạo ra giá trị ròng bao nhiêu, và có nhóm khách nào bị bỏ lại phía sau không?

## Tổng quan nhóm Giá trị, danh tiếng và công bằng dịch vụ

Bốn phân tích trong nhóm này nhìn chăm sóc khách hàng từ phía ban điều hành: dịch vụ giữ lại và bán thêm được bao nhiêu, tiền bồi hoàn đi đâu, khách nói gì ở nơi công khai, và nhóm khách cần hỗ trợ đặc biệt có được phục vụ như mọi người không. Nhóm này do MDA bổ sung.

## Cây chỉ số nhóm J: Giá trị, danh tiếng và công bằng dịch vụ

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- Giá trị ròng [từ dịch vụ]
  - Giá trị tạo thêm
    - Lợi nhuận giữ lại [PT 44]
    - (+) Lợi nhuận bán thêm [PT 44]
  - (−) Chi phí bỏ ra
    - Ưu đãi, công liên hệ [PT 44]
    - (+) Bồi hoàn ròng [PT 45]

Yếu tố bao quanh: Danh tiếng công khai [PT 46]; Tiếp cận công bằng [PT 47].

### Đọc cây chỉ số này thế nào

Gốc của cây là **giá trị ròng từ hoạt động giữ chân, bán thêm và bồi hoàn**. Nó bằng **giá trị tạo thêm trừ chi phí bỏ ra**. Giá trị tạo thêm gồm lợi nhuận gộp từ khách được giữ lại và từ đơn bán thêm (PT 44). Chi phí bỏ ra gồm ưu đãi cùng công liên hệ (PT 44) và bồi hoàn sau khi trừ phần thu hồi được từ đối tác gây lỗi (PT 45). Hai yếu tố bao quanh là danh tiếng công khai (PT 46) và mức tiếp cận công bằng (PT 47): chúng khó quy ngay ra tiền nhưng ảnh hưởng tới khách mới và tới nghĩa vụ pháp lý của doanh nghiệp.

**Ví dụ truy vết (minh họa).** Công ty Bán lẻ Minh Họa tạo thêm khoảng 2,16 tỷ đồng lợi nhuận gộp nhờ giữ chân và bán thêm. Chi phí gồm 1,10 tỷ đồng ưu đãi và công liên hệ, cùng 3,29 tỷ đồng bồi hoàn ròng (3,60 tỷ trừ 0,31 tỷ thu hồi được). Giá trị ròng vì vậy âm khoảng 2,23 tỷ đồng. Đi xuống cây, chương trình giữ chân có lãi; khoản kéo cả nhóm xuống là bồi hoàn, và 61% nguyên nhân khiếu nại đến từ giao hàng cùng hoàn tiền chậm (PT 33). Kết luận: thu hồi chi phí từ đối tác vận chuyển và sửa lỗi giao hàng quan trọng hơn mở thêm chiến dịch bán thêm.

## PT 44. Giữ chân khách và doanh thu từ dịch vụ (Retention and Service-Driven Revenue)

**Câu hỏi kinh doanh:** Bộ phận chăm sóc khách hàng thật sự giữ lại và bán thêm được bao nhiêu, sau khi trừ nhóm đối chứng?
**Ai dùng:** Ban điều hành, giám đốc tài chính, marketing.

### Mục tiêu phân tích

Đo phần lợi nhuận mà bộ phận chăm sóc khách hàng thật sự tạo thêm qua việc giữ khách sắp rời bỏ và gợi ý mua thêm đúng nhu cầu, sau khi trừ chi phí và phần khách vẫn sẽ mua dù không được liên hệ.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh sách khách có nguy cơ rời bỏ, lý do được chọn | Theo khách | CRM |
| Nhóm được liên hệ và nhóm đối chứng | Theo khách | CRM, marketing |
| Đơn hàng, lợi nhuận gộp trong 6 tháng sau | Theo khách | Đơn hàng, kế toán |
| Lượt có gợi ý mua thêm và mức hài lòng của lượt đó | Theo lượt | CRM, khảo sát sau tương tác |

### Cách tính

```
Khách giữ thêm được = (Tỷ lệ rời bỏ nhóm đối chứng − Tỷ lệ rời bỏ nhóm được liên hệ) × Số khách được liên hệ
Lợi nhuận bán thêm = Số đơn từ gợi ý × Tỷ lệ tăng thêm thật × Giá trị đơn × Biên lợi nhuận gộp
Giá trị ròng = Lợi nhuận giữ lại + Lợi nhuận bán thêm − Ưu đãi − Chi phí liên hệ
```

Luôn giữ một nhóm đối chứng không được liên hệ, chọn ngẫu nhiên từ cùng danh sách. Tỷ lệ tăng thêm thật là phần đơn hàng sẽ không xảy ra nếu không có gợi ý. Dấu hiệu rời bỏ sớm thường dùng gồm có vấn đề chưa xong, giảm tần suất mua và điểm hài lòng thấp.

### Lưu ý khi phân tích

- **Không có nhóm đối chứng** thì mọi khách ở lại đều bị tính là công của chương trình.
- **Gợi ý mua thêm khi vấn đề chưa xong** làm khách khó chịu; chỉ thực hiện sau khi đã giải quyết.
- **Ưu đãi giữ chân** có thể dạy khách dọa rời đi để được giảm giá.

### Định dạng kết quả đầu ra

Biểu đồ thác nước từ lợi nhuận giữ lại, cộng lợi nhuận bán thêm, trừ ưu đãi và chi phí liên hệ, tới giá trị ròng, kèm bảng kết quả nhóm được liên hệ và nhóm đối chứng.

Tiêu đề biểu đồ mẫu (số giả định): "Sau khi trừ chi phí, hoạt động giữ chân và bán thêm còn lãi 1,06 tỷ đồng".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 30.000 khách có nguy cơ rời bỏ, 25.000 khách được gọi và 5.000 khách làm đối chứng. Tỷ lệ rời bỏ sau 6 tháng là 35% ở nhóm được gọi và 42% ở nhóm đối chứng, nên giữ thêm được 1.750 khách. Nhân doanh thu 3 triệu đồng và biên gộp 30%, lợi nhuận giữ lại khoảng 1,58 tỷ đồng. Trong 120.000 lượt có gợi ý mua thêm, 4,5% mua, tức 5.400 đơn giá trị 600.000 đồng; với tỷ lệ tăng thêm thật giả định 60%, lợi nhuận bán thêm khoảng 0,58 tỷ đồng. Trừ ưu đãi 0,50 tỷ và chi phí gọi 0,60 tỷ, giá trị ròng khoảng 1,06 tỷ đồng.

Nếu không có nhóm đối chứng, báo cáo sẽ ghi 65% trong 25.000 khách ở lại, tức 16.250 khách, là thành tích của chương trình, gấp hơn 9 lần con số thật. Mức hài lòng của lượt có gợi ý là 74%, thấp hơn 2 điểm so với mặt bằng 76%, nên cần theo dõi khi mở rộng.

### Tham chiếu và bối cảnh Việt Nam

- Trong khảo sát State of Service ấn bản thứ 6 của Salesforce (hơn 5.500 người làm dịch vụ, thu thập từ tháng 12/2023 tới tháng 1/2024), 85% người ra quyết định cho biết bộ phận dịch vụ được kỳ vọng đóng góp phần doanh thu lớn hơn, và tỷ lệ tổ chức theo dõi doanh thu do dịch vụ tạo ra tăng từ 51% năm 2018 lên 91%.[52]
- Tỷ lệ khách hàng trung thành trong khảo sát năm 2025 tại Việt Nam chỉ khoảng 20%.[10]
- Chưa có số liệu công khai về doanh thu do bộ phận chăm sóc khách hàng tạo ra tại doanh nghiệp Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng mô hình ước tính mức tăng thêm (uplift modeling) để chọn khách sẽ thay đổi quyết định nhờ được liên hệ, thay vì chọn khách có nguy cơ rời bỏ cao nhất. Tính giá trị vòng đời khách theo từng đợt khách mới để biết nên chi tối đa bao nhiêu cho việc giữ một khách.

### Hành động cải thiện chỉ số

1. Giữ nhóm đối chứng 10-20% trong mọi chương trình giữ chân.
2. Liên hệ khách có vấn đề chưa xong trước, xử lý xong rồi mới nói tới ưu đãi.
3. Chỉ gợi ý mua thêm khi vấn đề đã được giải quyết và sản phẩm liên quan tới nhu cầu vừa nêu.
4. Báo cáo giá trị ròng hằng quý cùng tài chính, không báo cáo số khách "giữ được" chưa trừ đối chứng.

## PT 45. Bồi hoàn và lạm dụng chính sách (Compensation, Refund Leakage and Policy Abuse)

**Câu hỏi kinh doanh:** Tiền bồi hoàn đi vào đâu, đòi lại được bao nhiêu, và có tập trung bất thường không?
**Ai dùng:** Tài chính, kiểm soát nội bộ, giám đốc chăm sóc khách hàng.

### Mục tiêu phân tích

Xác định tiền bồi thường, hoàn tiền thiện chí đi vào nguyên nhân nào, phần nào đòi lại được từ bên gây lỗi, và mức tập trung bất thường ở một nhóm nhỏ khách hoặc nhân viên.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Khoản bồi hoàn: giá trị, lý do, người duyệt | Theo khoản | Kế toán, CRM |
| Khiếu nại gắn với khoản bồi hoàn | Theo vụ việc | CRM |
| Khoản đòi lại từ đối tác vận chuyển, nhà cung cấp | Theo vụ việc | Kế toán |
| Lịch sử yêu cầu của cùng khách, địa chỉ, tài khoản nhận tiền | Theo khách | CRM, đơn hàng |

### Cách tính

```
Bồi hoàn trên doanh thu (%) = Tổng tiền bồi hoàn / Doanh thu × 100
Tỷ lệ thu hồi (%) = Tiền đòi lại được từ bên gây lỗi / Tiền bồi hoàn thuộc trách nhiệm bên đó × 100
Mức tập trung (%) = Tiền bồi hoàn của nhóm khách nhiều khoản nhất / Tổng tiền bồi hoàn × 100
```

Phân loại mỗi khoản theo bên gây lỗi: doanh nghiệp, đối tác vận chuyển, nhà cung cấp, khách. Xếp khách theo số lần được bồi hoàn, sau đó đọc hồ sơ của nhóm cao nhất trước khi kết luận là lạm dụng.

### Lưu ý khi phân tích

- **Khách được bồi hoàn nhiều lần** có thể là nạn nhân của một lỗi lặp lại, ví dụ khu vực giao hàng luôn trễ.
- **Siết chính sách vì một nhóm nhỏ** làm khổ số đông khách trung thực.
- **Mã lý do "thiện chí"** thường là nơi giấu các lỗi chưa được phân loại.

### Định dạng kết quả đầu ra

Cột nhóm so tỷ trọng khách và tỷ trọng tiền bồi hoàn theo số lần được bồi hoàn, kèm bảng bồi hoàn theo bên gây lỗi và tỷ lệ thu hồi.

Tiêu đề biểu đồ mẫu (số giả định): "1% khách khiếu nại nhận 10% số tiền bồi hoàn".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 3,60 tỷ đồng bồi hoàn cho 48.000 khiếu nại, bằng 0,29% doanh thu.

| Nhóm khách khiếu nại | Số khách | Tỷ trọng khách | Tiền bồi hoàn (tỷ đồng) | Tỷ trọng tiền |
|---|---|---|---|---|
| 1-2 lần trong năm | 31.960 | 94% | 2,66 | 74% |
| 3-9 lần | 1.700 | 5% | 0,58 | 16% |
| Từ 10 lần | 340 | 1% | 0,36 | 10% |
| **Tổng** | **34.000** | **100%** | **3,60** | **100%** |

1% khách nhận 10% số tiền. Khi đọc tay 100 hồ sơ của nhóm này, 38 trường hợp có dấu hiệu lạm dụng, còn 62 trường hợp là lỗi thật lặp lại, phần lớn ở cùng vài tuyến giao hàng. Chặn cả nhóm sẽ phạt nhầm gần hai phần ba. Phần bồi hoàn do giao hàng khoảng 1,22 tỷ đồng nhưng chỉ đòi lại được 0,31 tỷ từ đối tác vận chuyển (25%): đây là khoản tiền lớn hơn và dễ lấy lại hơn so với việc truy tìm khách lạm dụng.

### Tham chiếu và bối cảnh Việt Nam

- Không đền bù, trả lại tiền hoặc đổi sản phẩm chiếm 14,8% số vụ việc người tiêu dùng phản ánh năm 2025,[7] nên mọi quy tắc chặn yêu cầu cần có người xem xét lại.
- Năm 2025 cả nước có khoảng 760 doanh nghiệp bưu chính;[20] điều khoản bồi thường khác nhau giữa các đối tác, cần được ghi vào hệ thống để tính tỷ lệ thu hồi.
- Chưa có số liệu công khai về tỷ lệ bồi hoàn trên doanh thu của nhà bán lẻ Việt Nam.

### Bổ sung kỹ thuật 2027

Phân tích mạng lưới liên kết giữa số điện thoại, địa chỉ và tài khoản nhận tiền để tìm nhóm tài khoản hoạt động cùng nhau. Kết quả của mô hình chỉ dùng để chọn hồ sơ cần xem, còn quyết định từ chối phải do người xem xét.

### Hành động cải thiện chỉ số

1. Ghi bên gây lỗi cho mọi khoản bồi hoàn và lập hồ sơ đòi lại đối tác hằng tháng.
2. Xem tay nhóm được bồi hoàn từ 10 lần, tách lỗi lặp lại khỏi lạm dụng.
3. Thay mã "thiện chí" bằng danh mục lý do cụ thể.
4. Đối chiếu bồi hoàn với hạn mức tự quyết của tuyến đầu (PT 22) mỗi quý.

## PT 46. Đánh giá công khai và danh tiếng (Public Reviews and Reputation)

**Câu hỏi kinh doanh:** Khách nói gì ở nơi công khai, và bao nhiêu đánh giá thấp đã có dấu hiệu báo trước?
**Ai dùng:** Marketing, sản phẩm, chăm sóc khách hàng.

### Mục tiêu phân tích

Đo khách nói gì về dịch vụ ở nơi công khai như sàn thương mại điện tử, bản đồ, mạng xã hội; doanh nghiệp phản hồi nhanh tới đâu; và bao nhiêu đánh giá thấp đã có thể ngăn được từ kênh hỗ trợ.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Đánh giá: số sao, nội dung, ngày, sản phẩm | Theo đánh giá | Đánh giá công khai |
| Phản hồi của doanh nghiệp và thời điểm | Theo đánh giá | Đánh giá công khai |
| Mã đơn gắn với đánh giá, lịch sử liên hệ | Theo đơn | Đơn hàng, CRM |
| Bài đăng và bình luận nhắc tới thương hiệu | Theo bài | Mạng xã hội |

### Cách tính

```
Tỷ lệ đánh giá thấp (%) = Số đánh giá 1-2 sao / Tổng số đánh giá × 100
Tỷ lệ phản hồi trong 24 giờ (%) = Số đánh giá thấp được phản hồi trong 24 giờ / Tổng số đánh giá thấp × 100
Tỷ lệ có dấu hiệu báo trước (%) = Số đánh giá thấp mà khách đã liên hệ trước đó / Số đánh giá thấp nối được mã đơn × 100
```

Phân loại nội dung theo cùng danh mục chủ đề với PT 28 để so được hai nguồn. Đọc cả số lượng, xu hướng và chủ đề, vì điểm sao trung bình thay đổi rất chậm khi đã có nhiều đánh giá.

### Lưu ý khi phân tích

- **Người viết đánh giá không đại diện cho toàn bộ khách**, và mỗi nền tảng có mặt bằng điểm khác nhau.
- **Đánh giá giả hoặc bị thao túng** cần được tách riêng; không mua đánh giá tốt.
- **Phản hồi công khai không được lộ thông tin đơn hàng** hay dữ liệu cá nhân của khách.

### Định dạng kết quả đầu ra

Thanh xếp chồng cơ cấu số sao theo nền tảng, kèm bảng chủ đề của đánh giá thấp và tỷ lệ phản hồi trong 24 giờ.

Tiêu đề biểu đồ mẫu (số giả định): "Bản đồ và mạng xã hội có tỷ lệ đánh giá thấp cao nhất".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 84.000 đánh giá trong năm, bằng 4% số đơn. Sàn thương mại điện tử có 61.000 đánh giá với 9% ở mức 1-2 sao; website và ứng dụng có 17.000 đánh giá với 6%; bản đồ và mạng xã hội có 6.000 đánh giá với 31%. Tổng cộng 8.370 đánh giá thấp (10,0%), 46% được phản hồi trong 24 giờ. 52% số đánh giá thấp nối được mã đơn, và trong số đó 37% là khách đã liên hệ trước mà vấn đề chưa xong.

Bản đồ và mạng xã hội có tỷ lệ đánh giá thấp cao nhất vì người ta thường tới đó để phàn nàn, nhưng về số lượng, sàn thương mại điện tử có 5.490 đánh giá thấp, gần gấp ba. Con số đáng hành động nhất là 37%: những khách này đã cho doanh nghiệp một cơ hội sửa trước khi viết công khai. Khách được phản hồi trong 24 giờ sửa lại đánh giá ở 14% trường hợp, so với 4% khi phản hồi muộn hơn; đây là tương quan, chưa phải bằng chứng nhân quả.

### Tham chiếu và bối cảnh Việt Nam

- Theo báo cáo Global Insights 2025 của DoubleVerify, 48% người tiêu dùng Việt Nam được khảo sát tìm đọc đánh giá trực tuyến trước khi mua.[53]
- Quảng cáo gây nhầm lẫn chiếm 5,8% và cung cấp thông tin không đầy đủ chiếm 9,2% số vụ việc người tiêu dùng phản ánh năm 2025,[7] hai chủ đề cũng hay xuất hiện trong đánh giá công khai.
- Chưa có số liệu công khai về tỷ lệ phản hồi đánh giá thấp của nhà bán lẻ Việt Nam.

### Bổ sung kỹ thuật 2027

Theo dõi câu trả lời của các trợ lý AI khi người dùng hỏi về thương hiệu, vì các trợ lý này tổng hợp từ đánh giá và bài viết công khai. Dùng mô hình ngôn ngữ gắn chủ đề cho đánh giá, sau đó kiểm tra tay một mẫu để tránh hiểu sai câu mỉa mai.

### Hành động cải thiện chỉ số

1. Tự động tạo yêu cầu hỗ trợ cho mọi đánh giá 1-2 sao, phản hồi trong 24 giờ.
2. Mời khách sang kênh riêng để xử lý, rồi quay lại cập nhật kết quả công khai.
3. Đưa nhóm khách có vấn đề quá hạn vào danh sách gọi chủ động trước khi họ viết đánh giá.
4. Gửi chủ đề đánh giá thấp theo sản phẩm cho đội sản phẩm và nhà cung cấp mỗi tháng.

## PT 47. Tiếp cận dịch vụ của khách dễ bị tổn thương (Accessibility and Vulnerable Customers)

**Câu hỏi kinh doanh:** Khách cao tuổi, khuyết tật và các nhóm cần hỗ trợ có nhận được kết quả như khách khác không?
**Ai dùng:** Pháp chế, sản phẩm số, giám đốc chăm sóc khách hàng.

### Mục tiêu phân tích

Kiểm tra khách cao tuổi, khách khuyết tật và các nhóm cần hỗ trợ đặc biệt có tiếp cận được dịch vụ và nhận kết quả tương đương khách khác hay không, đồng thời đo mức tuân thủ nghĩa vụ ưu tiên theo luật.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Nhu cầu hỗ trợ do khách tự khai và đồng ý lưu | Theo khách | CRM |
| Kết quả giải quyết, thời gian chờ, số lần chuyển máy | Theo lượt | CRM, tổng đài |
| Mức hài lòng, mức dễ dàng | Theo phản hồi | Khảo sát sau tương tác |
| Kiểm thử khả năng tiếp cận của web, ứng dụng | Theo tác vụ | Tài liệu sản phẩm |
| Chính sách đã công khai, hồ sơ đào tạo nhân viên | Theo phiên bản | Tài liệu chính sách, đào tạo |

### Cách tính

```
Khoảng cách kết quả = Chỉ số của nhóm cần hỗ trợ − Chỉ số của toàn bộ khách
Tỷ lệ được ưu tiên (%) = Số yêu cầu của nhóm được tiếp nhận ưu tiên / Tổng số yêu cầu của nhóm × 100
Tỷ lệ tác vụ đạt kiểm thử tiếp cận (%) = Số tác vụ hoàn thành được bằng công cụ hỗ trợ / Tổng số tác vụ kiểm thử × 100
```

Chỉ dùng thông tin khách tự khai. Tính cùng bộ chỉ số cho nhóm cần hỗ trợ và cho toàn bộ khách, rồi đọc khoảng cách theo từng bước của hành trình: tìm được kênh, gặp được người, xong việc.

### Lưu ý khi phân tích

- **Không suy đoán tình trạng sức khỏe hay hoàn cảnh** từ giọng nói hoặc hành vi; một phần dữ liệu này là dữ liệu nhạy cảm (PT 38).
- **Khách không dùng được kênh số** sẽ không xuất hiện trong dữ liệu kênh số.
- **Nhóm nhỏ** nên khoảng tin cậy rộng; báo cáo kèm cỡ mẫu.

### Định dạng kết quả đầu ra

Biểu đồ quả tạ so nhóm cần hỗ trợ với toàn bộ khách trên bốn chỉ số, kèm bảng nghĩa vụ theo luật và tình trạng thực hiện.

Tiêu đề biểu đồ mẫu (số giả định): "Nhóm cần hỗ trợ kém nhất ở tự phục vụ và ở bước gặp nhân viên".

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 21.000 khách (5%) đã khai nhu cầu hỗ trợ, phần lớn là người cao tuổi. Tỷ lệ hoàn thành tự phục vụ danh nghĩa của nhóm là 38% so với 62% của toàn bộ khách; tỷ lệ gặp được nhân viên khi yêu cầu là 64% so với 81%; giải quyết ngay lần đầu 59% so với 68%; mức hài lòng 69% so với 76%. 52% yêu cầu của nhóm được tiếp nhận ưu tiên.

Khoảng cách lớn nhất nằm ở tự phục vụ (24 điểm) và ở bước gặp được nhân viên (17 điểm). Nói cách khác, khi doanh nghiệp đẩy khách sang kênh số, nhóm này vừa khó tự làm vừa khó tìm người giúp. Chỉ 52% yêu cầu được ưu tiên, trong khi luật yêu cầu ưu tiên tiếp nhận, nên đây là rủi ro tuân thủ cần xử lý trước.

### Tham chiếu và bối cảnh Việt Nam

- Luật Bảo vệ quyền lợi người tiêu dùng 2023 nêu bảy nhóm dễ bị tổn thương, gồm người cao tuổi, người khuyết tật, trẻ em, người dân tộc thiểu số và người ở vùng khó khăn, phụ nữ mang thai hoặc nuôi con dưới 36 tháng tuổi, người bệnh hiểm nghèo và thành viên hộ nghèo.[54]
- Doanh nghiệp phải ưu tiên tiếp nhận, xử lý yêu cầu của các nhóm này và không chuyển sang bên thứ ba, trừ khi bên đó có nghĩa vụ liên quan. Doanh nghiệp cũng phải có quy trình phù hợp với từng nhóm, đào tạo nhân viên và công khai chính sách; nghĩa vụ công khai có ngoại lệ cho doanh nghiệp nhỏ và siêu nhỏ.[54]
- Chưa có số liệu công khai về khoảng cách chất lượng dịch vụ giữa nhóm dễ bị tổn thương và khách khác tại Việt Nam.

### Bổ sung kỹ thuật 2027

Kiểm tra AI agent với giọng địa phương, giọng người cao tuổi và câu hỏi không dấu, rồi so tỷ lệ giải quyết giữa các nhóm. Đặt quy tắc chuyển thẳng sang nhân viên khi khách đã khai cần hỗ trợ, không bắt khách đi hết các bước tự động.

### Hành động cải thiện chỉ số

1. Cho khách tự khai nhu cầu hỗ trợ một lần, có đồng ý lưu, và hiển thị cho nhân viên ở mọi kênh.
2. Lập đường ưu tiên và lối gặp nhân viên trực tiếp cho nhóm này.
3. Kiểm thử mỗi quý năm tác vụ dùng nhiều nhất trên web và ứng dụng với người dùng thật thuộc nhóm.
4. Công khai chính sách, đào tạo nhân viên và rà soát khoảng cách kết quả mỗi quý.
