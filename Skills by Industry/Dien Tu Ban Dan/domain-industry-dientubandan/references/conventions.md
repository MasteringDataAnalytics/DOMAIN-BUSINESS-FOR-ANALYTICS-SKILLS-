# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu từ linh kiện tới khách hàng · 4 Hệ thống chứa dữ liệu · 5 Ba loại so sánh · 6 Chọn biểu đồ · 7 Cấp độ dữ liệu và lộ trình 90 ngày · 8 Bộ số giả định dùng chung · 9 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong nhà máy điện tử nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời. Mức lệch tính từ số giả định của Công ty Điện tử Minh Họa.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Tỷ lệ đạt (yield) | Lần đầu từng trạm (FPY), suốt chuỗi (RTY), cuối cùng sau sửa chữa | Báo cả suốt chuỗi và sau sửa | Ví dụ PT 17: 92,1% so với 99,4% trên cùng dây chuyền |
| Đo lại rồi đạt | Tính là đạt hay không đạt lần đầu | Không đạt lần đầu | Đo lại tới khi đạt làm tỷ lệ đạt lần đầu đẹp giả |
| Mẫu số của OEE | Giờ lịch, giờ kế hoạch, giờ kế hoạch đã trừ đổi mã | Giờ kế hoạch, đổi mã tính vào mất sẵn sàng | Loại 2,3 giờ đổi mã khỏi kế hoạch 22 giờ làm OEE từ 65,5% lên 73,1% |
| Mức sử dụng công suất | Theo công suất danh định của hãng máy hay công suất khả dụng | Giờ chuẩn chia giờ khả dụng, đã trừ tổn thất bình thường | Có hãng gia công chip công bố trên 100% vì mẫu số là danh định |
| Giao đúng hạn | Ngày khách yêu cầu, cam kết đầu tiên, cam kết đã sửa; theo đơn, dòng hay giá trị | Hai số: yêu cầu và cam kết đầu tiên, đếm theo dòng giao đủ | Ví dụ PT 10, khách B: 81% so với 94% |
| DPMO, DPPM | Lỗi trên cơ hội lỗi hay sản phẩm lỗi trên sản phẩm giao | DPMO cho quy trình, DPPM cho khách hàng | Ví dụ PT 18: 10 DPMO với 2.000 cơ hội mỗi bo tương đương 0,02 lỗi mỗi bo, tức 20.000 lỗi trên một triệu bo |
| Lỗi từ máy kiểm tra | Cảnh báo thô hay lỗi đã xác nhận | Lỗi đã xác nhận; báo giả theo dõi riêng ở PT 22 | Cảnh báo giả có thể gấp nhiều lần lỗi thật |
| Tháng của lỗi khách hàng | Tháng sản xuất hay tháng nhận khiếu nại | Tháng sản xuất | Dùng tháng nhận khiếu nại làm đỉnh lỗi trễ vài tháng |
| Doanh thu | Có hay không có linh kiện do khách cấp, phụ phí linh kiện | Tách phụ phí; ghi rõ hình thức cấp linh kiện | Đổi hình thức cấp linh kiện làm doanh thu nhảy vọt dù công việc không đổi |
| Số ngày tồn kho | Theo giá vốn kỳ qua hay nhu cầu phía trước; cuối kỳ hay bình quân | Giá vốn, bình quân, để so sánh; nhu cầu phía trước để quyết định mua | Số cuối tháng thường thấp hơn bình quân |
| Dừng máy | Giờ sửa hay cả giờ chờ kỹ thuật viên, chờ phụ tùng | Ghi cả hai; MTTR chỉ gồm giờ sửa | Gộp chung thì không biết cần người giỏi hơn hay phụ tùng sẵn hơn |
| Biến động lao động | Theo tháng hay theo năm; có tính thời vụ không | Theo tháng, tách thời vụ, tách thâm niên | Hai số chênh nhau khoảng 12 lần |
| Kim ngạch "11 tháng" | Trọn tháng hay tới giữa tháng | Trọn tháng, ghi nguồn | 178,4 tỷ USD[1] so với trên 162 tỷ USD[52] |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Số sê-ri**: một số sê-ri xuất hiện nhiều lần ở một trạm là đo lại hoặc sửa; giữ lần đầu cho tỷ lệ đạt, đếm số lần cho chi phí.
2. **Mã hàng đổi phiên bản**: cần bảng nối mã cũ với mã mới, nếu không hàng cũ biến thành "mã mới" và phân tích giá, lượng bị sai.
3. **Định mức linh kiện**: linh kiện thay thế đã duyệt, hao hụt máy gắn, phiên bản định mức đúng ngày sản xuất.
4. **Tồn kho**: hàng khách gửi, hàng chờ kiểm, hàng quá hạn ẩm; đối chiếu hệ thống với kiểm kê ở các mã hay thiếu.
5. **Thời gian chuẩn**: tốc độ vượt 100% liên tục nghĩa là chuẩn đặt sai.
6. **Đồng hồ máy**: các máy của nhiều hãng lệch giờ nhau vài phút là đủ làm sai thời gian chu kỳ và thứ tự trạm.
7. **Phiên bản chương trình kiểm tra, kiểm thử**: ghi ngày đổi; so hai bên mốc đổi là so hai thước đo.
8. **Dự báo khách hàng**: phải lưu từng bản theo ngày gửi. Bản mới ghi đè bản cũ thì không đo được sai số.
9. **Tiền tệ và kỳ**: bán bằng USD, chi phí bằng đồng; chiết khấu cuối năm, phụ phí ghi sau phải phân bổ về đúng tháng.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một số sê-ri qua một trạm một lần; một dòng cho một lần dừng máy; một dòng cho một dòng giao hàng.

## 3. Mã nối dữ liệu từ linh kiện tới khách hàng

Nhà máy điện tử thường có rất nhiều dữ liệu nhưng nằm riêng theo từng hãng máy. Chuỗi khóa tối thiểu:

```text
Cuộn linh kiện (mã linh kiện, mã lô nhà sản xuất, ngày nhận)
   → Lệnh sản xuất (mã lệnh, mã hàng, phiên bản định mức)
      → Số sê-ri bo mạch hoặc mã lô chip (dây chuyền, trạm, máy, giờ, ca)
         → Kết quả kiểm tra (mã lỗi, vị trí, lần đo, phiên bản chương trình)
            → Sửa chữa (loại lỗi đã xác nhận, giờ công, linh kiện thay)
               → Thùng, chuyến hàng (đơn hàng, ngày cam kết đầu tiên, khách hàng)
                  → Khiếu nại, hàng trả về (số sê-ri)
```

Hai chỗ đứt thường gặp là giữa cuộn linh kiện và số sê-ri (không biết lô linh kiện lỗi đã vào bo nào) và giữa hàng trả về với số sê-ri (không truy được về máy, ca). Nối được hai chỗ này thì PT 20, 22, 29 trả lời trong vài giờ thay vì vài tuần.

## 4. Hệ thống chứa dữ liệu

Ở doanh nghiệp nhỏ, một số "hệ thống" vẫn là bảng tính.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| ERP | Enterprise Resource Planning, hoạch định nguồn lực | Đơn hàng, tồn kho, giá vốn, mua hàng, lệnh sản xuất |
| MES | Manufacturing Execution System, điều hành sản xuất | Sản lượng theo trạm, số sê-ri, dừng máy, sửa chữa |
| QMS, SPC | Quality Management System, Statistical Process Control: quản lý chất lượng, kiểm soát thống kê | Mã lỗi, số đo, giới hạn, khiếu nại khách hàng |
| ATE | Automated Test Equipment, thiết bị kiểm thử tự động | Kết quả đo từng chip, thời gian kiểm thử, phân loại |
| APS | Advanced Planning and Scheduling, lập kế hoạch nâng cao | Dự báo khách hàng, lịch chạy máy |
| PLM, EDA | Product Lifecycle Management, Electronic Design Automation: vòng đời sản phẩm, thiết kế chip | Định mức linh kiện, thay đổi thiết kế, mốc dự án |
| WMS | Warehouse Management System, quản lý kho | Tồn kho theo lô, cuộn linh kiện, hạn dùng |
| CMMS | Computerized Maintenance Management System, quản lý bảo trì | Sự cố, thời gian sửa, phụ tùng |
| CRM | Customer Relationship Management, quản lý khách hàng | Báo giá, cơ hội, khiếu nại |
| Hải quan, xuất xứ | Tờ khai, chứng nhận xuất xứ | Mã hàng, trị giá, nước xuất xứ |

## 5. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Tỷ lệ đạt tuần này so với bốn tuần trước, cùng mã hàng | So tuần chạy mã mới với tuần chạy mã đã ổn định |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Sản lượng thực tế so với kế hoạch ngày | Kế hoạch đã trừ sẵn tổn thất nên luôn đạt |
| Với nhóm tương đồng | Ở mức nào so với dây chuyền, đối thủ? | Hiệu suất của bốn dây chuyền chạy cùng loại bo | So bo mạch đơn giản với bo mạch hàng nghìn điểm hàn |

## 6. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 03, 12, 28, 30 |
| Nguyên nhân nào lớn nhất? | Pareto (cột xếp hạng kèm đường lũy kế) | PT 16, 18, 21 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 02, 04, 15, 19, 20, 26, 37 |
| Phần nào tạo ra mức tăng, mức giảm, mất đi qua từng bước? | Thác nước, thanh hai chiều, phễu | PT 01, 05, 11, 17, 32, 33 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 09, 23, 34 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 07, 14, 24, 40 |
| Trước và sau, kế hoạch và thực tế? | Quả tạ, khung nhỏ trước và sau | PT 13, 25, 27, 36 |
| So các nhóm trên hai chỉ số? | Cột nhóm | PT 06, 31, 38, 39 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 08, 10, 22, 29, 35 |

Mỗi biểu đồ một ý, tiêu đề là câu kết luận, có đường mục tiêu hoặc mốc so sánh. Trục cắt (không bắt đầu từ 0) thì ghi chú rõ.

## 7. Cấp độ dữ liệu và lộ trình 90 ngày

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân cấp độ và lộ trình là nhận định của tác giả, không phải chuẩn ngành.

### Đơn vị của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết đơn vị mình đang ở cấp độ nào về dữ liệu, vì mỗi cấp cần một nhóm phân tích khác nhau. Nhà máy điện tử thường có rất nhiều dữ liệu từ máy, nhưng dữ liệu đó nằm riêng theo từng hãng thiết bị và không nối được với đơn hàng hay chi phí.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Báo cáo bằng bảng tính, mỗi phòng một định nghĩa tỷ lệ đạt; dữ liệu máy chưa được thu tự động | PT 01, 07, 08, 10, 11, 17, 21: doanh thu, tồn kho, đủ bộ, giao hàng, hiệu suất, tỷ lệ đạt, chi phí chất lượng |
| 2. Chuẩn hóa | Số sê-ri nối được các trạm; định nghĩa chỉ số thống nhất; báo cáo theo ca và theo tuần | Thêm PT 06, 12, 13, 16, 18, 19, 22, 29, 33, 34: dự báo, điểm nghẽn, đổi mã, dừng máy, loại lỗi, kiểm soát thống kê, nhà cung cấp, giá thành, biên |
| 3. Dự báo và tối ưu | Dữ liệu gần thời gian thực; có mô hình dự báo và mô phỏng kịch bản | Thêm PT 02, 09, 15, 23, 25, 26, 30, 31, 40: chu kỳ đơn hàng, linh kiện lỗi thời, công suất, wafer, kiểm thử, xuất xứ, thuế, phát thải |

*Bảng 4.1. Ba cấp độ trưởng thành phân tích dữ liệu doanh nghiệp điện tử. Nguồn: nhận định của tác giả.*

### Kế hoạch 90 ngày để hiểu domain điện tử

1. **Ngày 1-30: đi theo một bo mạch.** Theo một số sê-ri từ khi linh kiện nhập kho, qua in kem hàn, gắn linh kiện, hàn lò, kiểm tra quang học, kiểm tra chức năng tới khi đóng thùng. Ghi lại mỗi trạm sinh ra dữ liệu gì, lưu ở đâu, ai xem. Vẽ lại cây chỉ số nhóm C và nhóm D cho chính nhà máy mình.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 01, 07, 08, 10, 11, 17, 20, 21), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với sản xuất, chất lượng, kế hoạch và kế toán. Đặc biệt thống nhất tỷ lệ đạt tính trước hay sau sửa chữa và công suất tính theo giờ nào.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề thật, ví dụ biên lợi nhuận một mã hàng giảm. Đi xuống cây chỉ số để tìm nguyên nhân, nối dữ liệu máy với chi phí, rồi đề xuất hành động.

**Làm trong nhà máy FDI, công cụ bị khóa thì bắt đầu thế nào?**

Nhiều nhà máy dùng hệ thống báo cáo do tập đoàn mẹ quy định và có ràng buộc bảo mật với khách hàng. Trong điều kiện đó, hãy bắt đầu từ phần không cần thêm công cụ: định nghĩa chỉ số, cây chỉ số, cách đặt câu hỏi và cách trình bày kết quả. Không đưa dữ liệu nhà máy lên công cụ AI công cộng; dùng dữ liệu giả định để luyện tập và xin phép trước khi thử công cụ mới.

### Vai trò của AI trong phân tích điện tử, bán dẫn

Đến năm 2027, AI có thể hỗ trợ nhà máy ở ba tầng: tự động phát hiện bất thường (chiều cao kem hàn trôi, bản đồ wafer lạ, điện ban đêm tăng), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao tỷ lệ đạt của bo điều khiển giảm trong tuần 32?") và hỗ trợ quyết định (đề xuất thứ tự chạy, phân bổ linh kiện khan hiếm, kịch bản thuế).

AI chỉ trả lời đúng khi doanh nghiệp đã có định nghĩa chỉ số thống nhất. Nếu sản xuất tính tỷ lệ đạt sau sửa chữa còn chất lượng tính lần đầu, AI sẽ trả lời tự tin nhưng sai.

Khoảng trống kỹ năng đang rất rõ. Theo khảo sát Navigos Search trên 22 doanh nghiệp điện tử, 64% cho rằng kỹ sư còn yếu ở giải quyết vấn đề và phân tích nguyên nhân gốc.[30] Nhận định của tác giả: với nhà máy điện tử, thứ tự đúng là tư duy, mã dữ liệu chung theo số sê-ri và định nghĩa chỉ số trước, AI sau. Một AI Agent hỏi đáp dữ liệu nhà máy cần được kiểm soát ai được xem dữ liệu của khách hàng nào, và mọi câu trả lời phải truy vết được.

- Đi theo một bo mạch từ kho linh kiện tới thùng hàng trước, rồi bắt đầu từ 8-10 chỉ số cốt lõi.
- Data Analyst và Business User cần thống nhất cách tính tỷ lệ đạt, công suất và giao hàng đúng hạn trước khi làm báo cáo.
- AI hiệu quả nhất khi đứng trên nền dữ liệu đã chuẩn hóa và có kiểm soát quyền truy cập.

## 8. Bộ số giả định dùng chung

Mọi ví dụ trong file PT dùng "Công ty Điện tử Minh Họa", gồm nhà máy lắp ráp bo mạch và xưởng đóng gói, kiểm thử chip. Khi soạn bài giảng hoặc case study nối tiếp nhiều phân tích, giữ các số này để kết quả khớp nhau:

| Thông số giả định | Giá trị |
|---|---|
| Doanh thu | Quý III: 600 → 648 tỷ đồng, tức 216 tỷ mỗi tháng; tháng thường 200 tỷ |
| Thay đổi doanh thu quý III | Lượng −12, giá +46, cơ cấu +14 = +48 tỷ đồng |
| Lợi nhuận hoạt động quý III | 36 → 31 tỷ đồng, biên 6,0% → 4,8% |
| Khách hàng (một tháng, 200 tỷ) | A 82 tỷ, B 44, C 30, D 24, E 20; tỷ trọng 41, 22, 15, 12, 10% |
| Biên gộp theo khách | A 6,5%, B 4,1%, C 12,5%, D 9,8%, E 14,2% |
| Ngày tồn kho | 78 → 92: nguyên vật liệu 52 → 63, đang làm 9 → 10, thành phẩm 17 → 19 |
| Chu kỳ tiền mặt | 69 → 99 ngày |
| Dây chuyền 1, một ngày | 22 giờ kế hoạch, mất 2,1 + 2,3 + 2,6 + 0,6 giờ, OEE 65,5% |
| Bo điều khiển | Sáu trạm 420, 310, 380, 360, 340, 265 bo mỗi giờ, nhu cầu 300; giá thành 56,0 USD, linh kiện 46,4 USD |
| Tỷ lệ đạt bo điều khiển | Suốt chuỗi 92,1%, sau sửa 99,4% |
| Chi phí chất lượng kém | 4,2 → 5,8 tỷ đồng mỗi tháng, 2,9% doanh thu |
| Sản lượng | 18.000 bo mỗi ngày ở dây chuyền 3 trước khi giảm; 50 triệu chip mỗi năm |
| Mức sử dụng công suất | Cao nhất 93% tháng 4, thấp nhất 74% tháng 11, hòa vốn 72% |

## 9. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|----|------------|------------|
| AOI | Automated Optical Inspection | Kiểm tra quang học tự động |
| APS | Advanced Planning and Scheduling | Lập kế hoạch và điều độ nâng cao |
| ASP | Average Selling Price | Giá bán bình quân |
| ATE | Automated Test Equipment | Thiết bị kiểm thử tự động |
| BOM | Bill of Materials | Định mức linh kiện |
| COPQ | Cost of Poor Quality | Chi phí chất lượng kém |
| Cpk | Process Capability Index | Chỉ số năng lực quá trình |
| DIO | Days Inventory Outstanding | Số ngày tồn kho |
| DPMO | Defects per Million Opportunities | Số lỗi trên một triệu cơ hội |
| DPPM | Defective Parts per Million | Số sản phẩm lỗi trên một triệu |
| DRAM | Dynamic Random Access Memory | Bộ nhớ truy cập ngẫu nhiên động |
| E&O | Excess and Obsolete | Linh kiện dư thừa và lỗi thời |
| EDA | Electronic Design Automation | Phần mềm thiết kế điện tử |
| EMS | Electronics Manufacturing Services | Dịch vụ sản xuất điện tử |
| EOL | End of Life | Ngừng sản xuất, hết vòng đời |
| ERP | Enterprise Resource Planning | Hoạch định nguồn lực doanh nghiệp |
| FDI | Foreign Direct Investment | Đầu tư trực tiếp nước ngoài |
| FPY | First Pass Yield | Tỷ lệ đạt lần đầu |
| HHI | Herfindahl-Hirschman Index | Chỉ số đo mức tập trung |
| MES | Manufacturing Execution System | Hệ thống điều hành sản xuất |
| MTBF | Mean Time Between Failures | Thời gian trung bình giữa hai lần hỏng |
| MTTR | Mean Time To Repair | Thời gian sửa trung bình |
| NPI | New Product Introduction | Đưa sản phẩm mới vào sản xuất |
| NPV | Net Present Value | Giá trị hiện tại ròng |
| OEE | Overall Equipment Effectiveness | Hiệu suất thiết bị tổng thể |
| OTD | On-Time Delivery | Giao hàng đúng hạn |
| PLM | Product Lifecycle Management | Quản lý vòng đời sản phẩm |
| PPV | Purchase Price Variance | Chênh lệch giá mua |
| QMS | Quality Management System | Hệ thống quản lý chất lượng |
| RFQ | Request for Quotation | Yêu cầu báo giá |
| RMA | Return Merchandise Authorization | Hàng khách trả về |
| RTY | Rolled Throughput Yield | Tỷ lệ đạt suốt chuỗi |
| SMT | Surface Mount Technology | Công nghệ dán linh kiện bề mặt |
| SPC | Statistical Process Control | Kiểm soát quá trình bằng thống kê |
| UPH | Units per Hour | Sản lượng mỗi giờ |
| UPPH | Units per Person per Hour | Sản lượng mỗi người mỗi giờ |
| USTR | United States Trade Representative | Cơ quan Đại diện Thương mại Hoa Kỳ |
| WIP | Work in Process | Hàng đang làm |
| WMAPE | Weighted Mean Absolute Percentage Error | Sai số tuyệt đối có trọng số |
| WMS | Warehouse Management System | Hệ thống quản lý kho |
| WSTS | World Semiconductor Trade Statistics | Tổ chức Thống kê Thương mại Bán dẫn Thế giới |
| RVC, C/O | Regional Value Content, Certificate of Origin | Hàm lượng giá trị khu vực, chứng nhận xuất xứ |

## Nguồn

- [1] [VnEconomy: Xuất nhập khẩu 11 tháng đạt trên 1.137 tỷ USD, ba tháng liên tiếp xuất siêu](https://vneconomy.vn/xuat-nhap-khau-11-thang-dat-tren-1137-ty-usd-ba-thang-lien-tiep-xuat-sieu.htm)
- [30] [Bộ Khoa học và Công nghệ: Nhân lực chất lượng cao là yếu tố quan trọng cho vị thế ngành điện tử Việt Nam](https://mst.gov.vn/nhan-luc-chat-luong-cao-la-yeu-to-quan-trong-cho-vi-the-nganh-dien-tu-viet-nam-197261110095200109.htm)
- [52] [Thời báo Tài chính Việt Nam: Xuất khẩu bứt tốc, hướng tới mốc 600 tỷ USD năm 2026](https://thoibaotaichinhvietnam.vn/xuat-khau-but-toc-huong-toi-moc-600-ty-usd-nam-2026-208096-208096.html)
