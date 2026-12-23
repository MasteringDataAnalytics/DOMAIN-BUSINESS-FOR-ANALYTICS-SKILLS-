# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu từ bảng giá tới tờ khai · 4 Hệ thống chứa dữ liệu · 5 Ba loại so sánh · 6 Chọn biểu đồ · 7 Cấp độ dữ liệu và lộ trình 90 ngày · 8 Bộ số giả định dùng chung · 9 Khác biệt giữa các bản PDF · 10 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong nhà máy gia công nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời. Mức lệch ghi "ví dụ" tính từ số giả định của ebook.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Phút chuẩn (SMV) | Bộ của khách, bộ trong bảng giá, bộ phòng kỹ thuật đo; chỉ may hay gồm cả cắt, hoàn thiện | Một bộ duy nhất do phòng kỹ thuật (IE) giữ, ghi rõ khâu nào nằm trong | Phút chuẩn đặt rộng 10% làm hiệu suất trông cao hơn 10% dù chuyền không nhanh hơn |
| Hiệu suất chuyền | Chia cho phút có mặt hay phút có việc | Phút có mặt; báo kèm hiệu suất khi có việc | Khoảng cách giữa hai số chính là phần do thiếu vải, hỏng máy |
| Chi phí mỗi phút | Chia cho phút chuẩn làm ra hay phút có mặt | Phút chuẩn làm ra | Ở hiệu suất 52%, chia nhầm cho phút có mặt làm chi phí thấp đi gần một nửa |
| Doanh thu CMT và FOB | FOB gồm cả tiền vải, CMT chỉ có tiền công | Không so biên phần trăm; so lợi nhuận mỗi phút | Ví dụ PT 01: CMT chiếm 45% số phút nhưng 22% doanh thu |
| "FOB" | Điều kiện giao hàng (giá giao lên tàu) hay phương thức mua đứt bán đoạn | Hỏi hoặc suy từ ngữ cảnh, rồi ghi rõ | Hai nghĩa khác hẳn nhau |
| Đúng hạn | Ngày cam kết đầu tiên hay ngày đã dời; ngày xuất xưởng, vào cảng hay tàu chạy | Ngày cam kết đầu tiên, điểm đo theo hợp đồng của từng khách | Dời ngày rồi tính theo ngày mới thì tỷ lệ đúng hạn luôn đẹp |
| Định mức | Định mức chào khách, định mức kỹ thuật, định mức khai hải quan | So thực tế với định mức kỹ thuật; đối chiếu riêng với bộ khai hải quan | Dùng lẫn thì phần chênh giữa hai bộ bị đọc thành hao hụt |
| Mẫu số của tiêu hao | Sản phẩm cắt đạt hay sản phẩm xuất | Cắt đạt cho PT 13; xuất cho giá thành (PT 06) | Phần cắt mà không xuất được theo dõi ở PT 28, không trộn vào định mức |
| Tỷ lệ lỗi | DHU (số lỗi trên 100 sản phẩm) hay tỷ lệ sản phẩm có lỗi | Ghi rõ tên; AQL đếm sản phẩm có lỗi | Một sản phẩm có thể có nhiều lỗi nên DHU luôn bằng hoặc cao hơn |
| PPH (đôi giày mỗi người mỗi giờ) | Chỉ gò ráp, hay gồm cắt, may mũ, đế | Ghi phạm vi người được tính ngay trên báo cáo | Cùng một xưởng có thể ra hai số chênh nhau nhiều lần |
| Biến động lao động | Theo tháng hay theo năm | Theo tháng, tách theo thâm niên | Hai số chênh nhau khoảng 12 lần |
| Kim ngạch dệt may | VITAS (toàn ngành) hay Hải quan (chủ yếu may mặc) | Ghi nguồn; không trừ hay cộng chéo | 11 tháng 2026: 44,54 tỷ USD[2] so với 36,9 tỷ USD[1] |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Phút chuẩn**: mã nào có hiệu suất trên 100% liên tục, mã nào thiếu phút chuẩn, phút chuẩn có bị sửa sau khi có số thực tế không.
2. **Bảng giá**: khóa phiên bản tại ngày khách xác nhận. Không tìm được bản gốc thì nói rõ, vì so với bản đã sửa sẽ không thấy chênh lệch.
3. **Đơn vị**: mét, kg và m² cho cùng một mã vải giữa kho, bảng nguyên phụ liệu và tờ khai; ft² và m² với da; xu, USD và đồng với giá phút. Đây là nguồn sai phổ biến nhất ở PT 13, 14, 30.
4. **Chuỗi số lượng**: đặt, cắt, vào chuyền, ra chuyền, đóng gói, xuất. Bước sau nhiều hơn bước trước nghĩa là lẫn hàng của đơn khác hoặc hàng gia công ngoài.
5. **Hàng sửa**: sản phẩm sửa xong có bị đếm vào sản lượng lần thứ hai không.
6. **Mã đơn**: một đơn nhiều mã hàng, một mã hàng nhiều đơn giao; khách đặt qua công ty thương mại thì gộp về nhãn hàng cuối.
7. **Người**: công nhân điều chuyển giữa chuyền trong ngày; thiếu dữ liệu này thì hiệu suất hai chuyền đều sai.
8. **Kỳ**: chi phí hàng không, giảm giá, bồi hoàn thường ghi sau ngày xuất một đến ba tháng. Ghép về đơn, không để theo tháng kế toán.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một chuyền, một mã hàng, một ngày; một dòng cho một bàn cắt; một dòng cho một lần kiểm.

## 3. Mã nối dữ liệu từ bảng giá tới tờ khai

Phần lớn nhà máy có đủ dữ liệu nhưng không nối được, vì mỗi phòng gọi một đơn hàng bằng một mã. Chuỗi khóa tối thiểu:

```text
Bảng giá (mã khách, mã mùa, mã hàng, phiên bản giá)
   → Đơn hàng (mã đơn, mã hàng, màu, cỡ, ngày cam kết đầu tiên)
      → Lô nguyên phụ liệu (mã nguyên liệu, cây vải, nhà cung cấp, tờ khai nhập)
         → Bàn cắt (mã đơn, cây vải, số lớp, số sản phẩm)
            → Bó hàng, chuyền, ngày → Phiếu kiểm
               → Thùng, chuyến hàng → Tờ khai xuất, C/O → Hóa đơn, tiền về
```

Chỗ đứt thường gặp nhất là giữa cây vải và bàn cắt (không ghi cây nào vào bàn nào), làm hỏng cùng lúc định mức thực tế (PT 13), quyết toán hải quan (PT 30) và truy xuất (PT 42). Sửa một chỗ này giải quyết được ba phân tích, nên thường là việc đáng làm đầu tiên.

## 4. Hệ thống chứa dữ liệu

Ở nhà máy nhỏ, nhiều "hệ thống" dưới đây vẫn là bảng tính hoặc phiếu giấy.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| ERP | Enterprise Resource Planning, hoạch định nguồn lực | Đơn hàng, mua hàng, giá vốn, công nợ |
| PLM | Product Lifecycle Management, quản lý phát triển sản phẩm | Tài liệu kỹ thuật, mẫu, bảng nguyên phụ liệu, lịch tiến độ |
| Bảng tính giá | Bảng chào giá theo mã hàng | Phút chuẩn, định mức, giá chào, biên dự kiến |
| CAD giác sơ đồ | Computer-Aided Design, thiết kế rập và sơ đồ cắt | Hiệu suất sơ đồ, định mức kỹ thuật |
| IE | Industrial Engineering, kỹ thuật công nghiệp, định mức thời gian | Phút chuẩn từng công đoạn, cân bằng chuyền |
| MES, chuyền treo | Manufacturing Execution System, điều hành sản xuất | Sản lượng theo giờ, theo chuyền, theo công đoạn |
| Phần mềm chất lượng | Phiếu kiểm trên chuyền, kiểm cuối | Lỗi theo loại, công đoạn, kết quả lô |
| HRM | Human Resource Management, quản lý nhân sự | Chấm công, làm thêm giờ, lương sản phẩm, tay nghề |
| Khai hải quan | Phần mềm khai điện tử, hồ sơ xuất xứ | Tờ khai, định mức, C/O, báo cáo quyết toán |
| Đánh giá, môi trường | Báo cáo đánh giá nhà máy, đồng hồ năng lượng | Điểm không phù hợp, điện, nước, hơi |

*Bảng 3.1. Các hệ thống chứa dữ liệu trong nhà máy may, da giày.*

## 5. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Hiệu suất chuyền tháng này so với tháng trước | So tháng làm mã lặp lại với tháng làm toàn mã mới |
| Với kế hoạch hoặc giá chào | Có đạt điều đã cam kết? | Giá thành thực tế so với bảng giá đã chào | Bảng giá bị sửa sau khi có số thực tế |
| Với nhóm tương đồng | Ở mức nào so với chuyền khác, khách khác? | Tỷ lệ lỗi hai chuyền cùng may áo sơ mi | So chuyền áo thun với chuyền áo khoác |

*Bảng 3.2. Ba loại so sánh và bẫy thường gặp.*

## 6. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong ebook | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang hoặc cột, có đường mục tiêu | PT 03, 08, 17, 18, 20, 21, 32, 35 |
| Nguyên nhân nào lớn nhất? | Pareto (cột xếp hạng kèm đường lũy kế) | PT 10, 23 |
| Thay đổi theo thời gian thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 04, 19, 27, 33 |
| Phần nào tạo ra mức tăng, mức giảm, mất đi qua từng bước? | Thác nước, cột âm dương, phễu | PT 02, 06, 13, 28, 30, 38, 39, 42 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán | PT 07, 41 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 01, 09, 15, 24, 29, 31, 36 |
| Kế hoạch và thực tế, trước và sau? | Quả tạ | PT 12, 25, 40 |
| So các nhóm trên hai, ba chỉ số? | Cột nhóm | PT 05, 14, 16, 26, 37 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 11, 22, 34 |

*Bảng 3.3. Chọn loại biểu đồ theo câu hỏi.*

## 7. Cấp độ dữ liệu và lộ trình 90 ngày

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân cấp độ và lộ trình là nhận định của tác giả, không phải chuẩn ngành.

Không ai cần nắm cả 42 phân tích cùng lúc. Cách hiệu quả nhất là đi theo một đơn hàng từ đầu tới cuối, hiểu tiền được tạo ra và mất đi ở đâu, bắt đầu từ một nhóm nhỏ chỉ số có tác động lớn, thống nhất định nghĩa với người dùng, rồi mở rộng dần theo mùa hàng.

### Nhà máy của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết nhà máy mình đang ở cấp độ nào về dữ liệu, vì mỗi cấp cần một nhóm phân tích khác nhau. Nhà máy may, giày thường có dữ liệu chấm công và kế toán khá đầy đủ, nhưng sản lượng công đoạn, định mức thực tế và nguyên nhân lỗi lại nằm trên phiếu giấy và không nối được với mã đơn hàng.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Bảng tính và phiếu giấy; mỗi phòng một mã hàng; chỉ biết lãi lỗ theo tháng | PT 03, 06, 08, 17, 27, 34: khách hàng, giá thành, chi phí mỗi phút, hiệu suất, giao hàng, giờ làm |
| 2. Chuẩn hóa | Một mã đơn hàng dùng chung từ chào giá tới quyết toán; định nghĩa chỉ số thống nhất; báo cáo theo tuần | Thêm PT 04, 07, 11, 13, 16, 23, 24, 30, 37: giá phút, lợi nhuận đơn, tiến độ, định mức, năng lực, lỗi, hải quan, dòng tiền |
| 3. Dự báo và tối ưu | Dữ liệu công đoạn tự động; dự báo trễ, mô phỏng thuế và khách hàng; tối ưu xếp chuyền | Thêm PT 09, 19, 31, 36, 39, 41, 42: thuế, học việc, xuất xứ, kỹ năng, hòa vốn, năng lượng, truy xuất |

*Bảng 4.1. Ba cấp độ trưởng thành phân tích dữ liệu nhà máy gia công. Nguồn: nhận định của tác giả.*

### Kế hoạch 90 ngày để hiểu nhà máy gia công

1. **Ngày 1-30: đi theo một đơn hàng.** Chọn một đơn vừa xuất xong. Lấy bảng giá đã chào, rồi lần lượt hỏi từng phòng để dựng lại giá thành thực tế. Đứng ở bàn cắt nửa ngày, cuối chuyền nửa ngày và ở khu hoàn thiện nửa ngày. Vẽ lại cây chỉ số nhóm B và nhóm D cho chính nhà máy mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai ghi.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 06, 08, 13, 17, 23, 27, 34, 37), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với phòng kỹ thuật, sản xuất, nhân sự, xuất nhập khẩu và kế toán. Đặc biệt thống nhất bộ phút chuẩn và bộ định mức dùng chung.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ một khách hàng lớn có biên giảm ba quý liên tiếp. Đi xuống cây chỉ số để tìm nguyên nhân, nối dữ liệu bằng mã đơn hàng, trình bày kết quả và đề xuất hành động trước khi chào giá mùa sau.

### Vai trò của AI trong nhà máy may, da giày

Đến năm 2027, AI có thể hỗ trợ nhà máy gia công ở ba tầng: tự động phát hiện bất thường (định mức vượt ngưỡng ngay bàn cắt đầu, chuyền chậm hơn đường học việc, người sắp chạm giới hạn làm thêm), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao biên của khách A giảm trong ba quý qua?") và hỗ trợ quyết định (gợi ý giá chào, cách xếp chuyền, đơn nên kéo sớm).

AI chỉ trả lời đúng khi nhà máy đã có định nghĩa chỉ số thống nhất. Nếu phòng kinh doanh dùng phút chuẩn của khách còn xưởng dùng phút chuẩn của mình, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: thứ tự đúng là tư duy, mã dữ liệu chung từ đơn hàng tới tờ khai và định nghĩa chỉ số trước, AI sau. Dữ liệu trong nhà máy còn gồm lương, giờ làm của từng người và giá bán cho từng khách, nên một AI Agent hỏi đáp dữ liệu cần được kiểm soát ai được xem gì và truy vết được mọi câu trả lời.

- Đi theo một đơn hàng thật từ chào giá tới thu tiền, rồi bắt đầu từ 8-10 chỉ số cốt lõi.
- Data Analyst và Business User cần thống nhất bộ phút chuẩn, bộ định mức và ngày cam kết gốc trước khi làm báo cáo.
- AI hiệu quả nhất khi đứng trên nền dữ liệu đã chuẩn hóa và nối được bằng một mã đơn hàng duy nhất.

## 8. Bộ số giả định dùng chung

Mọi ví dụ trong file PT dùng "Công ty May - Giày Minh Họa". Khi soạn bài giảng hoặc case study nối tiếp nhiều phân tích, giữ các số này để kết quả khớp nhau:

| Thông số giả định | Giá trị |
|---|---|
| Quy mô | 40 chuyền may, 2.000 công nhân may trực tiếp, bốn chuyền giày |
| Phút có mặt mỗi tháng | 2.000 người × 26 ngày × 480 phút = 24,96 triệu |
| Hiệu suất bình quân | 52%, tức khoảng 13 triệu phút chuẩn mỗi tháng |
| Tổng chi phí xưởng | 39 tỷ đồng mỗi tháng, tức khoảng 3.005 đồng mỗi phút (11,6 xu) |
| Giá gia công bình quân | 3.120 đồng mỗi phút (12,0 xu) |
| Doanh thu | Khoảng 1.000 tỷ đồng mỗi năm; khách A 46%, B 18%, C 12%, D 9%, năm khách nhỏ mỗi khách 3% |
| Tỷ giá quy đổi | 26.000 đồng một USD |

## 9. Khác biệt giữa các bản PDF

Skill theo bản ebook 143 trang đã rà soát ngày 23/12/2026. Người dùng cầm bản 147 trang ngày 22/12/2026 sẽ thấy khác ở các chỗ sau:

| PT | Bản 22/12 ghi | Bản hiện tại | Vì sao |
|---|---|---|---|
| 01 | CMT chiếm 18% doanh thu | 22% | 18% làm giá mỗi phút thấp hơn chi phí mỗi phút mà vẫn có lãi gộp |
| 07 | Chuyển phút từ khách A sang B sẽ tăng lợi nhuận | Chỉ khi đóng góp mỗi phút của B cao hơn | Biên phần trăm cao chưa chắc đã là đóng góp mỗi phút cao |
| 09 | Thuế 16,5% cho áo khoác | Áo nỉ cotton, mã 6110.20.20 | Mức thuế gắn với mã hàng |
| 13 | "Cắt thừa" là một nguyên nhân vượt định mức | "Vải lẻ cuối cây" | Cắt dư không làm tăng số mét trên mỗi sản phẩm cắt |
| 18, 20 | 369 giây là thời gian may cả sản phẩm | Thời gian của một cụm tám công đoạn | Cả áo sơ mi cần khoảng 22 phút chuẩn |
| 25 | Không quá 10 lỗi nặng | Không quá 10 sản phẩm có lỗi nặng | AQL đếm sản phẩm |
| 29 | Chênh lệch gần như trọn ở vận tải | Khoảng bốn phần năm | 3,2 trên 3,9 điểm |
| 32 | Bình quân nghỉ việc 3,4% | 3,9% | Khớp hơn với cơ cấu thâm niên |

## 10. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|----|------------|------------|
| ABC | Activity-Based Costing | Tính chi phí theo hoạt động |
| AQL | Acceptable Quality Limit | Mức chất lượng chấp nhận trong kiểm mẫu |
| CAD | Computer-Aided Design | Thiết kế có máy tính hỗ trợ |
| CM | Cut and Make | Phần giá gia công |
| CMT | Cut - Make - Trim | Gia công thuần túy, khách cấp nguyên phụ liệu |
| C/O | Certificate of Origin | Giấy chứng nhận xuất xứ |
| CPTPP | Comprehensive and Progressive Agreement for Trans-Pacific Partnership | Hiệp định Đối tác Toàn diện và Tiến bộ xuyên Thái Bình Dương |
| DHU | Defects per Hundred Units | Số lỗi trên 100 sản phẩm |
| DPP | Digital Product Passport | Hộ chiếu số sản phẩm |
| ERP | Enterprise Resource Planning | Hoạch định nguồn lực doanh nghiệp |
| EUDR | EU Deforestation Regulation | Quy định chống phá rừng của EU |
| EVFTA | EU - Vietnam Free Trade Agreement | Hiệp định Thương mại tự do Việt Nam - EU |
| FDI | Foreign Direct Investment | Đầu tư trực tiếp nước ngoài |
| FOB | Free On Board | Giá giao lên tàu; trong ngành còn chỉ phương thức mua đứt bán đoạn |
| HHI | Herfindahl-Hirschman Index | Chỉ số đo mức tập trung |
| HS | Harmonized System | Hệ thống mã phân loại hàng hóa |
| HRM | Human Resource Management | Quản lý nhân sự |
| IE | Industrial Engineering | Kỹ thuật công nghiệp, định mức thời gian |
| MES | Manufacturing Execution System | Hệ thống điều hành sản xuất |
| MFN | Most Favoured Nation | Thuế tối huệ quốc |
| OBM | Original Brand Manufacturing | Sản xuất bán bằng thương hiệu riêng |
| ODM | Original Design Manufacturing | Tự thiết kế và sản xuất |
| OTIF | On Time In Full | Giao đúng hạn, đủ số lượng |
| PLM | Product Lifecycle Management | Quản lý phát triển sản phẩm |
| PPH | Pairs per Person per Hour | Số đôi trên người mỗi giờ |
| RFID | Radio Frequency Identification | Nhận dạng bằng sóng vô tuyến |
| RFT | Right First Time | Tỷ lệ đạt ngay lần đầu |
| SMV | Standard Minute Value | Phút chuẩn |
| T&A | Time and Action | Lịch tiến độ đơn hàng |
| UFLPA | Uyghur Forced Labor Prevention Act | Đạo luật của Mỹ về ngăn chặn lao động cưỡng bức người Duy Ngô Nhĩ |

*Bảng B.1. Thuật ngữ dùng trong ebook.*

## Nguồn

- [1] [Vietnam.vn: Xuất khẩu dệt may Việt Nam đạt gần 37 tỷ USD sau 11 tháng](https://www.vietnam.vn/xuat-khau-det-may-viet-nam-dat-gan-37-ti-usd-sau-11-thang)
- [2] [Vietnam.vn: Dệt may Việt Nam giữ nhịp xuất khẩu, dồn lực xanh hóa chuỗi cung ứng](https://www.vietnam.vn/det-may-viet-nam-giu-nhip-xuat-khau-don-luc-xanh-hoa-chuoi-cung-ung)
