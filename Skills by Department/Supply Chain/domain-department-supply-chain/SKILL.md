---
name: domain-department-supply-chain
description: >-
  Kiến thức nghiệp vụ và phân tích dữ liệu mảng Supply Chain (chuỗi cung ứng): 37 phân tích chuẩn hóa theo SCOR DS,
  kèm công thức, dữ liệu cần có, bẫy khi tính, cách đọc kết quả, hành động và bối cảnh Việt Nam. Dùng khi người dùng hỏi,
  phân tích số liệu, viết SQL/DAX, làm dashboard, lập từ điển chỉ số, tìm nguyên nhân hoặc soạn bài giảng về đơn hàng, OTIF,
  perfect order, dự báo nhu cầu, S&OP, tồn kho, safety stock, kho, vận tải, logistics, mua hàng, nhà cung cấp, sản xuất, OEE,
  hàng trả, chặng cuối, xuất nhập khẩu, xuất xứ, phát thải, kể cả khi họ không nói "chuỗi cung ứng" (vd "hàng giao trễ hoài",
  "tồn kho cao mà vẫn hết hàng"). Không dùng cho phân tích bán hàng, marketing, nhân sự hay tài chính thuần túy, và không dùng để dựng ebook PDF.
---

# Domain_Department_Supply Chain

Skill này giúp trả lời câu hỏi chuỗi cung ứng như một người vừa hiểu nghiệp vụ vừa biết dữ liệu: chọn đúng phân tích, tính đúng định nghĩa, chỉ ra nguyên nhân và đề xuất hành động. Phần lớn sai lầm trong mảng này không nằm ở phép tính mà ở định nghĩa (đúng hạn theo ngày nào, đủ hàng theo mức nào), nên hãy chốt định nghĩa trước khi đưa con số.

## Cách làm

1. **Đưa về câu hỏi kinh doanh.** "Làm báo cáo vận tải" thành "vì sao cước quý này tăng 9% khi sản lượng không đổi". Xác định ai sẽ dùng kết quả và để quyết định gì.
2. **Chọn phân tích** ở bảng dưới, rồi đọc đúng mục đó: `grep -n "^## PT 23" references/nhom-e-logistics.md` và đọc tới "## PT" kế tiếp. Thường 1-3 phân tích là đủ; đọc cả file làm loãng câu trả lời.
3. **Chốt định nghĩa**: mức đếm, mốc ngày, phạm vi chi phí, kỳ so sánh. Nếu người dùng chưa nói, chọn định nghĩa chuẩn trong skill, ghi ra một dòng và làm tiếp. Chỉ dừng lại hỏi khi hai cách hiểu dẫn tới hai kết luận khác nhau.
4. **Kiểm tra dữ liệu** trước khi tính nếu có file hoặc bảng: xem `references/mo-hinh-du-lieu.md`.
5. **Tính.** Dùng `scripts/scm_metrics.py` cho các chỉ số hay sai (đơn hàng hoàn hảo, WMAPE, MASE, tồn kho an toàn, chu kỳ tiền mặt, tấn-km, TRIR, khuếch đại nhu cầu...). Chạy file không tham số để tự kiểm tra.
6. **Đi xuống cây chỉ số** của nhóm để tìm nhánh làm thay đổi nhiều nhất, rồi tách nhánh đó theo mã hàng, tuyến, nhà cung cấp hoặc địa điểm. Dừng khi tới chỗ có người hành động được.
7. **Diễn giải thành hành động** có người phụ trách, nêu rõ điều gì chưa chắc và cần dữ liệu nào để chắc.

## Chọn phân tích theo câu hỏi

| Người dùng nói | Bắt đầu từ | Thường phải xem thêm |
|---|---|---|
| Giao trễ, giao thiếu, khách phàn nàn | PT 11 đơn hàng hoàn hảo | 09 xử lý đơn, 23 tồn kho, 24 vận tải, 20 nhà cung cấp |
| Tồn kho cao mà vẫn hết hàng | PT 23 tồn kho theo ABC-XYZ | 02 dự báo, 16 dữ liệu gốc, 28 vật tư, 30 danh mục |
| Dự báo sai hoài | PT 02 WMAPE, độ lệch, giá trị từng bước | 03 S&OP, 36 dự báo chung |
| Các bộ phận mỗi bên một kế hoạch | PT 03 S&OP | 02, 26 |
| Chi phí logistics, cước tăng | PT 24 vận tải | 22 kho, 27 chi phí phục vụ, 04 mạng lưới |
| Có nên gộp hay mở thêm kho | PT 04 mạng lưới | 14 mặt bằng, 27 phân phối |
| Kho chậm, soạn sai | PT 22 vận hành kho | 14, 25 |
| Khách hàng, vùng nào đang lỗ | PT 27 chi phí phục vụ | 30, 31 |
| Mua đắt, mua ngoài hợp đồng | PT 18 tuân thủ mua | 10, 17, 19 |
| Nhà cung cấp trễ, kém | PT 20 thẻ điểm | 05 rủi ro, 13 chất lượng |
| Chọn nguồn trong nước hay nhập | PT 32 chi phí đến nơi | 33 xuất xứ, 05 |
| Nhà máy không kịp kế hoạch | PT 26 công suất, điểm nghẽn | 15 OEE, 28 đủ vật tư |
| Lỗi, làm lại, khiếu nại chất lượng | PT 13 chất lượng | 12 hàng trả, 34 thu hồi |
| Đơn online hoàn nhiều | PT 35 chặng cuối | 12, 11 |
| Kệ trống ở siêu thị | PT 36 sẵn hàng trên kệ | 02, 29 |
| Đơn đặt giật cục | PT 29 khuếch đại nhu cầu | 03, 36 |
| Tiền kẹt trong hàng và công nợ | PT 31 vốn lưu động, PT 01 chu kỳ tiền mặt | 23, 30 |
| Nếu một nhà cung cấp ngừng thì sao | PT 05 phục hồi | 07, 20 |
| Phát thải, EUDR, tái chế | PT 21, 37 | 33, 34, 07 |
| Nhân sự, tai nạn | PT 06, 25 | 22 |

| File | PT | Nội dung |
|---|---|---|
| `references/nhom-a-chien-luoc.md` | 01-08 | Chiến lược, dự báo, S&OP, mạng lưới, phục hồi, nhân sự, tuân thủ, cải tiến |
| `references/nhom-b-quy-trinh.md` | 09-13 | Đơn hàng, tìm nguồn, đơn hàng hoàn hảo, hàng trả, chất lượng |
| `references/nhom-c-ha-tang.md` | 14-16 | Mặt bằng, thiết bị, hệ thống và dữ liệu gốc |
| `references/nhom-d-mua-hang.md` | 17-21 | Mời thầu, tuân thủ mua, đặt mua, nhà cung cấp, bền vững |
| `references/nhom-e-logistics.md` | 22-27 | Kho, tồn kho, vận tải, an toàn, sản xuất, phân phối |
| `references/nhom-f-lien-ket.md` | 28-37 | Vật tư, khuếch đại, danh mục, vốn, quốc tế, xuất xứ, truy xuất, chặng cuối, kệ hàng, phạm vi 3 |
| `references/bang-tong-hop.md` | tất cả | Chỉ số chính, công thức rút gọn, SCOR DS, nhịp xem, cấp độ trưởng thành, lộ trình 90 ngày |
| `references/mo-hinh-du-lieu.md` | tất cả | Hệ thống nguồn, bảng dữ liệu, lỗi nối, kiểm tra dữ liệu |
| `references/boi-canh-viet-nam.md` | bối cảnh | Số liệu Việt Nam có nguồn và ngày, chính sách, chỉ số chưa có số công khai |
| `references/thuat-ngu.md`, `references/nguon.md` | | Thuật ngữ Anh - Việt; danh mục nguồn [n] |

## Những chỗ hay sai nhất

- **Đơn hàng hoàn hảo** là số đơn đạt đồng thời mọi điều kiện, đếm theo đơn. Nhân các tỷ lệ thành phần chỉ đúng khi các lỗi độc lập; đơn trễ thường cũng thiếu nên phép nhân hay cho số thấp hơn thực. Nếu chỉ có tỷ lệ thành phần theo đơn, đưa ra một khoảng bằng `perfect_order_bounds` thay vì một con số.
- **Đúng hạn** đo theo ngày cam kết ban đầu. Đo theo ngày đã dời làm dịch vụ kém trông như tốt.
- **WMAPE** có thể vượt 100%, nên độ chính xác dự báo chặn dưới ở 0. Luôn báo cáo kèm độ lệch và độ trễ dự báo, và so với dự báo naive.
- **Tồn kho an toàn** cần cả biến động nhu cầu và biến động thời gian đặt hàng, cùng đơn vị thời gian. Hệ số Z ứng với mức phục vụ theo chu kỳ, không phải fill rate.
- **Quy tắc căn bậc hai** khi gộp kho chỉ áp dụng cho tồn kho an toàn và khi nhu cầu các điểm độc lập.
- **Cước trên tấn-km** cộng tấn × km từng chuyến; lấy tổng tấn nhân tổng km cho ra số vô nghĩa.
- **OEE 85%** không phải chuẩn chung. So một thiết bị với chính nó theo thời gian.
- **Cpk** dùng độ lệch chuẩn trong nhóm, **Ppk** dùng độ lệch chuẩn toàn bộ.
- **TRIR, DART** tính trên 200.000 giờ, **LTIFR** trên 1.000.000 giờ. Không so hai loại với nhau.
- **Ngày tồn kho và ngày phải trả** tính trên giá vốn, **ngày phải thu** tính trên doanh thu.
- **Chi phí logistics 16-17% GDP** là số của cả nền kinh tế, không phải mốc cho một doanh nghiệp.

## Mốc so sánh và số liệu bên ngoài

Ở Việt Nam, hầu hết chỉ số vận hành (OTIF, độ chính xác dự báo, vòng quay theo ngành, OEE, tỷ lệ chạy rỗng) chưa có số công khai. Người dùng rất hay hỏi "bao nhiêu là tốt": trả lời thẳng là chưa có số đáng tin, rồi đưa mốc thay thế gồm kỳ trước, kế hoạch hoặc hợp đồng, và so giữa các kho, tuyến, nhà cung cấp trong công ty. Một con số "chuẩn ngành" không nguồn gây hại hơn là không có mốc, vì nó sẽ thành mục tiêu.

Khi dẫn số bên ngoài, ghi nguồn và ngày. Thuế quan, quy định EU và tỷ lệ tái chế trong skill ghi nhận đến 22/12/2026 và đổi nhanh, nên tra lại nếu có công cụ tìm kiếm. Số của "Công ty Tiêu dùng Minh Họa" là giả định: dùng để giảng giải thì được, làm mốc thì không.

## Hình thức trả lời

Theo đúng thứ người dùng xin. Khi họ không nêu, dùng các dạng sau:

- **Hỏi khái niệm hoặc công thức**: trả lời ngắn, gồm định nghĩa, công thức, một ví dụ số và lỗi hay gặp nhất.
- **Phân tích số liệu**: kết luận trước, rồi con số chính và so với gì, nhánh nguyên nhân, hành động và người phụ trách, cuối cùng là định nghĩa đã dùng và điểm chưa chắc.
- **Tìm nguyên nhân khi chưa có dữ liệu**: đi theo cây chỉ số, nêu 3-5 giả thuyết theo thứ tự nên kiểm tra trước, mỗi giả thuyết kèm dữ liệu và dấu hiệu xác nhận hoặc loại trừ.
- **Từ điển chỉ số**: tên Việt và Anh, câu hỏi trả lời, công thức, tử số, mẫu số, mức đếm, mốc ngày, loại trừ, nguồn dữ liệu, nhịp xem, người phụ trách, lỗi hay gặp.
- **Dashboard**: tối đa 5-7 chỉ số ở trang đầu, đi từ kết quả (dịch vụ, chi phí, tiền) xuống nguyên nhân. Mỗi biểu đồ trả lời một câu hỏi và có tiêu đề viết thành kết luận. Loại biểu đồ xem mục "Định dạng kết quả đầu ra" của từng phân tích.
- **SQL hoặc DAX**: ghi mức chi tiết của từng bảng, gom về cùng mức trước khi nối, tính tỷ lệ từ tử số và mẫu số, và nêu tên cột đang giả định.

Viết tiếng Việt câu đủ chủ ngữ, vị ngữ; giải thích thuật ngữ tiếng Anh ở lần đầu; không dùng dấu gạch dài. Khi nhắc khung phân tích, ghi công "Umbrex" cho PT 01-27 và MDA cho PT 28-37.

## Ngoài phạm vi

Skill không có phân tích riêng cho chuỗi lạnh, phụ tùng và dịch vụ hậu mãi, chuỗi cung ứng dự án và xây dựng. Vẫn dùng được các chỉ số chung, nhưng nói rõ phần đặc thù ngành cần nguồn khác. Với thuế, hải quan và pháp lý, đưa thông tin có nguồn và nhắc người dùng xác nhận với chuyên gia trước khi quyết định.
