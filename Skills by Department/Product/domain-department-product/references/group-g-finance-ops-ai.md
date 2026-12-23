# Nhóm G. Tài chính, vận hành và AI

**Câu hỏi cốt lõi:** Sản phẩm có đáng tiền đã bỏ ra, chạy ổn định và dùng AI, dữ liệu một cách có trách nhiệm không?

Năm phân tích trong nhóm này trả lời câu hỏi mà ban điều hành hỏi nhiều nhất: khoản đầu tư có đáng không, sản phẩm có chạy ổn định không, đội có đủ năng lực và quyền tự quyết không, tính năng AI có trả lời đúng với chi phí chấp nhận được không, và dữ liệu người dùng có được quản trị đúng luật không. Nhóm này do MDA bổ sung vào khung 22 phân tích gốc.

**Trong file này** (đọc riêng một mục: `awk '/^## PT 28\./{f=1;print;next} /^## /{f=0} f' FILE`)

- PT 28. Đề xuất đầu tư và hiệu quả tài chính (Business Case and Financial Return Analysis)
- PT 29. Chất lượng và độ tin cậy của sản phẩm (Quality and Reliability Analysis)
- PT 30. Mô hình vận hành và năng lực đội sản phẩm (Product Operating Model and Team Capability Analysis)
- PT 31. Sản phẩm AI và đánh giá chất lượng (AI Product and Evaluation Analysis)
- PT 32. Quản trị dữ liệu sản phẩm và quyền riêng tư (Product Data Governance and Privacy Analysis)

## Cây chỉ số nhóm G

```
Lợi ích ròng (của sản phẩm, PT 28)
├─ [ ] Giá trị tạo ra
│  ├─ [ ] Số tác vụ thực hiện (PT 26, 27)
│  ├─ [×] Tỷ lệ thành công (PT 29, 31)
│  └─ [×] Giá trị mỗi tác vụ (PT 28)
└─ [−] Chi phí toàn phần
   ├─ [ ] Chi phí đội (PT 30)
   ├─ [+] Vận hành, mô hình AI (PT 29, 31)
   └─ [+] Sự cố, tuân thủ (PT 29, 32)
```

Yếu tố bao quanh, không nằm trong công thức: Độ tin cậy (PT 29); Năng lực đội (PT 30); Dữ liệu và quyền riêng tư (PT 32).

Gốc của cây là **lợi ích ròng của sản phẩm** trong một năm, bằng **giá trị tạo ra trừ chi phí toàn phần**. Giá trị tạo ra bằng số tác vụ người dùng thực hiện × tỷ lệ thành công × giá trị mỗi tác vụ thành công; tỷ lệ thành công phụ thuộc độ tin cậy (PT 29) và chất lượng AI (PT 31). Chi phí gồm chi phí đội (PT 30), chi phí vận hành gồm cả mô hình AI và người hỗ trợ (PT 29, 31), và chi phí khắc phục sự cố, tuân thủ (PT 29, 32). Cây này trừ cả chi phí đội, nên kết quả thấp hơn lợi nhuận đóng góp ở PT 16.

**Ví dụ truy vết (minh họa).** Trợ lý AI của Minh Họa xử lý 2,4 triệu câu hỏi mỗi năm, mỗi câu trả lời thành công có giá trị ước tính 3.500 đồng. Trước cải tiến, tỷ lệ thành công 62% tạo ra 5,21 tỷ đồng; chi phí vận hành 6,96 tỷ, khắc phục sự cố 0,60 tỷ và chi phí đội 3,60 tỷ, nên lợi ích ròng là âm 5,95 tỷ. Sau cải tiến, tỷ lệ thành công 78% tạo ra 6,55 tỷ; chi phí vận hành còn 5,04 tỷ vì ít câu phải chuyển cho người, khắc phục 0,31 tỷ, đội giữ nguyên, lợi ích ròng là âm 2,40 tỷ. Trong 3,55 tỷ cải thiện, 1,92 tỷ đến từ vận hành, 1,34 tỷ từ giá trị tạo ra và 0,29 tỷ từ sự cố. Kết luận: chất lượng tốt hơn giúp giảm chi phí nhiều hơn là tăng giá trị, nhưng sản phẩm vẫn cần khoảng ba lần lượng câu hỏi hiện tại để bù được chi phí đội.

## PT 28. Đề xuất đầu tư và hiệu quả tài chính (Business Case and Financial Return Analysis)

### Mục tiêu phân tích

Kiểm tra một đề xuất sản phẩm có đáng đầu tư không trước khi chi tiền: lợi ích, chi phí toàn phần, thời điểm dòng tiền và mức rủi ro. Bản đề xuất này cũng là mốc để PT 05 đối chiếu sau ra mắt, nên giả định phải được viết ra rõ ràng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lợi ích ước tính và giả định đi kèm | Theo sáng kiến, năm | Tài liệu đề xuất |
| Chi phí phát triển, nhân sự, hạ tầng | Theo sáng kiến, tháng | Kế toán, ngân sách |
| Chi phí vận hành sau ra mắt | Theo sản phẩm, năm | Kế toán, giám sát dịch vụ đám mây |
| Kết quả các lần ra mắt tương tự | Theo lần ra mắt | Phân tích sản phẩm, kho dữ liệu |
| Lãi suất chiết khấu, ngưỡng đầu tư | Theo năm | Tài chính, ban điều hành |

### Cách tính

- `Giá trị hiện tại ròng, NPV (Net Present Value) = Tổng của [Dòng tiền ròng năm t / (1 + r)^t] − Vốn đầu tư ban đầu`
- `Tỷ suất hoàn vốn, ROI (Return on Investment), % = (Tổng lợi ích ròng − Vốn đầu tư) / Vốn đầu tư × 100`
- `Thời gian hoàn vốn = Thời điểm dòng tiền ròng cộng dồn bằng vốn đầu tư`
- `Mức hòa vốn của giả định = Giá trị của giả định làm cho NPV bằng 0`

Trong công thức NPV, r là lãi suất chiết khấu mỗi năm và t là số năm kể từ khi đầu tư. Lập ba kịch bản, rồi thay đổi từng giả định để xem NPV đổi bao nhiêu. Giả định làm NPV đổi dấu là giả định phải kiểm chứng trước khi duyệt toàn bộ ngân sách.

### Lưu ý khi phân tích

- **Chỉ tính phần tăng thêm**: doanh thu lấy từ sản phẩm khác của chính mình phải được trừ ra.
- **Chi phí đã chi rồi** không được đưa vào quyết định làm tiếp hay dừng.
- **Chi phí vận hành, hỗ trợ và tuân thủ** thường bị bỏ quên; tính cho cả vòng đời, không chỉ lúc phát triển.
- **ROI không phản ánh thời gian**: hai dự án cùng ROI có thể khác xa nhau về NPV.

### Định dạng kết quả đầu ra

Biểu đồ quả tạ thể hiện NPV thấp nhất và cao nhất khi từng giả định thay đổi, xếp theo mức ảnh hưởng, có đường NPV bằng 0. Kèm bảng dòng tiền theo năm và danh sách giả định có người chịu trách nhiệm.

### Cách diễn giải kết quả

**Ví dụ minh họa** (đề xuất tính năng hóa đơn điện tử của Minh Họa, số giả định): vốn đầu tư 3,0 tỷ đồng, dòng tiền ròng ba năm lần lượt 0,9, 1,8 và 2,4 tỷ, lãi suất chiết khấu 15%. NPV là 0,72 tỷ đồng, ROI 70%, thời gian hoàn vốn khoảng 2,1 năm. Khi lợi ích thấp hơn 20%, NPV về âm 0,02 tỷ; khi vốn đầu tư tăng 20%, NPV còn 0,12 tỷ; khi ra mắt chậm sáu tháng, NPV còn 0,47 tỷ.

Đề xuất có lãi nhưng biên an toàn mỏng: chỉ cần lợi ích hụt khoảng một phần năm là hòa vốn, trong khi các lần ra mắt trước đạt bình quân 66% lợi ích cam kết (PT 05). Áp mức 66% này vào, NPV sẽ âm. Cách xử lý hợp lý là duyệt một phần nhỏ ngân sách để kiểm chứng giả định lợi ích với nhóm chuỗi cửa hàng, nơi nhu cầu đã có bằng chứng từ PT 20 và PT 24, rồi mới duyệt phần còn lại.

### Tham chiếu và bối cảnh Việt Nam

- Pragmatic Framework mô tả bản kế hoạch kinh doanh của sản phẩm là phân tích khách quan về một cơ hội thị trường, có lượng hóa rủi ro và mô hình tài chính để làm cơ sở đầu tư.[52] ISPMA cũng đặt quản lý tài chính trong phần chiến lược sản phẩm.[51]
- Dòng vốn đầu tư mạo hiểm tại Việt Nam năm 2025 dồn vào ít thương vụ hơn,[22][23] nên đề xuất có giả định kiểm chứng được sẽ dễ thuyết phục hơn.
- Chưa tìm thấy số liệu công khai về lãi suất chiết khấu hay ROI bình quân của dự án sản phẩm số tại Việt Nam; dùng mức do bộ phận tài chính của doanh nghiệp quy định.

### Bổ sung kỹ thuật 2027

Thay một con số cho mỗi giả định bằng một khoảng giá trị, rồi mô phỏng vài nghìn lần để ra xác suất NPV dương. Rót vốn theo giai đoạn: mỗi đợt tiền gắn với một bằng chứng cần đạt, thay vì duyệt trọn gói một lần.

### Hành động cải thiện chỉ số

1. Dùng một mẫu đề xuất hai trang, bắt buộc có giả định, nguồn và người chịu trách nhiệm.
2. Hiệu chỉnh ước tính lợi ích bằng tỷ lệ hiện thực hóa của các lần ra mắt trước.
3. Kiểm chứng giả định nhạy nhất trước khi duyệt phần lớn ngân sách.
4. Tính chi phí toàn vòng đời, gồm vận hành, hỗ trợ và chi phí ngừng sản phẩm.
5. So NPV thực tế với đề xuất sau mỗi năm và công khai bài học.

### Mức trưởng thành

- Mức 1, sơ khai: Duyệt theo thuyết trình.
- Mức 4, tối ưu: Đề xuất có giả định, độ nhạy, rót vốn theo bằng chứng.

## PT 29. Chất lượng và độ tin cậy của sản phẩm (Quality and Reliability Analysis)

### Mục tiêu phân tích

Đo mức ổn định của sản phẩm theo cảm nhận của người dùng và cho đội một quy tắc rõ ràng để cân bằng giữa ra tính năng mới và sửa độ ổn định. PT 18 đo năng lực giao phần mềm; phân tích này đo điều người dùng thật sự gặp.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Yêu cầu thành công, thất bại theo luồng | Theo luồng, phút | Giám sát sự cố |
| Lỗi thoát ứng dụng, ứng dụng không phản hồi | Theo phiên, thiết bị, phiên bản | Giám sát sự cố |
| Sự cố: bắt đầu, phát hiện, khôi phục | Theo sự cố | Giám sát sự cố, biên bản |
| Tốc độ tải trên thiết bị người dùng | Theo trang, phân vị | Phân tích sản phẩm |
| Khiếu nại và doanh thu mất do sự cố | Theo sự cố | Hỗ trợ khách hàng, thanh toán |

### Cách tính

- `Chỉ báo mức dịch vụ, SLI (Service Level Indicator), % = Số sự kiện tốt / Tổng số sự kiện × 100`
- `Ngân sách lỗi (%) = 100% − Mục tiêu mức dịch vụ, SLO (Service Level Objective)`
- `Mức tiêu ngân sách lỗi (%) = Số lỗi thực tế / Số lỗi được phép trong kỳ × 100`
- `Thời gian khôi phục trung bình = Tổng thời gian từ lúc phát hiện tới lúc khôi phục / Số sự cố`

Chọn ba đến năm luồng quan trọng nhất với người dùng, không đo theo máy chủ. Đặt mục tiêu cho mỗi luồng cùng Product Manager, rồi tính số lỗi được phép trong bốn tuần. Khi ngân sách lỗi còn, đội được phép ra tính năng nhanh; khi đã tiêu hết, ưu tiên chuyển sang sửa độ ổn định.

### Lưu ý khi phân tích

- **Mục tiêu 100% là mục tiêu sai**: chi phí tăng rất nhanh mà người dùng không nhận ra khác biệt.
- **Bình quân toàn hệ thống** che luồng quan trọng; thanh toán lỗi nghiêm trọng hơn trang giới thiệu lỗi.
- **Số liệu phía máy chủ** không thấy được lỗi trên thiết bị và mạng của người dùng.
- **Không có sự cố nào được ghi nhận** có thể do thiếu giám sát, không phải do hệ thống tốt.

### Định dạng kết quả đầu ra

Thanh ngang mức tiêu ngân sách lỗi theo luồng, có đường 100%. Kèm dòng thời gian sự cố, bảng nguyên nhân gốc và tỷ lệ lỗi theo phiên bản ứng dụng.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): luồng thanh toán của Minh Họa có mục tiêu 99,9% trên 4 triệu yêu cầu trong bốn tuần, tức được phép 4.000 lỗi. Thực tế có 5.200 lỗi, tỷ lệ thành công 99,87%, tiêu 130% ngân sách. Một sự cố duy nhất kéo dài 40 phút gây ra 3.100 lỗi, tức 78% ngân sách của cả kỳ. Trên Android, tỷ lệ người dùng hằng ngày gặp lỗi thoát ứng dụng là 1,3%.

Con số 99,87% nghe gần như hoàn hảo, nhưng đã vượt mức cho phép và gần như toàn bộ đến từ một lần phát hành. Vì vậy hành động đúng là siết quy trình phát hành của luồng thanh toán, không phải tối ưu dàn trải. Tỷ lệ lỗi thoát ứng dụng 1,3% cũng vượt ngưỡng của Google Play, nên ứng dụng có nguy cơ bị giảm hiển thị trên kho ứng dụng: chất lượng ở đây ảnh hưởng thẳng tới số người dùng mới của PT 26.

### Tham chiếu và bối cảnh Việt Nam

- Tài liệu của Google về độ tin cậy nêu ví dụ: mục tiêu 99,9% trên 3 triệu yêu cầu trong bốn tuần cho phép 3.000 lỗi, và khuyến nghị Product Manager cùng phê duyệt chính sách dùng ngân sách lỗi.[54]
- Google Play đặt ngưỡng hành vi xấu là 1,09% người dùng hằng ngày gặp lỗi thoát ứng dụng và 0,47% gặp ứng dụng không phản hồi; vượt ngưỡng có thể bị giảm hiển thị và gắn cảnh báo.[58]
- Với web, ba chỉ số Core Web Vitals ở mức tốt là LCP (thời gian hiện nội dung lớn nhất) từ 2,5 giây trở xuống, INP (độ trễ khi tương tác) từ 200 mili giây trở xuống và CLS (độ xê dịch bố cục) từ 0,1 trở xuống, đo tại phân vị 75.[59]
- Chưa tìm thấy số liệu công khai về độ tin cậy của ứng dụng do doanh nghiệp Việt Nam vận hành.

### Bổ sung kỹ thuật 2027

Cảnh báo theo tốc độ tiêu ngân sách lỗi thay cho cảnh báo theo từng lỗi, để giảm báo động giả mà vẫn bắt được sự cố nặng. Quy sự cố ra tiền bằng cách nhân số giao dịch hỏng với giá trị bình quân và tỷ lệ không quay lại, rồi đưa con số đó vào buổi ưu tiên.

### Hành động cải thiện chỉ số

1. Đặt mục tiêu mức dịch vụ cho các luồng quan trọng, có Product Manager đồng ký.
2. Viết trước quy tắc dừng ra tính năng khi ngân sách lỗi đã hết.
3. Phát hành từng phần và lùi lại tự động khi chỉ số xấu đi.
4. Họp rút kinh nghiệm không đổ lỗi sau mỗi sự cố lớn, theo dõi việc khắc phục tới cùng.
5. Theo dõi chất lượng theo phiên bản và dòng máy phổ biến của người dùng.

### Mức trưởng thành

- Mức 1, sơ khai: Biết sự cố từ khách hàng.
- Mức 4, tối ưu: Mục tiêu mức dịch vụ, ngân sách lỗi điều khiển nhịp phát hành.

## PT 30. Mô hình vận hành và năng lực đội sản phẩm (Product Operating Model and Team Capability Analysis)

### Mục tiêu phân tích

Đánh giá cách tổ chức đội, quyền quyết định và năng lực của người làm sản phẩm có cho phép họ giải quyết vấn đề của khách hàng hay chỉ thực hiện danh sách việc được giao. Kết quả lý giải vì sao cùng quy trình mà hai đội cho kết quả khác nhau.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Cơ cấu đội, vai trò, số người | Theo đội | Nhân sự |
| Mục tiêu giao cho đội: kết quả hay danh sách tính năng | Theo đội, quý | Roadmap, tài liệu |
| Phân bổ thời gian của Product Manager | Theo người, tuần | Giờ công, khảo sát nội bộ |
| Đánh giá năng lực theo khung kỹ năng | Theo người, nửa năm | Nhân sự |
| Hạng mục phải chờ đội khác | Theo hạng mục | Quản lý công việc |

### Cách tính

- `Tỷ lệ đội được giao kết quả (%) = Số đội nhận mục tiêu theo kết quả cần đạt / Tổng số đội × 100`
- `Tỷ lệ thời gian khám phá (%) = Giờ dành cho người dùng, dữ liệu và thử nghiệm / Tổng giờ làm việc × 100`
- `Mức tự chủ (%) = Số hạng mục hoàn thành không phải chờ đội khác / Tổng số hạng mục hoàn thành × 100`
- `Khoảng cách năng lực = Mức năng lực cần có − Mức năng lực hiện tại`

Phỏng vấn riêng Product Manager, thiết kế và trưởng kỹ thuật của từng đội với cùng một bộ câu hỏi: ai quyết định làm gì, mục tiêu quý là gì, lần gần nhất đội dừng một ý tưởng là khi nào. Chấm năng lực theo hai nguồn, tự đánh giá và quản lý đánh giá, rồi bàn về chỗ chênh lệch.

### Lưu ý khi phân tích

- **Đội có tên "sản phẩm" chưa chắc là đội sản phẩm**; hãy nhìn vào mục tiêu được giao.
- **Điểm tự đánh giá năng lực** thường lệch; luôn có nguồn thứ hai và ví dụ cụ thể.
- **Tỷ lệ kỹ sư trên một Product Manager** không có chuẩn chung; phụ thuộc độ phức tạp của sản phẩm.
- **Không dùng kết quả để xếp hạng cá nhân**, nếu không lần sau người trả lời sẽ không nói thật.

### Định dạng kết quả đầu ra

Bản đồ nhiệt mức năng lực theo vai trò và kỹ năng. Kèm bảng đặc điểm từng đội (mục tiêu, quyền quyết định, mức tự chủ) và biểu đồ phân bổ thời gian của Product Manager.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): 3 trên 8 đội của Minh Họa được giao mục tiêu theo kết quả, tức 37,5%; năm đội còn lại nhận danh sách tính năng. Product Manager dành 46% thời gian cho họp và phối hợp, 22% cho việc vận hành, 18% cho phân tích và ra quyết định, 14% cho tiếp xúc người dùng. Trên thang 5 điểm với mức cần có 3,5, kỹ năng dữ liệu đạt bình quân 2,5 ở cả ba vai trò.

Hai phát hiện này giải thích nhiều kết quả ở các phần trước: đội chỉ được giao tính năng thì không có lý do đo mức sử dụng sau ra mắt (PT 05), và người thiếu kỹ năng dữ liệu thì không mở công cụ phân tích dù đã mua bản quyền (PT 18). Đào tạo dữ liệu sẽ không có tác dụng nếu mục tiêu vẫn là "giao đủ tính năng"; hai việc phải đi cùng nhau.

### Tham chiếu và bối cảnh Việt Nam

- Silicon Valley Product Group (SVPG) mô tả mô hình vận hành sản phẩm qua ba chiều: cách xây sản phẩm, cách giải quyết vấn đề và cách chọn vấn đề cần giải quyết, trong đó đội nhận vấn đề và kết quả cần đạt thay vì danh sách tính năng.[60]
- DORA 2025 kết luận lợi ích lớn nhất của AI đến từ việc tập trung vào hệ thống tổ chức bên dưới, không phải từ bản thân công cụ.[28]
- Khảo sát của ITviec cho thấy thị trường công nghệ Việt Nam thiếu người có kinh nghiệm,[43] nên nâng năng lực người đang có khả thi hơn chờ tuyển đủ.

### Bổ sung kỹ thuật 2027

Đo nhịp làm việc bằng dữ liệu có sẵn như lịch họp và phần mềm quản lý công việc, ở mức tổng hợp theo đội để bảo vệ quyền riêng tư. Bổ sung kỹ năng làm việc với AI vào khung năng lực: viết yêu cầu rõ, kiểm chứng kết quả và biết khi nào không nên dùng.

### Hành động cải thiện chỉ số

1. Chuyển dần mục tiêu của từng đội từ danh sách tính năng sang kết quả cần đạt.
2. Đặt lịch tiếp xúc người dùng hằng tuần và bảo vệ thời gian này khỏi họp.
3. Tổ chức lại ranh giới đội để giảm phụ thuộc ở nơi chờ nhiều nhất (PT 15).
4. Lập kế hoạch phát triển cho từng vai trò, gắn với một bài toán thật của sản phẩm.
5. Giao việc vận hành lặp lại cho một đầu mối chung thay vì chia đều cho mọi Product Manager.

### Mức trưởng thành

- Mức 1, sơ khai: Đội nhận danh sách tính năng.
- Mức 4, tối ưu: Đội nhận kết quả cần đạt, năng lực được phát triển có kế hoạch.

## PT 31. Sản phẩm AI và đánh giá chất lượng (AI Product and Evaluation Analysis)

### Mục tiêu phân tích

Đánh giá tính năng AI có trả lời đúng, an toàn, đúng chi phí và có người can thiệp khi cần hay không. Khác với phần mềm thông thường, cùng một câu hỏi có thể cho hai câu trả lời, nên cần thước đo chất lượng riêng trước và sau khi phát hành.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Bộ câu hỏi chuẩn kèm đáp án mong đợi | Theo câu hỏi, chủ đề | Tài liệu, thử nghiệm |
| Nhật ký hỏi đáp đã ẩn danh | Theo cuộc hỏi đáp | Phân tích sản phẩm |
| Điểm chấm của người và của mô hình | Theo câu trả lời | Thử nghiệm |
| Chi phí gọi mô hình, hạ tầng | Theo tác vụ, ngày | Kế toán, giám sát dịch vụ đám mây |
| Số lượt chuyển cho người, khiếu nại | Theo lượt | Hỗ trợ khách hàng |

### Cách tính

- `Tỷ lệ tác vụ thành công (%) = Số câu trả lời đạt tiêu chí / Tổng số câu được chấm × 100`
- `Tỷ lệ thiếu căn cứ (%) = Số câu trả lời có thông tin không có trong nguồn / Tổng số câu được chấm × 100`
- `Tỷ lệ chuyển người (%) = Số lượt phải chuyển cho nhân viên / Tổng số lượt hỏi × 100`
- `Chi phí mỗi tác vụ thành công = (Chi phí mô hình và hạ tầng + Chi phí người xử lý) / Số tác vụ thành công`

Xây bộ đánh giá (evals) từ câu hỏi thật, chia theo chủ đề và mức rủi ro, gồm cả câu cố tình gài bẫy và câu mà AI nên từ chối. Chạy lại toàn bộ bộ này mỗi khi đổi mô hình, đổi chỉ dẫn hoặc đổi nguồn dữ liệu. Sau phát hành, lấy mẫu ngẫu nhiên hằng tuần từ lưu lượng thật để chấm.

### Lưu ý khi phân tích

- **Điểm trung bình che chủ đề rủi ro cao**: một câu sai về thanh toán nặng hơn mười câu sai về gợi ý quà tặng.
- **Dùng mô hình để chấm mô hình** nhanh nhưng có thiên lệch; phải đối chiếu định kỳ với người chấm.
- **Bộ câu hỏi cũ dần** khi người dùng đổi cách hỏi; bổ sung câu mới mỗi tháng.
- **Câu trả lời tự tin không phải câu trả lời đúng**; đo độ đúng, không đo độ trôi chảy.

### Định dạng kết quả đầu ra

Thanh ngang tỷ lệ thành công theo chủ đề, có đường ngưỡng phát hành. Kèm bảng so sánh các phiên bản về chất lượng, chi phí, độ trễ và danh sách lỗi nghiêm trọng kèm cách xử lý.

### Cách diễn giải kết quả

**Ví dụ minh họa** (trợ lý AI của Minh Họa sau khi có bộ đánh giá đầu tiên, số giả định): 390 trên 500 câu đạt tiêu chí, tức 78%; 35 câu có thông tin thiếu căn cứ, tức 7%. Mỗi tháng có 200.000 lượt hỏi, 15% chuyển cho người với chi phí 8.000 đồng mỗi lượt, cộng 180 triệu đồng chi phí mô hình và hạ tầng. Tổng chi phí 420 triệu đồng chia cho 156.000 tác vụ thành công, tức khoảng 2.700 đồng mỗi tác vụ. Mô hình chấm khớp với người chấm ở 88 trên 100 câu kiểm tra.

Điểm chung 78% vượt ngưỡng nội bộ 75%, nhưng gợi ý sản phẩm mới đạt 62% và khiếu nại thanh toán chỉ đạt 49%. Khiếu nại thanh toán là chủ đề có hậu quả nặng nhất, nên phương án đúng là chuyển thẳng cho nhân viên cho tới khi đạt ngưỡng riêng, thay vì phát hành theo điểm bình quân. Chi phí người xử lý (240 triệu) lớn hơn chi phí mô hình (180 triệu): giảm tỷ lệ chuyển người có lợi hơn đổi sang mô hình rẻ hơn.

### Tham chiếu và bối cảnh Việt Nam

- Một nghiên cứu năm 2023 cho thấy GPT-4 khi làm người chấm đồng thuận trên 80% với đánh giá của người, ngang mức đồng thuận giữa người với người, nhưng có thiên lệch theo vị trí, theo độ dài và thiên vị câu trả lời của chính nó.[61]
- Luật Trí tuệ nhân tạo yêu cầu cho người dùng biết họ đang tương tác với AI; hệ thống đã vận hành trước 1/3/2026 phải đáp ứng trước 1/3/2027, riêng tài chính, y tế, giáo dục trước 1/9/2027.[26]
- Việt Nam có mức gắn kết với AI cao nhất Đông Nam Á và tiếng Việt chiếm khoảng 80% số cuộc hội thoại với AI,[4] nên bộ đánh giá phải bằng tiếng Việt thật, gồm cả viết tắt, không dấu và phương ngữ.

### Bổ sung kỹ thuật 2027

Với AI Agent (tác nhân AI tự thực hiện nhiều bước), đánh giá cả đường đi chứ không chỉ kết quả cuối: gọi đúng công cụ không, dừng đúng lúc không, có xin xác nhận trước hành động không thể hoàn tác không. Theo dõi độ trễ ở phân vị 95 và chi phí theo từng người dùng để phát hiện sớm nhóm dùng làm lỗ.

### Hành động cải thiện chỉ số

1. Không phát hành tính năng AI khi chưa có bộ đánh giá và ngưỡng theo từng chủ đề.
2. Bắt buộc câu trả lời dẫn được nguồn, và cho phép AI nói "không biết".
3. Đặt đường chuyển cho người rõ ràng ở chủ đề rủi ro cao.
4. Đặt trần chi phí mỗi tác vụ và cảnh báo khi vượt.
5. Ghi nhận mọi lỗi nghiêm trọng thành câu hỏi mới trong bộ đánh giá.

### Mức trưởng thành

- Mức 1, sơ khai: Phát hành AI khi thấy "có vẻ ổn".
- Mức 4, tối ưu: Bộ đánh giá theo chủ đề, chấm mẫu hằng tuần, đường chuyển cho người.

## PT 32. Quản trị dữ liệu sản phẩm và quyền riêng tư (Product Data Governance and Privacy Analysis)

### Mục tiêu phân tích

Kiểm tra dữ liệu người dùng mà sản phẩm thu thập có mục đích rõ, có căn cứ hợp lệ, có chủ sở hữu và được bảo vệ, xóa đúng quy định không. PT 11 xem toàn bộ nghĩa vụ pháp lý, PT 21 xem chất lượng đo lường; phân tích này đi sâu vào từng trường dữ liệu cá nhân.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh mục trường dữ liệu cá nhân, mục đích, căn cứ | Theo trường | Kho dữ liệu, pháp chế |
| Lịch sử đồng ý và rút lại đồng ý | Theo người dùng, mục đích | Phân tích sản phẩm, pháp chế |
| Yêu cầu xem, sửa, xóa dữ liệu | Theo yêu cầu, ngày | Hỗ trợ khách hàng |
| Quyền truy cập và nhật ký truy cập | Theo bảng, người | Kho dữ liệu |
| Bên thứ ba nhận dữ liệu, nơi lưu trữ | Theo đối tác | Pháp chế, tuân thủ |

### Cách tính

- `Tỷ lệ trường có mục đích và căn cứ (%) = Số trường dữ liệu cá nhân ghi rõ mục đích, căn cứ / Tổng số trường dữ liệu cá nhân × 100`
- `Tỷ lệ dữ liệu không dùng (%) = Số trường không được dùng trong 12 tháng / Tổng số trường dữ liệu cá nhân × 100`
- `Tỷ lệ xử lý yêu cầu đúng hạn (%) = Số yêu cầu của người dùng hoàn tất đúng hạn / Tổng số yêu cầu × 100`
- `Thời gian báo sự cố (giờ) = Thời điểm gửi thông báo − Thời điểm phát hiện vi phạm`

Đi từ màn hình tới kho dữ liệu: chọn ba luồng có nhiều dữ liệu nhất, ghi lại mọi trường được thu, nơi nó được sao chép tới và ai đang đọc. Diễn tập một tình huống lộ dữ liệu để đo thời gian phản ứng thật, thay vì chỉ đọc quy trình.

### Lưu ý khi phân tích

- **Mã thiết bị và vị trí** cũng có thể là dữ liệu cá nhân khi gắn được với một người.
- **Ẩn tên chưa phải khử nhận dạng**: ghép vài trường còn lại vẫn có thể tìm ra người.
- **Dữ liệu dán vào công cụ AI bên ngoài** là một luồng chuyển dữ liệu, thường không có trong danh mục.
- **Nút đồng ý được chọn sẵn** hoặc gộp nhiều mục đích là điểm cần pháp chế rà soát.

### Định dạng kết quả đầu ra

Biểu đồ quả tạ đặt mức hiện tại cạnh mục tiêu nội bộ của từng chỉ số quản trị. Kèm danh mục trường dữ liệu, bản đồ luồng dữ liệu tới bên thứ ba và danh sách việc phải sửa.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): ứng dụng của Minh Họa thu 64 trường dữ liệu cá nhân, 41 trường ghi rõ mục đích và căn cứ, tức 64%; 12 trường không được dùng trong 12 tháng, tức 19%. Trong 220 yêu cầu xem, sửa hoặc xóa dữ liệu, 176 yêu cầu xử lý đúng hạn, tức 80%. Có 18 trên 40 bảng dữ liệu có chủ sở hữu, tức 45%. Trong lần diễn tập, đội mất 96 giờ từ lúc phát hiện tới lúc có thông báo hoàn chỉnh.

Cách nhanh nhất để giảm rủi ro là ngừng thu 12 trường không ai dùng: việc này không ảnh hưởng báo cáo nào. Thời gian 96 giờ vượt mốc 72 giờ của luật, và phần lớn bị mất ở bước tìm xem dữ liệu nào đã bị sao chép đi đâu. Hai chỉ số này liên quan nhau: bảng không có chủ sở hữu là bảng không ai trả lời được khi có sự cố.

### Tham chiếu và bối cảnh Việt Nam

- Theo bản tin pháp luật của EY về Luật Bảo vệ dữ liệu cá nhân, một số vi phạm phải được thông báo trong 72 giờ kể từ khi phát hiện; hồ sơ đánh giá tác động được cập nhật sáu tháng một lần hoặc ngay khi có một số thay đổi.[62]
- Mức phạt tối đa với tổ chức vi phạm quy định chuyển dữ liệu xuyên biên giới là 5% doanh thu của năm trước liền kề; với các vi phạm khác là 3 tỷ đồng.[63] Luật cho người dùng quyền rút lại sự đồng ý và yêu cầu xóa dữ liệu.[63]
- Doanh nghiệp nhỏ, khởi nghiệp, siêu nhỏ và hộ kinh doanh có một số miễn trừ kèm điều kiện;[62] cần đối chiếu văn bản gốc trước khi áp dụng.

### Bổ sung kỹ thuật 2027

Gắn nhãn dữ liệu cá nhân ngay trong kế hoạch đo lường sự kiện, để mọi bảng sinh ra về sau kế thừa nhãn và quyền truy cập. Khi cho AI hỏi đáp trên dữ liệu người dùng, lọc quyền xem theo người hỏi trước khi dữ liệu tới mô hình, và lưu lại câu hỏi, dữ liệu đã dùng, câu trả lời.

### Hành động cải thiện chỉ số

1. Lập danh mục trường dữ liệu cá nhân, mỗi trường có mục đích, căn cứ, chủ sở hữu và thời hạn lưu.
2. Ngừng thu và xóa trường không dùng, sau khi pháp chế xác nhận.
3. Thêm câu hỏi "có cần trường này không" vào mẫu đặc tả (PT 08).
4. Diễn tập sự cố dữ liệu ít nhất mỗi năm một lần và đo thời gian phản ứng.
5. Quy định rõ dữ liệu nào không được đưa vào công cụ AI bên ngoài.

### Mức trưởng thành

- Mức 1, sơ khai: Không biết đang giữ dữ liệu cá nhân nào.
- Mức 4, tối ưu: Mỗi trường có mục đích, chủ sở hữu, thời hạn; diễn tập sự cố hằng năm.
