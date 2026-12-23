# Nhóm A. Khám phá sản phẩm

**Câu hỏi cốt lõi:** Doanh nghiệp có biết nên xây gì, cho ai và vì sao không?

Bốn phân tích trong nhóm này trả lời câu hỏi: chiến lược sản phẩm có rõ và có được cấp nguồn lực không, doanh nghiệp hiểu thị trường tới đâu, ý tưởng được sinh ra và chọn lọc thế nào, và những bên có ảnh hưởng tới sản phẩm có được hỏi ý kiến đúng lúc không. Đây là nhóm nền tảng: nếu khâu khám phá (product discovery) chọn sai việc, mọi nỗ lực phát triển và giao hàng phía sau chỉ làm ra đúng một thứ không ai cần.

**Trong file này** (đọc riêng một mục: `awk '/^## PT 01\./{f=1;print;next} /^## /{f=0} f' FILE`)

- PT 01. Chiến lược sản phẩm (Product Strategy Analysis)
- PT 02. Nghiên cứu thị trường (Market Analysis Assessment)
- PT 03. Quản trị ý tưởng (Idea Management Analysis)
- PT 04. Bản đồ bên liên quan (Stakeholder Mapping Analysis)

## Cây chỉ số nhóm A

```
Giá trị kỳ vọng của danh mục ý tưởng
├─ [ ] Số ý tưởng đủ điều kiện
│  ├─ [ ] Ý tưởng ghi nhận (PT 03)
│  └─ [×] Tỷ lệ qua sàng lọc (PT 03)
└─ [×] Giá trị kỳ vọng mỗi ý tưởng
   ├─ [ ] Giá trị nếu thành công (PT 02)
   └─ [×] Xác suất thành công (PT 03, 04)
```

Yếu tố bao quanh, không nằm trong công thức: Nguồn lực gắn chiến lược (PT 01); Hiểu biết thị trường (PT 02); Tham vấn đúng lúc (PT 04).

Gốc của cây là **giá trị kỳ vọng của danh mục ý tưởng**, tức tổng giá trị mà các ý tưởng đang được theo đuổi có thể mang lại sau khi tính tới khả năng thất bại. Chỉ số này bằng **số ý tưởng đủ điều kiện × giá trị kỳ vọng mỗi ý tưởng**. Số ý tưởng đủ điều kiện bằng số ý tưởng ghi nhận nhân tỷ lệ qua sàng lọc (PT 03). Giá trị kỳ vọng mỗi ý tưởng bằng giá trị nếu thành công, phụ thuộc quy mô thị trường (PT 02), nhân xác suất thành công, phụ thuộc mức kiểm chứng trước đầu tư và việc tham vấn đúng lúc (PT 03, 04). Ba yếu tố bao quanh không nằm trong công thức nhưng quyết định cây có đáng tin không: nguồn lực có đi theo chiến lược, hiểu biết thị trường có dựa trên bằng chứng, và các bên liên quan có được hỏi sớm.

**Ví dụ truy vết (minh họa).** Giá trị kỳ vọng của danh mục ý tưởng tại Công ty Sản phẩm số Minh Họa giảm từ 12 tỷ đồng xuống 7,65 tỷ đồng dù số ý tưởng ghi nhận tăng từ 200 lên 240. Đi xuống cây, số ý tưởng đủ điều kiện tăng từ 30 lên 34 (tỷ lệ qua sàng lọc 15% và 14,2%). Giá trị kỳ vọng mỗi ý tưởng lại giảm từ 0,4 tỷ đồng (1,6 tỷ × 25%) xuống 0,225 tỷ đồng (1,5 tỷ × 15%). Phần giảm chủ yếu nằm ở xác suất thành công: tỷ lệ ý tưởng được kiểm chứng trước khi đầu tư giảm từ 60% xuống 29%. Kết luận: việc cần làm là siết khâu kiểm chứng (PT 03), không phải thu thêm ý tưởng.

## PT 01. Chiến lược sản phẩm (Product Strategy Analysis)

### Mục tiêu phân tích

Kiểm tra tầm nhìn và chiến lược sản phẩm có rõ ràng, gắn với mục tiêu kinh doanh và được chuyển thành ngân sách, nhân sự thật hay không. Kết quả cho biết bao nhiêu phần nguồn lực đang phục vụ chiến lược, và chiến lược được điều chỉnh nhanh tới đâu khi thị trường thay đổi.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Tầm nhìn, chiến lược, mục tiêu sản phẩm | Theo sản phẩm, năm | Tài liệu chiến lược, biên bản |
| Mục tiêu kinh doanh cấp công ty | Theo năm, quý | Tài liệu kế hoạch năm |
| Danh sách sáng kiến kèm ngân sách, số người | Theo sáng kiến, quý | Roadmap, kế toán, ngân sách |
| Lịch sử điều chỉnh chiến lược | Ngày, lý do, người quyết định | Biên bản họp ban điều hành |
| Doanh thu, lợi nhuận theo sản phẩm | Theo sản phẩm, tháng | Kho dữ liệu, kế toán |

### Cách tính

- `Tỷ lệ nguồn lực gắn chiến lược (%) = Ngân sách của các sáng kiến gắn mục tiêu chiến lược / Tổng ngân sách sản phẩm × 100`
- `Thời gian phản ứng chiến lược (ngày) = Ngày điều chỉnh chiến lược − Ngày nhận biết biến động`
- `Mức thấu hiểu tầm nhìn (%) = Số người phát biểu đúng ý chính / Số người được hỏi × 100`

Lập ma trận mục tiêu công ty × mục tiêu sản phẩm, đánh dấu ô trống. Gán mỗi sáng kiến vào một mục tiêu chính và một loại đầu tư (sản phẩm cốt lõi, mở rộng lân cận, đặt cược mới), rồi cộng ngân sách theo từng nhóm. Hỏi 10 đến 15 người ở các phòng ban tự phát biểu tầm nhìn và so với văn bản chính thức.

### Lưu ý khi phân tích

- **Gắn nhãn sau khi đã quyết** làm tỷ lệ đẹp giả tạo; yêu cầu mỗi sáng kiến ghi lý do cụ thể, không chỉ tên mục tiêu.
- **Ngân sách không gồm lương** sẽ bỏ sót phần lớn chi phí của đội sản phẩm; quy đổi số người sang tiền.
- **Chiến lược đổi quá thường xuyên** cũng đáng lo như không bao giờ đổi; đọc lý do của từng lần điều chỉnh.
- **Ngưỡng tỷ lệ** không có chuẩn công bố; so với tỷ lệ mục tiêu do ban điều hành tự đặt và xu hướng qua các quý.

### Định dạng kết quả đầu ra

Thanh xếp chồng đặt tỷ lệ mục tiêu cạnh phân bổ thực tế theo loại đầu tư, có thêm phần "không gắn mục tiêu". Kèm ma trận mục tiêu và dòng thời gian các lần điều chỉnh chiến lược.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Sản phẩm số Minh Họa, số giả định): ngân sách sản phẩm 12 tháng là 60 tỷ đồng, trong đó 43,2 tỷ đồng gắn với mục tiêu chiến lược, tức 72%. Phần còn lại, 16,8 tỷ đồng (28%), là yêu cầu lẻ của khách hàng lớn và việc phát sinh. Trong 12 người được hỏi, 5 người phát biểu đúng ý chính của tầm nhìn, tức 42%.

Ban điều hành đặt tỷ lệ 70% cho sản phẩm cốt lõi, 20% cho mở rộng lân cận và 10% cho đặt cược mới, nhưng thực tế chỉ có 9% và 5% cho hai nhóm sau. Phần nguồn lực bị rút khỏi tăng trưởng dài hạn đã chảy sang việc không gắn mục tiêu. Tài liệu chiến lược tốt nhưng mức thấu hiểu 42% cho thấy thêm một vấn đề truyền thông, tách biệt với vấn đề phân bổ.

### Tham chiếu và bối cảnh Việt Nam

- Chưa tìm thấy số liệu công khai về tỷ lệ nguồn lực gắn chiến lược của đội sản phẩm tại Việt Nam; đây là chỉ số nội bộ.
- Vốn đầu tư mạo hiểm năm 2025 tăng lên 509 triệu USD nhưng tập trung vào ít thương vụ hơn,[22] nên nhà đầu tư kỳ vọng doanh nghiệp giải trình rõ tiền đi vào đâu.
- DORA 2025 kết luận AI khuếch đại điểm mạnh lẫn điểm yếu sẵn có của tổ chức:[28] chiến lược mơ hồ cộng với AI sẽ tạo ra nhiều việc không gắn mục tiêu hơn, nhanh hơn.

### Bổ sung kỹ thuật 2027

Gắn mã mục tiêu vào từng hạng mục trong phần mềm quản lý công việc để tỷ lệ nguồn lực gắn chiến lược được tính tự động từ giờ công, thay vì kiểm kê thủ công mỗi năm. Kiểm tra chiến lược theo ba thành phần: chẩn đoán vấn đề, chính sách định hướng và chuỗi hành động nhất quán; thiếu một thành phần thì văn bản mới chỉ là danh sách mong muốn.

### Hành động cải thiện chỉ số

1. Viết lại tầm nhìn trên một trang, gồm khách hàng mục tiêu, vấn đề, điểm khác biệt và thước đo thành công.
2. Yêu cầu mọi sáng kiến ghi mục tiêu chiến lược mà nó phục vụ trước khi được cấp ngân sách.
3. Dừng hoặc thu nhỏ sáng kiến không gắn mục tiêu, chuyển nguồn lực sang khoảng trống đã phát hiện.
4. Rà soát chiến lược hằng quý, kèm danh sách tín hiệu kích hoạt rà soát đột xuất.
5. Đo lại mức thấu hiểu tầm nhìn sau mỗi lần cập nhật chiến lược.

### Mức trưởng thành

- Mức 1, sơ khai: Có tài liệu tầm nhìn nhưng ít người biết; ngân sách chia theo thói quen.
- Mức 4, tối ưu: Mọi sáng kiến gắn mục tiêu; chiến lược được rà soát hằng quý bằng dữ liệu.

## PT 02. Nghiên cứu thị trường (Market Analysis Assessment)

### Mục tiêu phân tích

Đánh giá doanh nghiệp hiểu thị trường, đối thủ, phân khúc khách hàng và xu hướng sâu tới đâu, và hiểu biết đó có thật sự định hướng quyết định sản phẩm hay không. Kết quả chỉ ra quyết định lớn nào đang dựa trên giả định chưa kiểm chứng.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Báo cáo nghiên cứu thị trường, đối thủ | Theo báo cáo, ngày, phương pháp | Tài liệu nghiên cứu, báo cáo ngành |
| Giả định ước tính quy mô thị trường | Theo phân khúc | Tài liệu kế hoạch, thống kê bên ngoài |
| Dữ liệu khách hàng: đặc điểm, hành vi, doanh thu | Theo khách hàng, tháng | CRM, phân tích sản phẩm |
| Kết quả phỏng vấn, khảo sát khách hàng | Theo cuộc phỏng vấn | Khảo sát, nghiên cứu người dùng |
| Thắng, thua đơn hàng và lý do rời bỏ | Theo cơ hội | CRM, bán hàng |

### Cách tính

- `Tổng thị trường, TAM (Total Addressable Market), tính từ dưới lên = Số khách hàng tiềm năng × Doanh thu bình quân mỗi khách hàng mỗi năm`
- `Thị trường phục vụ được, SAM (Serviceable Available Market) = TAM × Tỷ lệ khách hàng mà sản phẩm và kênh hiện tại phục vụ được`
- `Phần thị trường giành được, SOM (Serviceable Obtainable Market) = SAM × Tỷ lệ thị phần có thể đạt trong kỳ kế hoạch`
- `Tỷ lệ nghiên cứu được sử dụng (%) = Số nghiên cứu dẫn tới ít nhất một quyết định / Tổng số nghiên cứu × 100`
- `Sai lệch dự báo (%) = (Dự báo − Thực tế) / Thực tế × 100`

Tính TAM theo hai hướng độc lập, từ dưới lên bằng số khách hàng và từ trên xuống bằng số liệu ngành, rồi lập bảng độ nhạy cho ba giả định lớn nhất.

### Lưu ý khi phân tích

- **Hai cách tính chênh nhau** là bình thường; điều cần biết là giả định nào tạo ra chênh lệch, không có ngưỡng chênh lệch chuẩn.
- **Số liệu thị trường khác nhau theo nguồn**; ghi rõ nguồn và dùng một nguồn nhất quán theo thời gian.
- **Phân khúc chỉ theo nhân khẩu học**, không khác nhau về hành vi hay lợi nhuận, thường không giúp gì cho thiết kế sản phẩm.
- **Khách hàng đã rời đi** hiếm khi có mặt trong khảo sát; cần nguồn riêng.

### Định dạng kết quả đầu ra

Phễu TAM, SAM, SOM kèm bảng giả định và bảng độ nhạy. Thêm bảng kiểm kê nghiên cứu và quyết định liên quan, bảng so sánh đối thủ theo tính năng, giá và phân khúc.

### Cách diễn giải kết quả

**Ví dụ minh họa** (mảng phần mềm bán hàng của Minh Họa, số giả định): 1,2 triệu cửa hàng và hộ kinh doanh mục tiêu × 2,4 triệu đồng mỗi năm cho TAM 2.880 tỷ đồng. Sản phẩm và kênh hiện tại phục vụ được 35%, nên SAM là 1.008 tỷ đồng. Với tỷ lệ thị phần có thể đạt 8% trong ba năm, SOM khoảng 81 tỷ đồng, bằng 2,8% TAM. Cách tính từ trên xuống cho 3.400 tỷ đồng, cao hơn 18%.

Khoảng cách giữa 2.880 tỷ và 81 tỷ đồng là thông tin quan trọng nhất: kế hoạch doanh thu phải bám SOM, không bám TAM. Bảng độ nhạy cho thấy nếu số cửa hàng mục tiêu thấp hơn 25%, TAM còn 2.160 tỷ đồng, nên giả định về số cửa hàng cần được kiểm chứng trước giả định về giá. Trong 14 nghiên cứu của năm qua, chỉ 5 nghiên cứu dẫn tới quyết định, tức 36%: vấn đề nằm ở kết nối giữa nghiên cứu và quyết định, không ở ngân sách nghiên cứu.

### Tham chiếu và bối cảnh Việt Nam

- Kinh tế số Việt Nam dự kiến đạt 49 tỷ USD GMV năm 2026, trong đó thương mại điện tử 32 tỷ USD.[1][2] Đây là số để tính từ trên xuống, không phải doanh thu của nền tảng.
- Có thể đối chiếu số khách hàng tiềm năng với các mốc công bố: khoảng 613.800 gian hàng hoạt động trên bốn sàn trong nửa đầu năm 2026,[6] hơn 500.000 doanh nghiệp, tiểu thương kết nối với MoMo.[21]
- Các nguồn đo cùng một thị trường có thể lệch xa: thương mại điện tử nửa đầu năm 2026 tăng 44,11% theo Metric nhưng 19% theo YouNet ECI.[6][8]

### Bổ sung kỹ thuật 2027

Định nghĩa thị trường theo công việc khách hàng cần hoàn thành (Jobs-to-be-Done) thay cho danh mục sản phẩm, để nhìn thấy cả giải pháp thay thế như sổ tay hay bảng tính. Dùng dữ liệu hành vi trong sản phẩm để phân khúc theo nhu cầu và giá trị, rồi kiểm chứng bằng dữ liệu mua hàng.

### Hành động cải thiện chỉ số

1. Gắn mỗi nghiên cứu với một quyết định cụ thể sắp phải đưa ra trước khi cấp ngân sách.
2. Chuẩn hóa mô hình TAM, SAM, SOM với giả định công khai và người chịu trách nhiệm cập nhật.
3. Xây hồ sơ đối thủ dùng chung, cập nhật hằng tháng với đầu vào từ đội bán hàng.
4. Duy trì nhịp phỏng vấn khách hàng cố định hằng tuần cho từng Product Manager.
5. So dự báo thị trường cũ với thực tế mỗi năm để biết dự báo thường lệch theo hướng nào.

### Mức trưởng thành

- Mức 1, sơ khai: Quy mô thị trường là một con số không có giả định.
- Mức 4, tối ưu: Mô hình giả định công khai, so dự báo với thực tế mỗi năm.

## PT 03. Quản trị ý tưởng (Idea Management Analysis)

### Mục tiêu phân tích

Đánh giá cách doanh nghiệp tạo ra, ghi nhận, sàng lọc và chọn ý tưởng sản phẩm. Kết quả cho biết ý tưởng tốt đang bị mất ở khâu nào, việc lựa chọn có công bằng giữa các nguồn không, và ý tưởng có được kiểm chứng trước khi nhận đủ nguồn lực không.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh sách ý tưởng: ngày gửi, nguồn, trạng thái | Theo ý tưởng, 12-24 tháng | Kho ý tưởng, roadmap |
| Ngày ra quyết định, lý do chọn hoặc loại | Theo ý tưởng | Kho ý tưởng, biên bản |
| Tiêu chí và điểm chấm | Theo ý tưởng, người chấm | Kho ý tưởng |
| Hồ sơ kiểm chứng: prototype, thử nghiệm giả định | Theo ý tưởng | Thiết kế, nghiên cứu người dùng |
| Kết quả sau ra mắt | Theo tính năng | Phân tích sản phẩm |

### Cách tính

- `Tỷ lệ chuyển đổi giai đoạn (%) = Số ý tưởng vào giai đoạn sau / Số ý tưởng ở giai đoạn trước × 100`
- `Tỷ lệ được chọn theo nguồn (%) = Số ý tưởng được chọn của nguồn / Số ý tưởng nguồn đó gửi × 100`
- `Thời gian ra quyết định trung vị = Trung vị của (Ngày có quyết định − Ngày ghi nhận)`
- `Tỷ lệ kiểm chứng trước đầu tư (%) = Số ý tưởng đã kiểm chứng giả định trước khi phát triển / Số ý tưởng vào phát triển × 100`

Theo dấu 5 đến 10 ý tưởng từ lúc xuất hiện tới lúc ra mắt hoặc bị loại để vẽ quy trình thực tế. Dựng phễu theo các giai đoạn ghi nhận, đánh giá, kiểm chứng, phát triển, ra mắt. Cho hai người chấm độc lập cùng 10 ý tưởng để kiểm tra tiêu chí có cho kết quả nhất quán không.

### Lưu ý khi phân tích

- **Ý tưởng không được ghi nhận** không xuất hiện trong phễu; hỏi thêm các phòng ban về ý tưởng "nói miệng".
- **Tỷ lệ chuyển đổi gần 100%** ở khâu đánh giá nghĩa là khâu đó không sàng lọc gì.
- **So tỷ lệ được chọn giữa các nguồn** phải đi cùng chất lượng kết quả sau ra mắt, nếu không sẽ kết luận vội về thiên lệch.
- **Người đề xuất tự chấm điểm** làm điểm số bị đẩy cao.

### Định dạng kết quả đầu ra

Thanh ngang xếp hạng tỷ lệ được chọn theo nguồn, có đường bình quân. Kèm phễu ý tưởng với tỷ lệ chuyển đổi và thời gian chờ ở từng giai đoạn.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): trong 12 tháng có 240 ý tưởng được ghi nhận, 34 ý tưởng được chọn vào kiểm chứng, tức 14,2%. Ý tưởng của lãnh đạo có tỷ lệ được chọn 45% (9 trên 20), còn của chăm sóc khách hàng là 6% (4 trên 70). Có 14 ý tưởng vào phát triển, trong đó 4 ý tưởng đã kiểm chứng giả định với người dùng, tức 29%. Thời gian ra quyết định trung vị là 47 ngày.

Một nguồn có tỷ lệ được chọn gấp hơn ba lần bình quân là tín hiệu cần kiểm tra thiên lệch theo cấp bậc. Khi đối chiếu kết quả sau ra mắt, các tính năng xuất phát từ lãnh đạo không có mức sử dụng cao hơn, nên chênh lệch không giải thích được bằng chất lượng. Chăm sóc khách hàng gửi nhiều ý tưởng nhất nhưng gần như không được chọn, và 47 ngày chờ khiến người gửi ngừng góp ý.

### Tham chiếu và bối cảnh Việt Nam

- Theo Pendo, ở sản phẩm trung bình chỉ 6,4% số tính năng tạo ra 80% lượt click, và ở nhóm 10% sản phẩm tốt nhất là 15,6%.[31] Đây là số liệu của nhà cung cấp công cụ, không công bố cỡ mẫu, nhưng cho thấy cái giá của việc chọn ý tưởng thiếu kiểm chứng.
- Chưa tìm thấy số liệu công khai về tỷ lệ chuyển đổi ý tưởng hay tỷ lệ kiểm chứng trước đầu tư tại Việt Nam.

### Bổ sung kỹ thuật 2027

Sắp ý tưởng theo cây cơ hội - giải pháp (opportunity solution tree): kết quả cần đạt ở gốc, cơ hội từ phỏng vấn khách hàng ở tầng giữa, giải pháp và thử nghiệm giả định ở tầng dưới. Dùng mô hình ngôn ngữ lớn (LLM, Large Language Model) để gom các ý tưởng trùng nhau từ nhiều kênh, có người kiểm tra mẫu ngẫu nhiên.

### Hành động cải thiện chỉ số

1. Lập một kho ý tưởng duy nhất, mọi phòng ban đều gửi được, trạng thái công khai.
2. Ban hành bộ tiêu chí ngắn gồm giá trị cho người dùng, giá trị kinh doanh, độ khả thi và mức khớp chiến lược.
3. Cam kết thời hạn phản hồi cho mỗi ý tưởng và luôn ghi lý do khi từ chối.
4. Bắt buộc có bằng chứng kiểm chứng tối thiểu trước khi chuyển sang phát triển.
5. So kết quả thực tế với điểm chấm ban đầu mỗi nửa năm để tinh chỉnh tiêu chí.

### Mức trưởng thành

- Mức 1, sơ khai: Ý tưởng nằm rải rác, người có chức vụ quyết định.
- Mức 4, tối ưu: Một kho ý tưởng, tiêu chí chung, bắt buộc kiểm chứng trước đầu tư.

## PT 04. Bản đồ bên liên quan (Stakeholder Mapping Analysis)

### Mục tiêu phân tích

Kiểm tra doanh nghiệp đã xác định đủ các bên liên quan của sản phẩm chưa, có hiểu nhu cầu và mức ảnh hưởng của họ không, và có đưa ý kiến của họ vào quyết định đúng thời điểm không. Kết quả chỉ ra bên nào có ảnh hưởng cao nhưng đang được hỏi quá muộn.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Danh sách bên liên quan, vai trò, mức ảnh hưởng | Theo sản phẩm | Tài liệu dự án |
| Lịch sử tương tác: họp, khảo sát, bản tin | Theo bên, tháng | Biên bản, tài liệu |
| Nhật ký quyết định sản phẩm, người tham gia | Theo quyết định | Roadmap, biên bản |
| Thay đổi phạm vi, chậm trễ do bên liên quan | Theo hạng mục | Quản lý công việc |
| Khảo sát hài lòng của các phòng ban | Theo phòng ban, nửa năm | Khảo sát nội bộ |

### Cách tính

- `Độ phủ nhận diện (%) = Số bên liên quan đã có trong bản đồ / Tổng số bên liên quan xác định được × 100`
- `Tỷ lệ ý kiến được phản hồi (%) = Số ý kiến được tiếp thu hoặc từ chối kèm lý do / Tổng số ý kiến ghi nhận × 100`
- `Số thay đổi phạm vi do tham vấn muộn = Số lần phạm vi thay đổi vì một bên được hỏi sau khi đã chốt đặc tả`

Tự liệt kê độc lập bên liên quan nội bộ và bên ngoài, rồi so với danh sách của doanh nghiệp. Xếp từng bên theo mức ảnh hưởng và mức quan tâm thành bốn nhóm: quản lý sát sao, giữ hài lòng, giữ thông tin, theo dõi.

### Lưu ý khi phân tích

- **Điểm ảnh hưởng và quan tâm là đánh giá chủ quan**; cho ít nhất hai người chấm và ghi lại lý do.
- **Bên ngoài** như cơ quan quản lý, đối tác thanh toán thường bị bỏ sót vì không có mặt trong sơ đồ tổ chức.

### Định dạng kết quả đầu ra

Ma trận bốn ô đặt từng bên theo mức ảnh hưởng và mức được tham vấn hiện tại. Kèm bảng khoảng cách giữa tương tác cần có và tương tác thực tế, cùng danh sách thay đổi phạm vi do tham vấn muộn.

### Cách diễn giải kết quả

**Ví dụ minh họa** (số giả định): bản đồ của Minh Họa có 11 trên 14 bên liên quan xác định được, độ phủ 79%. Trong 80 ý kiến được ghi nhận quanh 10 quyết định lớn, 46 ý kiến có phản hồi kèm lý do, tức 57,5%. Trong 12 tháng có 5 lần đổi phạm vi do tham vấn muộn, 3 lần từ pháp chế.

Pháp chế và chăm sóc khách hàng nằm ở ô "ảnh hưởng cao, tham vấn ít". Ba lần đổi phạm vi từ pháp chế đều rơi vào tính năng có xử lý dữ liệu cá nhân, tốn tổng cộng khoảng 90 ngày công làm lại.

### Tham chiếu và bối cảnh Việt Nam

- Luật Bảo vệ dữ liệu cá nhân có hiệu lực từ 1/1/2026[25] và Luật Trí tuệ nhân tạo từ 1/3/2026,[26] nên pháp chế là bên phải có mặt từ khâu khám phá với mọi tính năng thu thập dữ liệu người dùng hoặc dùng AI.
- Chưa tìm thấy số liệu công khai về mức tham vấn bên liên quan trong đội sản phẩm tại Việt Nam.

### Bổ sung kỹ thuật 2027

Phân vai cho từng loại quyết định theo mô hình RACI (Responsible, Accountable, Consulted, Informed: thực hiện, chịu trách nhiệm, tham vấn, được thông báo) và lưu ngay trong nhật ký quyết định.

### Hành động cải thiện chỉ số

1. Lập bản đồ bên liên quan cho từng sản phẩm lớn và cập nhật ở mỗi cột mốc.
2. Đưa pháp chế, tài chính và chăm sóc khách hàng vào từ khâu khám phá với sản phẩm có rủi ro cao.
3. Ghi nhật ký ý kiến kèm phản hồi, và khảo sát các phòng ban hai lần mỗi năm.

### Mức trưởng thành

- Mức 1, sơ khai: Các bên được hỏi khi đã gần ra mắt.
- Mức 4, tối ưu: Phân vai rõ theo loại quyết định, tham vấn từ khâu khám phá.
