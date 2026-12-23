# Nhóm C. Roadmap sản phẩm

**Câu hỏi cốt lõi:** Thứ tự ưu tiên có phục vụ mục tiêu kinh doanh và được mọi người hiểu không?

Ba phân tích trong nhóm này xem xét roadmap (lộ trình sản phẩm) từ ba góc: có gắn với mục tiêu kinh doanh không, thứ tự ưu tiên được quyết định bằng cách nào, và các phòng ban có hiểu, có được cập nhật kịp thời không. Roadmap là nơi chiến lược gặp năng lực thực tế của đội, nên sai lệch ở đây kéo theo sai lệch ở mọi khâu phía sau.

**Trong file này** (đọc riêng một mục: `awk '/^## PT 12\./{f=1;print;next} /^## /{f=0} f' FILE`)

- PT 12. Mức gắn kết roadmap với mục tiêu kinh doanh (Roadmap and Business Goals Alignment Analysis)
- PT 13. Ưu tiên sản phẩm (Product Prioritization Analysis)
- PT 14. Độ rõ ràng, truyền thông và khả năng phản ứng của roadmap (Roadmap Clarity, Communication and Responsiveness Analysis)

## Cây chỉ số nhóm C

```
Giá trị giao được mỗi quý
├─ [ ] Năng lực cho roadmap
│  ├─ [ ] Tổng năng lực (nhóm D)
│  └─ [×] 1 − Tỷ lệ chen ngang (PT 13)
└─ [×] Giá trị mỗi đơn vị năng lực
   ├─ [ ] Chất lượng xếp hạng (PT 13)
   └─ [×] Mức gắn mục tiêu (PT 12)
```

Yếu tố bao quanh, không nằm trong công thức: Tỷ lệ thực hiện roadmap (PT 12); Độ rõ, truyền thông (PT 14).

Gốc của cây là **giá trị giao được mỗi quý**, bằng **năng lực dành cho roadmap × giá trị mỗi đơn vị năng lực**. Năng lực dành cho roadmap bằng tổng năng lực của đội nhân với phần còn lại sau khi trừ việc chen ngang (PT 13). Giá trị mỗi đơn vị năng lực phụ thuộc chất lượng xếp hạng, tức việc giá trị cao có được làm trước không (PT 13), và mức gắn với mục tiêu kinh doanh (PT 12). Hai yếu tố bao quanh là tỷ lệ thực hiện roadmap và độ rõ của roadmap với các phòng ban (PT 14).

**Ví dụ truy vết (minh họa).** Giá trị giao được của một nhóm sản phẩm tại Minh Họa giảm từ 5,1 tỷ đồng xuống 3,9 tỷ đồng mỗi quý dù số người không đổi. Đi xuống cây, tổng năng lực vẫn là 600 ngày công và giá trị bình quân vẫn là 10 triệu đồng mỗi ngày công. Phần thay đổi nằm ở tỷ lệ chen ngang: từ 15% lên 35%, làm năng lực dành cho roadmap giảm từ 510 xuống 390 ngày công. Mức giảm 120 ngày công × 10 triệu đồng bằng đúng 1,2 tỷ đồng. Kết luận: đội không chậm đi, mà roadmap đang bị rút nguồn lực bởi các yêu cầu không qua quy trình ưu tiên (PT 13).

## PT 12. Mức gắn kết roadmap với mục tiêu kinh doanh (Roadmap and Business Goals Alignment Analysis)

### Mục tiêu phân tích

Đánh giá roadmap có thật sự phục vụ mục tiêu kinh doanh, có được điều chỉnh khi chiến lược thay đổi và có được thực hiện như cam kết hay không. Kết quả cho biết nguồn lực đang dồn vào mục tiêu nào và mục tiêu nào đang bị bỏ trống.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Roadmap hiện tại và các phiên bản cũ | Theo hạng mục, quý | Roadmap |
| Mục tiêu kinh doanh và trọng số ưu tiên | Theo năm, quý | Tài liệu kế hoạch |
| Nguồn lực phân bổ theo hạng mục | Theo hạng mục, ngày công | Quản lý công việc, ngân sách |
| Hạng mục hoàn thành so với cam kết | Theo quý | Quản lý công việc |
| Khảo sát mức hiểu và ủng hộ roadmap | Theo phòng ban | Khảo sát nội bộ |

### Cách tính

- `Tỷ trọng nguồn lực theo mục tiêu (%) = Nguồn lực của các hạng mục phục vụ mục tiêu / Tổng nguồn lực roadmap × 100`
- `Tỷ lệ thực hiện roadmap (%) = Số hạng mục hoàn thành trong kỳ đã cam kết / Tổng số hạng mục cam kết × 100`
- `Tỷ lệ hạng mục có kết quả đo được (%) = Số hạng mục có chỉ số kết quả và mức mục tiêu / Tổng số hạng mục × 100`

Gắn mỗi hạng mục với một mục tiêu kinh doanh chính và ghi lý do. Cộng nguồn lực theo mục tiêu rồi đặt cạnh trọng số ưu tiên mà ban điều hành đã công bố. So các phiên bản roadmap cũ với thực tế để tính tỷ lệ thực hiện và đếm hạng mục bị dời nhiều lần.

### Lưu ý khi phân tích

- **Gần như mọi hạng mục đều có mục tiêu nhưng lý do chung chung** là dấu hiệu gắn nhãn sau khi đã quyết.
- **Tỷ lệ thực hiện thấp** có hai nguyên nhân khác nhau: cam kết vượt năng lực hoặc ưu tiên đổi liên tục; cần tách trước khi khuyến nghị.
- **Tỷ lệ thực hiện gần 100%** trong khi chiến lược đã đổi nhiều lần có thể là roadmap quá cứng.
- **Quy tắc "dời ba lần thì làm hoặc bỏ"** là quy ước nội bộ tùy chọn, không phải chuẩn.

### Định dạng kết quả đầu ra

Cột nhóm đặt trọng số ưu tiên cạnh tỷ trọng nguồn lực của từng mục tiêu. Kèm ma trận hạng mục × mục tiêu và dòng thời gian các phiên bản roadmap, đánh dấu hạng mục bị dời.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): ban điều hành của Minh Họa đặt trọng số 40% cho giữ chân người dùng, 30% cho doanh thu thuê bao, 20% cho mở rộng thị trường và 10% cho hiệu quả vận hành. Roadmap lại dành 15%, 35%, 30% và 20% nguồn lực cho bốn mục tiêu này. Trong 20 hạng mục cam kết của quý, 11 hạng mục hoàn thành đúng kỳ, tức 55%, và 4 hạng mục đã bị dời từ ba phiên bản trở lên.

Mục tiêu được ưu tiên cao nhất nhận ít nguồn lực nhất, lệch 25 điểm phần trăm. Trong bối cảnh số người dùng internet gần như không tăng, đây là khoảng trống lớn nhất của roadmap. Tỷ lệ thực hiện 55% cần đọc cùng PT 13: nếu việc chen ngang chiếm một phần ba năng lực, cam kết ban đầu đã vượt năng lực thật.

### Tham chiếu và bối cảnh Việt Nam

- Số người dùng internet tại Việt Nam chỉ tăng khoảng 0,6% trong 12 tháng tính đến tháng 10/2026,[16] nên mục tiêu giữ chân có cơ sở để được ưu tiên trên mục tiêu thu hút.
- Trong dữ liệu của Amplitude, sản phẩm trung vị chỉ giữ được 3,8% người dùng mới sau ba tháng, còn nhóm 10% dẫn đầu giữ được 18,5%.[32] Khoảng cách này là dư địa mà một roadmap gắn với giữ chân có thể khai thác.
- Chưa tìm thấy số liệu công khai về tỷ lệ thực hiện roadmap tại Việt Nam.

### Bổ sung kỹ thuật 2027

Tổ chức roadmap theo kết quả cần đạt (outcome) thay cho danh sách tính năng: mỗi hạng mục nêu chỉ số sẽ thay đổi và mức mục tiêu.

### Hành động cải thiện chỉ số

1. Rà soát roadmap cùng chu kỳ với rà soát mục tiêu kinh doanh hằng quý.
2. Đồng bộ roadmap với ngân sách và năng lực đội trước khi cam kết ngày.
3. Yêu cầu hạng mục bị dời nhiều lần phải được bảo vệ lại từ đầu.
4. Giữ một phần năng lực dự phòng cho thay đổi chiến lược và cơ hội mới.

### Mức trưởng thành

- Mức 1, sơ khai: Roadmap là danh sách yêu cầu.
- Mức 4, tối ưu: Hạng mục nêu kết quả cần đạt, nguồn lực khớp trọng số mục tiêu.

## PT 13. Ưu tiên sản phẩm (Product Prioritization Analysis)

### Mục tiêu phân tích

Đánh giá cách doanh nghiệp quyết định làm gì trước: tiêu chí có rõ không, quyết định có minh bạch không, và danh mục có cân bằng giữa nhu cầu trước mắt với đầu tư dài hạn không. Kết quả chỉ ra hạng mục nào đang xếp cao hơn giá trị thật của nó.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Khung ưu tiên: tiêu chí, trọng số | Theo đội | Tài liệu, roadmap |
| Backlog kèm điểm số, thứ tự, trạng thái | Theo hạng mục | Quản lý công việc, backlog |
| Hạng mục chen ngang và người yêu cầu | Theo hạng mục | Quản lý công việc, biên bản |
| Ước tính giá trị, nỗ lực và kết quả thực tế | Theo hạng mục | Roadmap, phân tích sản phẩm |
| Nguồn lực theo loại công việc | Theo quý | Quản lý công việc, giờ công |

### Cách tính

- `Điểm RICE (Reach, Impact, Confidence, Effort) = (Reach × Impact × Confidence) / Effort`
- `Điểm WSJF (Weighted Shortest Job First, việc ngắn nhất có trọng số) = Chi phí trì hoãn / Thời lượng công việc`
- `Chi phí trì hoãn = Giá trị cho người dùng và kinh doanh + Mức cấp bách về thời gian + Giảm rủi ro hoặc mở ra cơ hội`
- `Tỷ lệ việc ngoài ưu tiên (%) = Nguồn lực cho hạng mục không qua quy trình ưu tiên / Tổng nguồn lực × 100`
- `Sai lệch ước tính nỗ lực (%) = (Nỗ lực thực tế − Nỗ lực ước tính) / Nỗ lực ước tính × 100`

Trong RICE, Reach là số người hoặc sự kiện bị tác động mỗi kỳ, Impact chấm theo thang 3, 2, 1, 0,5, 0,25, Confidence theo ba mức 100%, 80%, 50%, và Effort tính bằng tháng người.[35] WSJF chấm ba thành phần của chi phí trì hoãn theo dãy Fibonacci sửa đổi.[45] Chấm lại độc lập 20 đến 30 hạng mục đầu backlog bằng một phương pháp, rồi so với thứ tự hiện tại.

### Lưu ý khi phân tích

- **Điểm số là thứ hạng tương đối trong cùng một backlog**, không so giữa các đội; chênh lệch nhỏ giữa hai hạng mục không có ý nghĩa.
- **Chính tác giả của RICE lưu ý** điểm số không phải quy tắc cứng, vì còn phụ thuộc giữa các hạng mục.[35]
- **Người đề xuất tự chấm** thường đẩy cao Impact và Confidence; tỷ lệ việc ngoài ưu tiên thì không có ngưỡng chuẩn.

### Định dạng kết quả đầu ra

Biểu đồ phân tán đặt từng hạng mục theo nỗ lực và giá trị, chia bốn ô, tô đậm các hạng mục đang xếp đầu backlog. Kèm bảng so thứ hạng hiện tại với thứ hạng tính lại và cơ cấu nguồn lực theo loại công việc.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): hạng mục "nhắc gia hạn tự động" có Reach 24.000 khách hàng mỗi quý, Impact 2, Confidence 80%, Effort 2 tháng người, điểm RICE 19.200. Hạng mục "giao diện tối" có Reach 36.000, Impact 0,5, Confidence 50%, Effort 10 tháng người, điểm RICE 900. Hạng mục thứ hai đang xếp đầu backlog cùng với "tích hợp sàn thứ tư". Việc ngoài ưu tiên chiếm 35% nguồn lực của quý, và nỗ lực thực tế cao hơn ước tính bình quân 38%.

Hai hạng mục xếp đầu đều nằm ở ô "xem lại hoặc bỏ" và đều do cấp cao hoặc một khách hàng lớn yêu cầu trực tiếp. Chênh lệch 21 lần về điểm RICE giữa hai hạng mục ví dụ đủ lớn để không thể giải thích bằng sai số ước tính. Sai lệch nỗ lực 38% theo một hướng cho thấy cần hiệu chỉnh hệ thống các ước tính Effort.

### Tham chiếu và bối cảnh Việt Nam

- Theo Pendo, ở sản phẩm trung bình chỉ 6,4% số tính năng tạo ra 80% lượt click:[31] phần lớn những gì được ưu tiên xây cuối cùng rất ít được dùng.
- Chưa tìm thấy số liệu công khai về tỷ lệ việc ngoài ưu tiên tại Việt Nam.

### Bổ sung kỹ thuật 2027

Ghi mức bằng chứng cho từng hạng mục, từ ý kiến cá nhân, dữ liệu sử dụng, phỏng vấn tới kết quả thử nghiệm, và chỉ cho phép Confidence cao khi có bằng chứng tương ứng. Đối chiếu ước tính với kết quả sau ra mắt mỗi quý để hiệu chỉnh từng thành phần của điểm số.

### Hành động cải thiện chỉ số

1. Chọn một khung chấm điểm và dùng thống nhất ít nhất hai quý trước khi thay đổi.
2. Tách người đề xuất khỏi người chấm điểm.
3. Đặt trần nguồn lực cho việc chen ngang và công khai cái giá phải trả khi có yêu cầu mới.
4. Dành tỷ lệ nguồn lực cố định cho nợ kỹ thuật và đặt cược dài hạn.

### Mức trưởng thành

- Mức 1, sơ khai: Ai nói to hơn được làm trước.
- Mức 4, tối ưu: Một khung chấm, hiệu chỉnh ước tính bằng kết quả thật.

## PT 14. Độ rõ ràng, truyền thông và khả năng phản ứng của roadmap (Roadmap Clarity, Communication and Responsiveness Analysis)

### Mục tiêu phân tích

Kiểm tra roadmap có dễ hiểu với mọi bên, được truyền đạt đều đặn và được cập nhật kịp thời khi có thay đổi hay không. Kết quả tách vấn đề thành ba loại: nội dung khó hiểu, truyền thông thiếu, cập nhật chậm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Roadmap và các phiên bản cho từng nhóm người đọc | Theo phiên bản, ngày | Roadmap |
| Lịch sử thông báo cập nhật | Theo thay đổi, nhóm nhận | Tài liệu, biên bản |
| Kết quả kiểm tra đọc hiểu | Theo người, phòng ban | Khảo sát nội bộ |
| Sự kiện đòi hỏi thay đổi roadmap | Theo sự kiện, ngày | Biên bản họp |
| Sự cố do thiếu thông tin roadmap | Theo sự cố | Bán hàng, hỗ trợ khách hàng |

### Cách tính

- `Tỷ lệ hiểu đúng (%) = Số câu trả lời đúng / Tổng số câu hỏi × 100`
- `Độ phủ truyền thông (%) = Số nhóm nhận được cập nhật gần nhất / Tổng số nhóm bị ảnh hưởng × 100`
- `Độ trễ thông báo (ngày) = Ngày các bên được thông báo − Ngày quyết định thay đổi`

Cho 8 đến 10 người ở mỗi phòng ban đọc roadmap trong vài phút rồi hỏi ba câu: ưu tiên lớn nhất là gì, vì sao, và nó ảnh hưởng gì tới công việc của họ.

### Lưu ý khi phân tích

- **Tỷ lệ hiểu đúng thấp ở mọi phòng ban** là lỗi của tài liệu; thấp ở một phòng ban là lỗi của kênh truyền thông.
- **Nhiều phiên bản roadmap cùng lưu hành** nguy hiểm hơn không có roadmap, vì mỗi đội đang tin một điều khác.

### Định dạng kết quả đầu ra

Bản đồ nhiệt đặt phòng ban theo hàng và ba câu hỏi đọc hiểu theo cột. Kèm bản đồ truyền thông và danh sách sự cố do thiếu thông tin.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): tỷ lệ hiểu đúng bình quân là 80% ở kỹ thuật, 63% ở marketing, 47% ở bán hàng và 37% ở chăm sóc khách hàng. Lần cập nhật gần nhất tới được 4 trên 7 nhóm bị ảnh hưởng, độ phủ 57%. Độ trễ thông báo trung vị là 12 ngày, trong khi đội bán hàng lập kế hoạch theo tuần.

Câu hỏi "ảnh hưởng gì tới tôi" có điểm thấp nhất ở mọi phòng ban: roadmap được viết cho người xây sản phẩm, không cho người bán và người hỗ trợ. Trong quý có hai lần đội bán hàng hứa với khách hàng một tính năng đã bị dời, cả hai rơi vào khoảng trễ 12 ngày.

### Tham chiếu và bối cảnh Việt Nam

- Thị trường thay đổi nhanh: chênh lệch thị phần giữa Shopee và TikTok Shop thu hẹp từ gần 15 điểm phần trăm xuống hơn 1 điểm phần trăm chỉ trong một năm.[5] Roadmap phụ thuộc các nền tảng này cần nhịp cập nhật ngắn hơn chu kỳ năm.
- Chưa tìm thấy số liệu công khai về mức hiểu roadmap hay độ trễ thông báo tại Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng một nguồn roadmap duy nhất và tạo các góc nhìn riêng cho lãnh đạo, kỹ thuật, bán hàng. Với phần xa, dùng cấu trúc ba cột đang làm, làm tiếp, làm sau (Now, Next, Later) để tránh cam kết ngày quá sớm.

### Hành động cải thiện chỉ số

1. Viết roadmap theo câu hỏi của từng nhóm người đọc, gồm cả "điều này ảnh hưởng gì tới bạn".
2. Ghi nhật ký thay đổi kèm lý do và cam kết thời gian thông báo sau mỗi quyết định.
3. Quy định rõ nội dung nào được chia sẻ với khách hàng.

### Mức trưởng thành

- Mức 1, sơ khai: Nhiều phiên bản roadmap cùng lưu hành.
- Mức 4, tối ưu: Một nguồn duy nhất, góc nhìn riêng cho từng nhóm người đọc.
