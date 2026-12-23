# Phương pháp, hệ thống dữ liệu và cách so sánh

32 phân tích không đứng riêng lẻ. Mỗi phân tích bắt đầu từ một câu hỏi kinh doanh, lấy dữ liệu từ một hệ thống cụ thể của đội sản phẩm, đi qua một chỉ số đã thống nhất định nghĩa, và chỉ có ý nghĩa khi được đặt cạnh một mốc so sánh phù hợp.

Khung gồm bảy nhóm. Năm nhóm đầu đi theo vòng đời của một sản phẩm: khám phá điều nên xây (nhóm A), xây đúng (nhóm B), sắp thứ tự ưu tiên (nhóm C), giao tới người dùng (nhóm D) và học từ dữ liệu sau ra mắt (nhóm E). Hai nhóm sau bổ sung góc nhìn thị trường (nhóm F: khách hàng, cạnh tranh, tăng trưởng) và góc nhìn doanh nghiệp (nhóm G: tài chính, độ tin cậy, năng lực đội, AI, dữ liệu). Mỗi file nhóm mở đầu bằng một **cây chỉ số riêng cho nhóm đó**. Các nhóm còn liên kết chéo: nghiên cứu thị trường yếu (nhóm A) dẫn tới đặc tả sai (nhóm B), làm lại nhiều (nhóm D) và tỷ lệ sử dụng tính năng thấp (nhóm E).

### Dữ liệu của đội sản phẩm nằm ở những hệ thống nào?

Mỗi chỉ số trong tài liệu lấy dữ liệu từ một hoặc vài hệ thống dưới đây; ở doanh nghiệp nhỏ, một số "hệ thống" vẫn là bảng tính.

| Hệ thống | Vai trò | Dữ liệu điển hình |
|---|---|---|
| Phân tích sản phẩm | Ghi nhận hành vi người dùng trong sản phẩm | Sự kiện sử dụng, phễu, cohort, mức sử dụng tính năng |
| Thử nghiệm, bật tắt tính năng | Chia nhóm ngẫu nhiên và phát hành từng phần | Nhóm thử, nhóm đối chứng, kết quả thử nghiệm |
| Kho dữ liệu, báo cáo | Gom dữ liệu từ nhiều nguồn, tính chỉ số dùng chung | Bảng tổng hợp, định nghĩa chỉ số, dashboard |
| Quản lý công việc | Theo dõi backlog, sprint, lỗi | Ngày bắt đầu, ngày xong, trạng thái chờ, phụ thuộc |
| Roadmap, kho ý tưởng | Lưu ý tưởng, điểm ưu tiên, kế hoạch | Ý tưởng, nguồn, điểm số, hạng mục roadmap |
| Thiết kế, nghiên cứu người dùng | Lưu prototype, kết quả kiểm thử, phỏng vấn | Phát hiện nghiên cứu, số vòng thiết kế |
| Hỗ trợ khách hàng | Tiếp nhận yêu cầu, khiếu nại | Phiếu hỗ trợ, chủ đề, thời gian xử lý |
| Bán hàng, khách hàng (CRM) | Quản lý quan hệ khách hàng, cơ hội, hợp đồng | Thắng, thua đơn hàng, lý do, chiết khấu |
| Thanh toán, tính cước | Ghi nhận giao dịch, thuê bao | Giá niêm yết, giá thực thu, gia hạn, hủy |
| Kế toán, tài chính | Ghi nhận doanh thu, chi phí, ngân sách | Chi phí theo sáng kiến, giá vốn |
| Mã nguồn, triển khai, giám sát | Quản lý phát hành và sự cố | Số lần triển khai, sự cố, thời gian khôi phục |
| Pháp chế, tuân thủ | Theo dõi nghĩa vụ và rủi ro | Danh mục nghĩa vụ, phát hiện kiểm toán |

*Các hệ thống chứa dữ liệu của đội sản phẩm.*

### Quy trình phân tích: bản rút gọn và thực tế

Để 32 phân tích dễ theo dõi, tài liệu trình bày mỗi phân tích theo một trình tự rút gọn gồm năm việc:

1. **Đặt câu hỏi kinh doanh.** Ví dụ: "Vì sao số người dùng hoạt động tháng này giảm dù số lượt cài đặt tăng?" thay vì "Làm báo cáo người dùng".
2. **Thống nhất chỉ số và định nghĩa.** Thế nào là người dùng hoạt động, kích hoạt tính từ hành động nào, giữ chân đo theo đúng ngày hay theo khoảng ngày; đây là nguồn gốc của phần lớn các cuộc tranh luận "số của ai đúng".
3. **Chuẩn bị dữ liệu** từ công cụ phân tích sản phẩm, hệ thống tính cước, quản lý công việc và hỗ trợ khách hàng, rồi nối chúng bằng mã người dùng và mã tính năng.
4. **Tách nhân tố** theo cây chỉ số, so với kỳ trước, kế hoạch và nhóm tham chiếu.
5. **Diễn giải thành hành động**, có người phụ trách và thời hạn, gắn với chu kỳ lập kế hoạch của đội.

### Ba loại so sánh giúp một con số có ý nghĩa

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Giữ chân tuần 4 của cohort tháng này so với cohort tháng trước | So tổng người dùng của hai tháng có chiến dịch quảng cáo khác nhau |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Lợi ích thực tế so với đề xuất đầu tư | So với hạn đã điều chỉnh thay vì hạn gốc |
| Với nhóm tương đồng | Ở mức nào so với thị trường? | Độ gắn bó so với sản phẩm cùng mô hình kinh doanh | So với số của nhà cung cấp công cụ mà không xem định nghĩa và mẫu |

*Ba loại so sánh và bẫy thường gặp.*

### Chọn đúng biểu đồ cho đúng câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong tài liệu | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường tham chiếu | PT 03, 10, 18, 24, 29, 31 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 15 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 17, 21 |
| Mất đi bao nhiêu qua từng bước? | Thác nước, phễu | PT 02, 06, 19, 26, 27 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 04, 13, 16 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 01, 09 |
| Cam kết và thực tế, có và không, cận dưới và cận trên? | Quả tạ, khung nhỏ đặt cạnh nhau | PT 05, 07, 20, 22, 28, 32 |
| So các nhóm trên hai chỉ số? | Cột nhóm | PT 12, 23, 25 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 08, 11, 14, 30 |

*Chọn loại biểu đồ theo câu hỏi.*

### Bảy nhóm, 32 phân tích

| Nhóm | Câu hỏi cốt lõi | Phân tích |
|---|---|---|
| A. Khám phá sản phẩm | Doanh nghiệp có biết nên xây gì, cho ai và vì sao không? | PT 01-04 |
| B. Phát triển sản phẩm | Sản phẩm xây ra có đúng yêu cầu, đúng giá, đúng chuẩn và đo được thành công không? | PT 05-11 |
| C. Roadmap sản phẩm | Thứ tự ưu tiên có phục vụ mục tiêu kinh doanh và được mọi người hiểu không? | PT 12-14 |
| D. Chuyển giao sản phẩm | Việc giao sản phẩm và quản lý vòng đời có đều đặn, đúng hẹn, đúng trải nghiệm không? | PT 15-19 |
| E. Phân tích sản phẩm | Phản hồi, dữ liệu và thử nghiệm có thật sự thay đổi quyết định không? | PT 20-22 |
| F. Khách hàng và tăng trưởng | Doanh nghiệp đang phục vụ đúng khách hàng, thắng vì lý do gì và tăng trưởng có bền không? | PT 23-27 |
| G. Tài chính, vận hành và AI | Sản phẩm có đáng tiền, chạy ổn định và dùng AI, dữ liệu có trách nhiệm không? | PT 28-32 |

*Bảy nhóm phân tích và câu hỏi cốt lõi. Nguồn: nhóm A đến E dựa trên khung của Umbrex; nhóm F và G do MDA bổ sung.*

### Độ phủ so với khung quốc tế

Để kiểm tra độ phủ, khung được đối chiếu với hai bộ khung quản trị sản phẩm quốc tế: SPM Framework của ISPMA (International Software Product Management Association, hiệp hội quốc tế về quản trị sản phẩm phần mềm)[51] và Pragmatic Framework của Pragmatic Institute.[52] Phép đối chiếu cho thấy 22 phân tích gốc phủ tốt phần chiến lược, xây dựng và giao sản phẩm, nhưng thiếu mười góc nhìn; đó là lý do có nhóm F và G.

| Góc nhìn | Phân tích trong tài liệu | Hạng mục tương ứng ở ISPMA, Pragmatic |
|---|---|---|
| Chiến lược, danh mục, vòng đời | PT 01, 16 | Product Strategy, Portfolio Management, Product Life Cycle Management |
| Thị trường, cạnh tranh | PT 02, **24** | Market Analysis, Competitive Landscape, Win/Loss Analysis |
| Khách hàng, phân khúc | PT 20, **23** | Customer Insight, Buyer Personas, User Personas |
| Ý tưởng, khám phá, thiết kế | PT 03, 07, 19 | Innovation Management, User Experience Design |
| Yêu cầu, đặc tả | PT 08 | Product Requirements Engineering, Requirements |
| Giá, tài chính | PT 05, 06, **28** | Pricing, Financial Management, Business Plan, Product Profitability |
| Roadmap, ưu tiên, truyền thông | PT 04, 12, 13, 14 | Roadmapping, Release Planning, Stakeholder Communications |
| Giao hàng, công nghệ, chất lượng | PT 15, 17, 18, **29** | Development Execution, Quality Management, Operations |
| Ra mắt, tăng trưởng, giữ chân | PT 21, **25**, **26**, **27** | Product Launches, Revenue Growth, Revenue Retention |
| Đo lường, dữ liệu, thử nghiệm | PT 09, 21, 22, **32** | Product Analysis, Performance and Risk Management |
| Pháp lý, bền vững | PT 10, 11 | Legal and IPR Management, Compliance Management |
| Tổ chức, năng lực đội | PT **30** | Resource Management |
| Sản phẩm AI | PT **31** | Chưa có hạng mục riêng |

*Độ phủ của 32 phân tích so với hai khung quốc tế; số in đậm là phân tích bổ sung. Nguồn: ISPMA, Pragmatic Institute; phép ghép là nhận định của tác giả.*

Bốn mảng nằm ngoài phạm vi tài liệu: sở hữu trí tuệ, quản lý hệ sinh thái đối tác, hoạt động truyền thông hằng ngày và quy trình bán hàng. Các mảng này thuộc chuyên môn của pháp chế, kinh doanh và marketing; đội sản phẩm cung cấp đầu vào chứ không chủ trì.

**Điểm chính**

- Mỗi phân tích đi từ câu hỏi kinh doanh, qua dữ liệu của một hệ thống cụ thể, tới một chỉ số đã thống nhất định nghĩa.
- Một con số chỉ có ý nghĩa khi đặt cạnh chính nó theo thời gian, kế hoạch hoặc nhóm tương đồng.
- Bảy nhóm phân tích nối với nhau: sai ở khâu khám phá sẽ hiện ra ở khâu giao hàng và ở dữ liệu sau ra mắt.

## Áp dụng theo cấp độ

### Đơn vị của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết đơn vị mình đang ở cấp độ nào về dữ liệu, vì mỗi cấp cần một nhóm phân tích khác nhau. Đội sản phẩm thường có dữ liệu công việc khá đầy đủ trong phần mềm quản lý backlog, nhưng dữ liệu hành vi người dùng thiếu định nghĩa thống nhất và không nối được với doanh thu, chi phí của từng tính năng.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Số liệu rời rạc theo công cụ; mỗi phòng ban một định nghĩa người dùng hoạt động; không có đề xuất đầu tư để đối chiếu | PT 05, 09, 13, 15, 21, 26: kết quả ra mắt, thước đo, ưu tiên, dòng chảy công việc, giữ chân, phễu kích hoạt |
| 2. Chuẩn hóa | Từ điển chỉ số dùng chung; kế hoạch đo lường sự kiện; báo cáo theo cohort; roadmap gắn mục tiêu | Thêm PT 01, 03, 04, 06, 08, 12, 14, 17, 19, 20, 23, 28, 32: chiến lược, giá, đặc tả, roadmap, trải nghiệm, phản hồi, phân khúc, đề xuất đầu tư, dữ liệu cá nhân |
| 3. Thử nghiệm và tối ưu | Thử nghiệm có kiểm soát là thói quen; dữ liệu nối từ ý tưởng tới doanh thu; tính năng AI có thước đo chất lượng | Thêm PT 02, 07, 10, 11, 16, 18, 22, 24, 25, 27, 29, 30, 31: thị trường, tuân thủ, vòng đời, thử nghiệm, cạnh tranh, ra mắt, tăng trưởng, độ tin cậy, năng lực đội, sản phẩm AI |

*Ba cấp độ trưởng thành phân tích dữ liệu sản phẩm. Nguồn: nhận định của tác giả.*

Khung của Umbrex dùng thang bốn mức cho từng khía cạnh, từ sơ khai, đang hình thành, trưởng thành tới tối ưu.[U] Ba cấp độ ở trên gom lại theo góc nhìn dữ liệu để người phân tích dễ chọn điểm bắt đầu; không cần đưa mọi khía cạnh lên mức cao nhất, chỉ cần chọn mức mục tiêu theo chiến lược rồi tập trung vào vài khoảng cách lớn nhất. Có một ngoại lệ: nếu sản phẩm đã có tính năng AI hoặc xử lý nhiều dữ liệu cá nhân, làm PT 31 và PT 32 ngay, không chờ tới cấp độ sau. File `maturity-interview.md` có bảng tự đánh giá cho cả 32 phân tích.

### Kế hoạch 90 ngày để hiểu domain sản phẩm

1. **Ngày 1-30: đi theo một tính năng.** Chọn một tính năng vừa ra mắt và lần ngược lại: ý tưởng đến từ đâu, ai duyệt, đặc tả viết gì, mất bao lâu để giao, người dùng nào đang dùng. Vẽ lại cây chỉ số nhóm D và nhóm E cho chính đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai ghi.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8 đến 10 chỉ số cốt lõi (thường thuộc PT 05, 06, 09, 15, 21), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với sản phẩm, kỹ thuật, tăng trưởng và tài chính. Đặc biệt thống nhất thế nào là người dùng hoạt động, kích hoạt tính từ hành động nào và giữ chân đo theo cách nào.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ số người dùng hoạt động giảm dù lượt cài đặt tăng. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu hành vi, phản hồi và doanh thu theo mã người dùng, trình bày kết quả và hành động đề xuất trước kỳ lập kế hoạch tiếp theo.

### Vai trò của AI trong phân tích sản phẩm

Đến năm 2027, AI có thể hỗ trợ đội sản phẩm ở ba tầng: tự động phát hiện bất thường (một cohort giữ chân kém hẳn, một bước của phễu tụt đột ngột sau lần phát hành), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao số người dùng hoạt động tháng này giảm?") và hỗ trợ quyết định (đề xuất thứ tự ưu tiên, cỡ mẫu thử nghiệm, chủ đề phản hồi cần xử lý trước).

AI chỉ trả lời đúng khi doanh nghiệp đã có định nghĩa chỉ số thống nhất. Nếu marketing đếm người dùng theo thiết bị còn đội sản phẩm đếm theo tài khoản, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: với đội sản phẩm, thứ tự đúng là tư duy, mã dữ liệu chung từ ý tưởng tới người dùng và định nghĩa chỉ số trước, AI sau. Dữ liệu hành vi người dùng còn là dữ liệu cá nhân theo luật, nên một AI Agent hỏi đáp dữ liệu sản phẩm cần được kiểm soát ai được xem dữ liệu nào và truy vết được mọi câu trả lời. Kết luận của DORA rằng AI khuếch đại điểm mạnh lẫn điểm yếu sẵn có[28] đúng với cả phân tích dữ liệu: nền dữ liệu lộn xộn cộng AI cho ra nhiều câu trả lời sai hơn, nhanh hơn.

**Điểm chính**

- Hiểu đường đi của một tính năng từ ý tưởng tới người dùng trước, rồi bắt đầu từ 8 đến 10 chỉ số cốt lõi.
- Data Analyst và Business User cần thống nhất định nghĩa người dùng hoạt động, kích hoạt và giữ chân trước khi làm báo cáo.
- AI hiệu quả nhất khi đứng trên nền dữ liệu đã chuẩn hóa, nối được từ ý tưởng tới doanh thu.

## Độ tin cậy của số liệu

- **Khung phân tích**: 22 phân tích đầu, năm nhóm A đến E và thang trưởng thành dựa trên Umbrex.[U] Mười phân tích của nhóm F và G do MDA bổ sung sau khi đối chiếu độ phủ với khung của ISPMA và Pragmatic Institute. MDA biên soạn lại bằng tiếng Việt, viết công thức cho từng phân tích, xây ví dụ minh họa theo bối cảnh doanh nghiệp Việt Nam và bổ sung số liệu có nguồn. Mọi công thức trong tài liệu là phần bổ sung.
- **Kiểm chứng công thức và ngưỡng**: các chuẩn được đối chiếu với nguồn gốc gồm DORA, W3C, Scrum Guide, David Skok, Intercom, MeasuringU, van Belle, Kohavi, Google (độ tin cậy, Android, web) và Baymard Institute. Kết quả của DORA 2025 về tỷ lệ dùng AI và bảy nhóm đội, cùng số liệu của Benchmarkit và ChartMogul, được lấy qua bài tổng hợp của bên thứ ba. Các ngưỡng không có nguồn công bố (tỷ lệ nguồn lực gắn chiến lược, tỷ lệ việc ngoài ưu tiên, số lần dời hạng mục, mức tải, mốc đánh giá sau ra mắt) được ghi rõ là kinh nghiệm thực hành và không được trình bày như chuẩn.
- **Ba loại nguồn**: tiêu chuẩn chính thức và luật; nghiên cứu học thuật; số liệu của nhà cung cấp công cụ và khảo sát tự báo cáo (Amplitude, Mixpanel, Pendo, Userpilot, Benchmarkit, ChartMogul). Loại thứ ba có mẫu chỉ gồm khách hàng hoặc người trả lời của họ, chủ yếu ngoài Việt Nam, nên chỉ dùng để định hướng.
- **Số liệu khác nhau cho cùng chỉ số**: quy mô kinh tế số, tăng trưởng thương mại điện tử và vốn đầu tư mạo hiểm đều có hai con số tùy nguồn (xem `vietnam-context.md`). Tài liệu ghi rõ nguồn mỗi lần dùng.
- **Khoảng trống dữ liệu**: đến tháng 12/2026, nhóm biên soạn chưa tìm thấy số liệu công khai đáng tin cậy cho Việt Nam với các chỉ số dưới đây. "Chưa tìm thấy" không có nghĩa là chắc chắn không tồn tại. Tài liệu trình bày chúng như khung đo lường bằng dữ liệu nội bộ, kèm chuẩn tham chiếu quốc tế khi có.

| Chỉ số | Tình trạng công bố tại Việt Nam | Tham chiếu thay thế có nguồn |
|---|---|---|
| Tỷ lệ giữ chân, kích hoạt theo ngành | Chưa tìm thấy | Amplitude, Lenny Rachitsky (PT 21); Userpilot (PT 26) |
| Tỷ lệ sử dụng tính năng | Chỉ có vài công bố lẻ | Pendo; tính năng giọng nói của Zalo (PT 05) |
| Thời gian hoàn vốn CAC, NRR | Chưa tìm thấy khảo sát | Benchmarkit, David Skok (PT 06) |
| Tỷ lệ thử nghiệm thành công | Chưa tìm thấy | Kohavi và cộng sự (PT 22) |
| Năng lực giao phần mềm | Chưa tìm thấy khảo sát | DORA 2025 (PT 18) |
| Tỷ lệ dự án đúng hạn, tỷ lệ thực hiện roadmap | Chưa tìm thấy | Dữ liệu nội bộ (PT 12, 15) |
| Phát thải của sản phẩm số | Chưa tìm thấy | Dữ liệu nội bộ (PT 10) |
| Tỷ lệ thắng, tỷ lệ ra mắt thành công | Chưa tìm thấy | Dữ liệu nội bộ (PT 24); Castellion và Markham (PT 25) |
| Độ tin cậy của ứng dụng | Chưa tìm thấy | Ngưỡng của Google Play, Core Web Vitals (PT 29) |

*Khoảng trống dữ liệu công khai và tham chiếu thay thế. Nguồn: tổng hợp của tác giả.*

- **Dự báo và minh họa**: số của e-Conomy SEA cho năm 2026, 2030 là dự báo; số người dùng internet là ước tính của DataReportal. Mọi ví dụ "minh họa" dùng số giả định, không phản ánh doanh nghiệp thật.
- **Pháp lý**: tài liệu không phải tư vấn pháp lý; mọi quy định cần được xác minh tại văn bản gốc trước khi dùng cho quyết định.
