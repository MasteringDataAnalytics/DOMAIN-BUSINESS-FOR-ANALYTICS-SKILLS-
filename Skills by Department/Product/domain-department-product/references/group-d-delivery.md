# Nhóm D. Chuyển giao sản phẩm

**Câu hỏi cốt lõi:** Việc giao sản phẩm và quản lý vòng đời có đều đặn, đúng hẹn, đúng trải nghiệm không?

Năm phân tích trong nhóm này trả lời câu hỏi: dự án có được giao đúng hạn, đúng ngân sách không, danh mục sản phẩm được quản lý qua các giai đoạn vòng đời ra sao, đội làm Agile thật hay chỉ giữ nghi lễ, công cụ có được dùng và nối với nhau không, và người dùng có hoàn thành được việc họ cần làm trên sản phẩm không. Đây là nhóm đo khoảng cách giữa "đã quyết định làm" và "người dùng đã nhận được giá trị".

**Trong file này** (đọc riêng một mục: `awk '/^## PT 15\./{f=1;print;next} /^## /{f=0} f' FILE`)

- PT 15. Quản lý dự án sản phẩm (Project Management Analysis)
- PT 16. Quản lý vòng đời sản phẩm (Lifecycle Management Analysis)
- PT 17. Phương pháp Agile (Agile Methodology Analysis)
- PT 18. Công nghệ hỗ trợ quản trị sản phẩm (Product Technology Analysis)
- PT 19. Trải nghiệm người dùng (User Experience Analysis)

## Cây chỉ số nhóm D

```
Lead time từ yêu cầu tới người dùng
├─ [ ] Thời gian chờ
│  ├─ [ ] Chờ phụ thuộc (PT 15)
│  └─ [+] Chờ phê duyệt, phát hành (PT 17, 18)
└─ [+] Thời gian làm việc thực
   ├─ [ ] Phát triển (PT 17)
   └─ [+] Làm lại (PT 15, 19)
```

Yếu tố bao quanh, không nằm trong công thức: Vòng đời sản phẩm (PT 16); Công cụ, hạ tầng (PT 18); Trải nghiệm người dùng (PT 19).

Gốc của cây là **lead time**, tức thời gian từ lúc một yêu cầu được chấp nhận tới lúc người dùng nhận được. Chỉ số này bằng **thời gian chờ cộng thời gian làm việc thực**. Thời gian chờ gồm chờ đội khác (PT 15) và chờ phê duyệt, chờ đợt phát hành (PT 17, 18). Thời gian làm việc thực gồm phát triển (PT 17) và làm lại do lỗi hoặc do trải nghiệm chưa đạt (PT 15, 19). Ba yếu tố bao quanh là giai đoạn vòng đời của sản phẩm, công cụ và hạ tầng, và trải nghiệm người dùng, vì chúng quyết định loại công việc nào đi vào dòng chảy.

**Ví dụ truy vết (minh họa).** Lead time trung vị của Minh Họa là 40 ngày, gồm 28 ngày chờ (17 ngày chờ đội khác, 11 ngày chờ phê duyệt và phát hành) và 12 ngày làm việc thực (9 ngày phát triển, 3 ngày làm lại). Hiệu suất dòng chảy vì vậy chỉ là 30%. Sau khi giới hạn việc làm song song và chuyển sang phát hành hằng tuần, thời gian chờ giảm còn 16 ngày (9 và 7), thời gian làm việc giữ nguyên 12 ngày, lead time còn 28 ngày và hiệu suất dòng chảy lên 43%. Kết luận: 12 ngày giảm được đến hoàn toàn từ thời gian chờ; thêm người vào khâu phát triển sẽ không rút ngắn được phần này.

## PT 15. Quản lý dự án sản phẩm (Project Management Analysis)

### Mục tiêu phân tích

Đánh giá khả năng giao sản phẩm đúng hạn, đúng ngân sách, đúng phạm vi, cùng chất lượng phối hợp và bàn giao giữa đội sản phẩm với các đội khác. Kết quả cho biết thời gian đang mất vào làm việc hay vào chờ đợi, và nguyên nhân chậm trễ nào lớn nhất.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Kế hoạch gốc và thực tế: thời gian, chi phí, phạm vi | Theo dự án | Quản lý công việc, ngân sách |
| Ngày bắt đầu, ngày xong, trạng thái chờ | Theo hạng mục | Quản lý công việc |
| Phụ thuộc giữa các đội | Theo hạng mục | Quản lý công việc |
| Phân bổ nhân sự theo dự án | Theo người, tuần | Nhân sự, giờ công |
| Biên bản tổng kết dự án | Theo dự án | Biên bản |

### Cách tính

- `Tỷ lệ đúng hạn (%) = Số dự án hoàn thành đúng hoặc trước hạn gốc / Tổng số dự án hoàn thành × 100`
- `Chênh lệch chi phí (%) = (Chi phí thực tế − Ngân sách gốc) / Ngân sách gốc × 100`
- `Lead time = Ngày giao tới người dùng − Ngày yêu cầu được chấp nhận`
- `Hiệu suất dòng chảy (%) = Thời gian làm việc thực / Tổng thời gian từ bắt đầu tới khi giao × 100`
- `Mức tải (%) = Giờ công được phân bổ / Giờ công khả dụng × 100`

Lấy các dự án trong 12 tháng gần nhất và so với kế hoạch gốc. Tách lead time thành thời gian làm việc và thời gian chờ, gán mỗi khoảng chờ vào một nguyên nhân, rồi xếp theo Pareto. Lập bản đồ phụ thuộc để tìm đội hoặc người mà nhiều dự án cùng phải chờ.

### Lưu ý khi phân tích

- **Luôn so với hạn gốc**; so với hạn đã điều chỉnh sẽ cho tỷ lệ đúng hạn đẹp giả tạo.
- **Mức tải cao làm hàng chờ tăng phi tuyến**: theo công thức hàng đợi đơn giản, số việc trong hệ thống tỷ lệ với mức tải chia cho phần còn trống, tức khoảng 4 ở mức tải 80%, 9 ở 90% và 19 ở 95% (tính toán của tác giả; hệ thống thực khác mô hình nhưng hình dạng giữ nguyên).
- **Không có ngưỡng chuẩn** cho hiệu suất dòng chảy; theo dõi xu hướng của chính đội.
- **Trạng thái chờ không được ghi** là lỗi dữ liệu phổ biến nhất; kiểm tra trước khi tính.

### Định dạng kết quả đầu ra

Biểu đồ Pareto số ngày chậm theo nguyên nhân. Kèm bảng hiệu quả dự án so với kế hoạch gốc, bản đồ phụ thuộc giữa các đội và bản đồ nhiệt mức tải theo người.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): trong 20 dự án của năm, 9 dự án hoàn thành đúng hạn gốc, tức 45%; chi phí thực tế cao hơn ngân sách gốc bình quân 18%. Tổng số ngày chậm là 240, trong đó chờ đội khác chiếm 88 ngày và đổi phạm vi 64 ngày, cộng lại 63%. Mức tải bình quân của đội nền tảng là 95%.

Hai nguyên nhân đầu đều không nằm trong tay đội đang làm dự án. Đội nền tảng chạy ở mức tải 95% là nơi nhiều dự án cùng xếp hàng, đúng với quy luật hàng chờ tăng rất nhanh khi mức tải tiến sát 100%. Phần đổi phạm vi nối ngược về PT 04 và PT 08: tham vấn muộn và đặc tả thiếu.

### Tham chiếu và bối cảnh Việt Nam

- Khảo sát của ITviec cho thấy đa số công ty vẫn muốn mở rộng tuyển dụng nhưng thị trường thiếu người có kinh nghiệm,[43] nên giảm thời gian chờ là cách tăng năng lực giao hàng khả thi hơn tuyển thêm.
- DORA 2025 ghi nhận việc dùng AI đi kèm thông lượng cao hơn nhưng độ bất ổn khi giao hàng cũng tăng:[27] làm nhanh hơn ở khâu viết mã không tự rút ngắn thời gian chờ.
- Chưa tìm thấy số liệu công khai về tỷ lệ dự án sản phẩm đúng hạn tại Việt Nam.

### Bổ sung kỹ thuật 2027

Theo dõi bốn chỉ số dòng chảy cho từng đội: số việc đang làm dở, thông lượng, tuổi của việc đang làm và thời gian chu kỳ. Dùng dữ liệu lịch sử thời gian chu kỳ để dự báo ngày hoàn thành theo xác suất thay cho một ngày cam kết duy nhất.

### Hành động cải thiện chỉ số

1. Giới hạn số việc làm song song của mỗi đội và mỗi người.
2. Chuẩn hóa bàn giao bằng buổi trao đổi trực tiếp kèm danh mục kiểm tra.
3. Lưu kế hoạch gốc và báo cáo mọi chênh lệch so với bản gốc.
4. Áp dụng quy trình thay đổi phạm vi nêu rõ cái giá về thời gian và chi phí.
5. Tổ chức lại đội để giảm phụ thuộc ở điểm nghẽn lớn nhất.

### Mức trưởng thành

- Mức 1, sơ khai: Chỉ biết trễ khi đã trễ.
- Mức 4, tối ưu: Đo thời gian chờ, dự báo bằng xác suất từ dữ liệu cũ.

## PT 16. Quản lý vòng đời sản phẩm (Lifecycle Management Analysis)

### Mục tiêu phân tích

Đánh giá cách doanh nghiệp quản lý sản phẩm qua các giai đoạn ra mắt, tăng trưởng, bão hòa và ngừng cung cấp. Kết quả cho biết nên đầu tư thêm, duy trì, thu hoạch hay ngừng từng sản phẩm, và danh mục có đủ sản phẩm mới để thay thế phần đang bão hòa không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Doanh thu, số khách hàng theo sản phẩm | Theo sản phẩm, tháng, nhiều năm | Kho dữ liệu, tính cước |
| Biến phí, chi phí duy trì và hỗ trợ | Theo sản phẩm, tháng | Kế toán |
| Ngày ra mắt của từng sản phẩm | Theo sản phẩm | Tài liệu |
| Kế hoạch ra mắt và đánh giá sau ra mắt | Theo lần ra mắt | Tài liệu, roadmap |
| Hồ sơ các lần ngừng sản phẩm | Theo sản phẩm | Tài liệu, hỗ trợ khách hàng |

### Cách tính

- `Tốc độ tăng trưởng (%) = (Doanh thu kỳ này − Doanh thu cùng kỳ trước) / Doanh thu cùng kỳ trước × 100`
- `Lợi nhuận đóng góp = Doanh thu − Biến phí − Chi phí duy trì và hỗ trợ trực tiếp`
- `Chỉ số sức sống sản phẩm mới (%) = Doanh thu từ sản phẩm ra mắt trong N năm gần nhất / Tổng doanh thu × 100`
- `Tỷ lệ chuyển đổi khi ngừng (%) = Số khách hàng chuyển sang sản phẩm thay thế / Số khách hàng của sản phẩm bị ngừng × 100`

Xác định giai đoạn của từng sản phẩm theo tốc độ tăng trưởng, lợi nhuận đóng góp và mức thâm nhập. Đặt các sản phẩm lên biểu đồ tăng trưởng × lợi nhuận đóng góp, kích thước theo doanh thu. Với chỉ số sức sống sản phẩm mới, luôn ghi rõ N là bao nhiêu năm.

### Lưu ý khi phân tích

- **Cửa sổ N năm** làm thay đổi hẳn chỉ số sức sống; 3M dùng năm năm, cửa sổ ba năm chỉ là một lựa chọn.[29]
- **Sản phẩm lỗ nhưng kéo theo doanh thu của sản phẩm khác** cần được xét theo nhóm, không xét riêng lẻ.
- **Phân bổ chi phí chung** dễ làm méo lợi nhuận; dùng lợi nhuận đóng góp với chi phí trực tiếp.
- **Chưa từng ngừng sản phẩm nào** thường là dấu hiệu né tránh quyết định, không phải danh mục khỏe.

### Định dạng kết quả đầu ra

Biểu đồ phân tán tăng trưởng × lợi nhuận đóng góp, chia bốn ô đầu tư, nuôi dưỡng, thu hoạch, xem xét ngừng. Kèm biểu đồ doanh thu theo thế hệ sản phẩm và danh sách đề xuất cho từng sản phẩm.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): sáu sản phẩm của Minh Họa có tổng doanh thu 240 tỷ đồng và tổng lợi nhuận đóng góp 18,2 tỷ đồng. Cổng voucher và ứng dụng tích điểm cũ có doanh thu giảm 12% và 20%, lợi nhuận đóng góp âm 0,8 và âm 1,5 tỷ đồng. Doanh thu từ sản phẩm ra mắt trong ba năm gần nhất là 66 tỷ đồng, tức chỉ số sức sống 27,5%; nếu dùng cửa sổ năm năm thì là 106 tỷ đồng, tức 44%.

Hai sản phẩm đuôi làm mất 2,3 tỷ đồng lợi nhuận đóng góp mỗi năm, tương đương gần hai lần phần đóng góp của trợ lý AI đang được nuôi dưỡng. Trước khi quyết định ngừng, cần kiểm tra bao nhiêu khách hàng của hai sản phẩm này cũng đang dùng ứng dụng mua sắm. Khoảng cách giữa 27,5% và 44% cho thấy vì sao phải ghi rõ cửa sổ khi so sánh chỉ số sức sống giữa các kỳ hoặc với doanh nghiệp khác.

### Tham chiếu và bối cảnh Việt Nam

- Tại 3M, chỉ số sức sống sản phẩm mới kết thúc năm 2025 ở mức 13%, cao hơn khoảng hai điểm so với đầu năm, với 284 sản phẩm mới được ra mắt trong năm.[29] Đây là doanh nghiệp sản xuất, không so trực tiếp với sản phẩm số.
- Một ví dụ danh mục tại Việt Nam: trong quý III/2026, bốn mảng của Tập đoàn VNG tăng trưởng với tốc độ rất khác nhau, từ 12% ở trò chơi tới 89% ở Zalopay.[17][18]
- Chưa tìm thấy số liệu công khai về chỉ số sức sống sản phẩm mới của doanh nghiệp Việt Nam.

### Bổ sung kỹ thuật 2027

Đặt ngưỡng cảnh báo chuyển giai đoạn cho từng sản phẩm, ví dụ tăng trưởng dưới một mức trong ba quý liên tiếp, và để dashboard danh mục tự gắn cờ. Với sản phẩm thuê bao, theo dõi tỷ lệ giữ chân doanh thu ròng theo cohort để phát hiện bão hòa sớm hơn doanh thu tổng.

### Hành động cải thiện chỉ số

1. Gán giai đoạn vòng đời cho mọi sản phẩm và rà soát hai lần mỗi năm.
2. Đặt tiêu chí chuyển giai đoạn và tiêu chí ngừng sản phẩm từ trước.
3. Xây quy trình ra mắt có danh mục sẵn sàng cho marketing, bán hàng và hỗ trợ.
4. Xây quy trình ngừng sản phẩm gồm thời gian báo trước, phương án thay thế và hỗ trợ chuyển đổi.
5. Chuyển nguồn lực từ sản phẩm đuôi sang sản phẩm đang tăng trưởng.

### Mức trưởng thành

- Mức 1, sơ khai: Chưa từng ngừng sản phẩm nào.
- Mức 4, tối ưu: Mỗi sản phẩm có giai đoạn, tiêu chí chuyển và tiêu chí ngừng.

## PT 17. Phương pháp Agile (Agile Methodology Analysis)

### Mục tiêu phân tích

Đánh giá doanh nghiệp áp dụng Agile (phương pháp phát triển linh hoạt, lặp ngắn) thực chất tới đâu: có hợp tác, lặp ngắn, đưa phản hồi khách hàng vào chu kỳ và đón nhận thay đổi, hay chỉ giữ hình thức nghi lễ. Kết quả đo tốc độ đưa giá trị tới người dùng, không đo số buổi họp.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Mục tiêu sprint và kết quả | Theo sprint, đội | Quản lý công việc, sprint |
| Ngày bắt đầu, ngày xong của hạng mục | Theo hạng mục | Quản lý công việc |
| Lịch sử phát hành tới người dùng | Theo lần phát hành | Mã nguồn, triển khai |
| Nguồn gốc của hạng mục backlog | Theo hạng mục | Backlog |
| Hành động cải tiến sau mỗi sprint | Theo hành động | Biên bản |

### Cách tính

- `Tỷ lệ sprint đạt mục tiêu (%) = Số sprint đạt Sprint Goal / Tổng số sprint × 100`
- `Thời gian chu kỳ = Ngày hoàn thành − Ngày bắt đầu, báo cáo theo trung vị và phân vị 85`
- `Tần suất phát hành = Số lần phát hành tới người dùng / Số tuần`
- `Tỷ lệ hạng mục từ phản hồi (%) = Số hạng mục có nguồn từ phản hồi khách hàng / Tổng số hạng mục hoàn thành × 100`

Dự ít nhất một chu kỳ đầy đủ của hai đến ba đội và hỏi thành viên vì sao họ làm từng nghi lễ. Tính các chỉ số trên theo từng đội qua 8 đến 10 sprint. Tìm rào cản bên ngoài đội như phê duyệt nhiều tầng, ngân sách cứng theo năm hoặc lịch phát hành theo quý.

### Lưu ý khi phân tích

- **Không so velocity (tốc độ tính bằng điểm ước lượng) giữa các đội**, vì đơn vị ước lượng khác nhau.
- **Scrum Guide 2020 đặt Sprint Goal là cam kết** của sprint và không nhắc tới velocity hay điểm ước lượng,[39] nên đo tỷ lệ đạt mục tiêu sprint thay cho tỷ lệ hoàn thành điểm.
- **Trung vị che phần đuôi**; phân vị 85 của thời gian chu kỳ phù hợp hơn để cam kết với các bên.
- **Agile không phải đích đến cho mọi sản phẩm**; phần cứng hoặc sản phẩm chịu quản lý chặt có thể cần mô hình kết hợp.

### Định dạng kết quả đầu ra

Biểu đồ đường thời gian chu kỳ phân vị 85 qua các sprint, có đường mục tiêu và vùng đánh dấu thời điểm thay đổi cách làm. Kèm bảng so sánh các đội và danh sách rào cản cấp tổ chức.

### Cách diễn giải kết quả

**Ví dụ minh họa** (một đội của Minh Họa, số giả định): thời gian chu kỳ phân vị 85 tăng từ 14 ngày lên đỉnh 21 ngày ở sprint 5, rồi giảm còn 10 ngày ở sprint 10 sau khi đội giới hạn việc làm song song từ sprint 6. Đội đạt mục tiêu ở 6 trên 10 sprint, tức 60%. Trong 120 hạng mục hoàn thành, 18 hạng mục có nguồn từ phản hồi khách hàng, tức 15%.

Thời gian chu kỳ giảm một nửa mà không thêm người cho thấy vấn đề trước đó là làm quá nhiều việc cùng lúc. Đội có đủ nghi lễ nhưng chỉ phát hành hai lần mỗi tháng, nên giá trị vẫn tới tay người dùng chậm hơn tốc độ làm việc. Tỷ lệ 15% hạng mục từ phản hồi cần đọc cùng PT 20 để biết vòng phản hồi đứt ở đâu.

### Tham chiếu và bối cảnh Việt Nam

- Scrum Guide 2020 quy định một sprint dài tối đa một tháng và gắn ba cam kết với ba sản phẩm của Scrum: mục tiêu sản phẩm, mục tiêu sprint và định nghĩa hoàn thành.[39]
- DORA 2025 không còn xếp hạng đội theo bốn mức mà mô tả bảy nhóm đội dựa trên tám thước đo.[27] Xem PT 18.
- Chưa tìm thấy số liệu công khai về thời gian chu kỳ hay tần suất phát hành của các đội sản phẩm tại Việt Nam.

### Bổ sung kỹ thuật 2027

Dùng biểu đồ phân tán thời gian chu kỳ theo hạng mục để nhìn thấy các điểm ngoại lai, và mô phỏng từ dữ liệu lịch sử để trả lời câu hỏi "bao giờ xong" bằng một khoảng xác suất. Tách phát hành kỹ thuật khỏi mở tính năng cho người dùng bằng cơ chế bật tắt tính năng, để phát hành thường xuyên mà không tăng rủi ro.

### Hành động cải thiện chỉ số

1. Chọn phương pháp theo loại sản phẩm thay vì áp một khung cho toàn công ty.
2. Rút ngắn khoảng cách từ hoàn thành tới khi người dùng nhận được, trước khi tối ưu nghi lễ.
3. Mời người dùng hoặc đội tiếp xúc khách hàng vào buổi đánh giá sprint.
4. Chia nhỏ hạng mục để hoàn thành trong một chu kỳ.
5. Theo dõi hành động cải tiến sau mỗi sprint như một phần của backlog.

### Mức trưởng thành

- Mức 1, sơ khai: Đủ nghi lễ nhưng phát hành theo quý.
- Mức 4, tối ưu: Phát hành thường xuyên, cải tiến được theo dõi như backlog.

## PT 18. Công nghệ hỗ trợ quản trị sản phẩm (Product Technology Analysis)

### Mục tiêu phân tích

Đánh giá bộ công cụ và nền tảng hỗ trợ quản trị và giao sản phẩm có đủ, được tích hợp, được dùng thật và tạo ra hiệu quả tương xứng với chi phí hay không. Kết quả gồm danh sách công cụ nên giữ, hợp nhất, thay thế, bỏ và các chỉ số về năng lực giao phần mềm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh sách công cụ, chi phí bản quyền | Theo công cụ, năm | Kế toán, ngân sách |
| Số tài khoản đã mua và tài khoản hoạt động | Theo công cụ, tháng | Báo cáo quản trị của từng công cụ, tài liệu |
| Luồng dữ liệu giữa các công cụ | Theo luồng | Tài liệu kiến trúc |
| Lịch sử triển khai và sự cố | Theo lần triển khai | Mã nguồn, triển khai, giám sát |
| Khảo sát người dùng nội bộ về công cụ | Theo công cụ | Khảo sát nội bộ |

### Cách tính

- `Tỷ lệ sử dụng bản quyền (%) = Số tài khoản hoạt động trong 30 ngày / Số tài khoản đã mua × 100`
- `Chi phí công cụ mỗi người mỗi năm = Tổng chi phí công cụ / Số nhân sự sản phẩm`
- `Tỷ lệ tích hợp (%) = Số luồng dữ liệu tự động / Tổng số luồng dữ liệu cần thiết giữa các công cụ × 100`
- `Tỷ lệ thay đổi gây lỗi (%) = Số lần triển khai gây sự cố / Tổng số lần triển khai × 100`
- `Tỷ lệ triển khai làm lại (%) = Số lần triển khai ngoài kế hoạch để sửa sự cố / Tổng số lần triển khai × 100`

Xếp công cụ vào các khâu khám phá, thiết kế, roadmap, phát triển, phát hành, phân tích, hỗ trợ để thấy khoảng trống và trùng lặp. Theo dấu một hạng mục từ ý tưởng tới phân tích sau ra mắt và đếm số lần dữ liệu phải nhập lại. Với sản phẩm số, tính năm chỉ số giao phần mềm của DORA: thời gian từ thay đổi tới phát hành, tần suất triển khai, thời gian khôi phục sau triển khai lỗi, tỷ lệ thay đổi gây lỗi và tỷ lệ triển khai làm lại.

### Lưu ý khi phân tích

- **Không dùng bốn mức xếp hạng thấp, trung bình, cao, tinh hoa** cho báo cáo mới; DORA đã bỏ cách phân hạng này từ năm 2025.[27]
- **Công cụ đắt nhưng ít người dùng**: tìm nguyên nhân trước khi cắt, có thể do thiếu đào tạo hoặc quy trình không yêu cầu dùng.
- **Bảng tính cá nhân phổ biến** cho thấy công cụ chính thức chưa đáp ứng nhu cầu thật.
- **Công nghệ hiện đại không tự nâng mức trưởng thành**; nếu ưu tiên và quản lý dự án còn yếu, cần sửa quy trình trước.

### Định dạng kết quả đầu ra

Thanh ngang xếp hạng tỷ lệ sử dụng bản quyền theo công cụ, có đường ngưỡng nội bộ. Kèm bản đồ công cụ theo quy trình, sơ đồ tích hợp và bảng năm chỉ số giao phần mềm.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): Minh Họa chi 2,16 tỷ đồng mỗi năm cho công cụ của 120 người, tức 18 triệu đồng mỗi người. Tỷ lệ sử dụng bản quyền là 92% với công cụ quản lý công việc và 81% với công cụ thiết kế, nhưng chỉ 44% với công cụ phân tích sản phẩm, 38% với công cụ roadmap và 27% với công cụ khảo sát. Riêng ba công cụ này có khoảng 70 tài khoản đã mua không hoạt động. Một hạng mục đi từ ý tưởng tới phân tích sau ra mắt phải nhập lại dữ liệu bốn lần.

Ba công cụ dùng ít nhất lại là ba công cụ phục vụ khám phá và phân tích, khớp với các phát hiện về kiểm chứng yếu ở nhóm A và chỉ số phù phiếm ở PT 09. Trước khi thu hồi bản quyền, cần hỏi vì sao Product Manager không tự mở công cụ phân tích: thiếu đào tạo, thiếu dữ liệu đáng tin hay không ai hỏi họ về số liệu.

### Tham chiếu và bối cảnh Việt Nam

- Báo cáo DORA 2025 mang tên "State of AI-assisted Software Development", ghi nhận 90% người trả lời dùng AI trong công việc và kết luận AI khuếch đại điểm mạnh lẫn điểm yếu sẵn có.[27][28]
- Cũng theo DORA 2025, quan hệ giữa việc dùng AI và thông lượng chuyển từ âm năm 2024 sang dương năm 2025, nhưng độ bất ổn khi giao hàng vẫn tăng theo.[27]
- Chưa tìm thấy khảo sát công khai tương đương về năng lực giao phần mềm của doanh nghiệp Việt Nam.

### Bổ sung kỹ thuật 2027

Gắn mỗi công cụ AI mới với một vấn đề, một chỉ số và một thời hạn đánh giá, có người kiểm tra kết quả. Theo dõi tỷ lệ triển khai làm lại song song với tần suất triển khai, vì AI có thể tăng số lần phát hành nhưng cũng tăng số lần phải sửa.

### Hành động cải thiện chỉ số

1. Hợp nhất công cụ trùng chức năng và quy định một nguồn dữ liệu chính cho mỗi loại thông tin.
2. Tự động hóa trước những luồng dữ liệu đang bị nhập lại nhiều nhất.
3. Rà soát bản quyền mỗi quý và thu hồi tài khoản không hoạt động sau khi đã tìm hiểu nguyên nhân.
4. Đào tạo theo tình huống công việc thay vì theo tính năng của công cụ.
5. Báo cáo năm chỉ số giao phần mềm theo xu hướng của chính đội, không theo bảng xếp hạng.

### Mức trưởng thành

- Mức 1, sơ khai: Công cụ trùng nhau, dữ liệu nhập tay.
- Mức 4, tối ưu: Công cụ nối thông, theo dõi năm chỉ số giao phần mềm.

## PT 19. Trải nghiệm người dùng (User Experience Analysis)

### Mục tiêu phân tích

Đánh giá sản phẩm có dễ dùng, dễ tiếp cận, và trải nghiệm người dùng có được đưa vào quy trình giao sản phẩm một cách đều đặn hay không. Kết quả chỉ ra người dùng bỏ cuộc ở bước nào của tác vụ quan trọng nhất và vì sao.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Luồng thao tác, điểm bỏ dở | Theo bước, phiên | Phân tích sản phẩm |
| Kết quả kiểm thử khả năng sử dụng | Theo tác vụ, người tham gia | Nghiên cứu người dùng |
| Điểm khảo sát tính dễ dùng | Theo người trả lời | Khảo sát |
| Yêu cầu hỗ trợ liên quan tới trải nghiệm | Theo chủ đề | Hỗ trợ khách hàng |
| Kết quả kiểm tra khả năng tiếp cận | Theo tiêu chí | Thiết kế, tài liệu |

### Cách tính

- `Tỷ lệ hoàn thành tác vụ (%) = Số lần hoàn thành thành công / Tổng số lần thử × 100`
- `Tỷ lệ bỏ dở tại bước (%) = Số người rời ở bước đó / Số người vào bước đó × 100`
- `Điểm SUS (System Usability Scale) = 2,5 × (Tổng (điểm câu lẻ − 1) + Tổng (5 − điểm câu chẵn))`

SUS là thang đo tính dễ dùng gồm mười câu hỏi, cho điểm từ 0 tới 100. Xác định ba đến năm tác vụ quan trọng nhất, kiểm thử với người dùng đại diện cho từng phân khúc, rồi dựng phễu từng tác vụ từ dữ liệu hành vi. Đối chiếu sản phẩm số với WCAG 2.2 mức AA.

### Lưu ý khi phân tích

- **Điểm SUS không phải tỷ lệ phần trăm**; 68 là điểm trung bình, ứng với phân vị 50.[38]
- **Người dùng cho điểm hài lòng cao nhưng hoàn thành tác vụ thấp** thường đang tự trách mình; tin dữ liệu hành vi hơn.
- **Dữ liệu hành vi cho biết rời ở đâu**, nghiên cứu định tính mới cho biết vì sao; cần cả hai trước khi thiết kế lại.
- **Kiểm thử với vài người** phù hợp để tìm lỗi trong vòng lặp nhanh, không dùng để ước lượng tỷ lệ.

### Định dạng kết quả đầu ra

Phễu từng tác vụ, đánh dấu bước mất nhiều người nhất. Kèm bảng tác vụ chính (tỷ lệ hoàn thành, thời gian, số lỗi), danh sách vấn đề xếp hạng theo tần suất và mức nghiêm trọng, và bảng tuân thủ khả năng tiếp cận.

### Cách diễn giải kết quả

**Ví dụ minh họa** (tác vụ mở tài khoản ví của Minh Họa, số giả định): trong 1.000 người bắt đầu, 780 người nhập xong thông tin, 520 người qua bước xác thực khuôn mặt và 470 người hoàn tất, tỷ lệ hoàn thành 47%. Tỷ lệ bỏ dở tại bước xác thực là 33%. Điểm SUS của luồng này là 61.

Bước xác thực làm mất 260 người, nhiều hơn bất kỳ bước nào khác. Quan sát trực tiếp cho thấy người dùng lớn tuổi không hiểu hướng dẫn xoay mặt và ánh sáng trong nhà không đủ. Điểm 61 thuộc hạng D theo thang phân hạng của Sauro và Lewis, và nằm trong vùng "cận biên" theo cách phân loại của Bangor.[38]

### Tham chiếu và bối cảnh Việt Nam

- Thang phân hạng SUS: A+ từ 84,1, A từ 80,8, B từ 74,1, C từ 65,0 tới 71,0, D từ 51,7 tới 62,6, F dưới 51,7.[38]
- WCAG 2.2 là khuyến nghị hiện hành của W3C với ba mức A, AA, AAA và chín tiêu chí mới so với bản 2.1.[36]
- Tỷ lệ người dân có tài khoản ngân hàng đạt gần 89%,[12] nghĩa là sản phẩm tài chính số phải phục vụ được cả người lớn tuổi và người ít quen công nghệ.

### Bổ sung kỹ thuật 2027

Dùng thêm thang một câu hỏi về độ dễ ngay sau mỗi tác vụ để đo liên tục trong sản phẩm, bên cạnh SUS đo định kỳ. Với ứng dụng web, theo dõi tốc độ tải, độ trễ tương tác và độ ổn định giao diện trên thiết bị thật của người dùng (ngưỡng tham chiếu ở PT 29), vì tốc độ là một phần của trải nghiệm.

### Hành động cải thiện chỉ số

1. Đặt mục tiêu trải nghiệm cho các tác vụ quan trọng nhất và theo dõi như chỉ số kinh doanh.
2. Kiểm thử khả năng sử dụng theo lịch cố định, không chờ dự án lớn.
3. Xây hệ thống thiết kế dùng chung để giữ nhất quán và tăng tốc.
4. Thêm tiêu chí trải nghiệm và khả năng tiếp cận vào điều kiện hoàn thành.
5. Nối dữ liệu hỗ trợ khách hàng với backlog về trải nghiệm.

### Mức trưởng thành

- Mức 1, sơ khai: Kiểm thử với người dùng khi có khiếu nại.
- Mức 4, tối ưu: Tác vụ chính có mục tiêu trải nghiệm, kiểm thử theo lịch.
