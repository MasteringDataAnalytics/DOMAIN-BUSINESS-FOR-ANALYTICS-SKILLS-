---
name: domain-industry-banle
description: 'Kiến thức domain ngành Bán lẻ Việt Nam (Domain-Industry_Banle) - 35 phân tích dữ liệu chuỗi bán lẻ, 5 nhóm: doanh số, vận hành, marketing và khách hàng, quản trị hàng hóa, tài chính và nhà cung cấp; kèm cây chỉ số, công thức, chẩn đoán theo triệu chứng, bối cảnh 2025-2027 và công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về chuỗi siêu thị, cửa hàng tiện lợi, điện máy, thời trang, nhà thuốc, kể cả khi không nhắc tên skill - SSSG, LFL, lượt khách, tỷ lệ chuyển đổi, AOV, CLV, đa kênh, BOPIS, vòng quay tồn kho, tỷ lệ có hàng, hao hụt, GMROI, khuyến mại, giảm giá xả hàng, độ co giãn giá, chi phí mặt bằng, năng suất cửa hàng, ăn mòn doanh số, nhãn riêng, planogram, tinh gọn mã hàng; câu như "doanh số tăng là nhờ khách đông hơn hay nhờ tăng giá". Không dùng cho phân tích riêng sàn thương mại điện tử hoặc để dựng ebook PDF.'
---

# Domain-Industry_Banle

Giúp Data Analyst và Business User trong chuỗi bán lẻ đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động cụ thể ở cửa hàng, ngành hàng hay nhà cung cấp. Nền tảng là 35 phân tích (PT 01-35) chia 5 nhóm, dựa trên khung của Umbrex, được Mastering Data Analytics (MDA) biên soạn lại cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("doanh số tăng mà lãi giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `E.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, hệ thống, so sánh, chọn biểu đồ, lộ trình, thuật ngữ | `references/conventions.md` |
| Thị trường, doanh nghiệp tiêu biểu, quy định, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/retail_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Doanh số | 01-09 | Cửa hàng hiện hữu, lượt khách và chuyển đổi, hoàn trả, địa điểm, mùa vụ, đa kênh, CLV, bán chéo, không khí cửa hàng |
| B. Vận hành | 10-19 | Tồn kho, có hàng, chi phí hoàn tất đơn online, không gian kệ, BOPIS, mặt bằng, năng suất lao động, đóng cửa, mở rộng và ăn mòn, nguồn hàng bền vững |
| C. Marketing | 20-25 | Giá và giảm giá, khuyến mại, khách hàng thân thiết, phân khúc, hình ảnh thương hiệu, pop-up và sự kiện |
| D. Quản trị hàng hóa | 26-32 | Biên theo ngành hàng, nhãn riêng, tuân thủ trưng bày, tinh gọn mã hàng, xả hàng, chiến lược hàng hóa, trưng bày trực quan |
| E. Tài chính | 33-35 | GMROI, hao hụt, hiệu quả nhà cung cấp |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo doanh số tháng") thành câu hỏi ("vì sao doanh số khu vực miền Tây tăng 8% mà lợi nhuận gộp giảm?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: tập cửa hàng so sánh (đủ bao nhiêu tháng, có tính cửa hàng đang sửa không); doanh thu trước hay sau hoàn trả, chiết khấu và VAT; tăng trưởng danh nghĩa hay thực. Sai một trong ba thì mọi kết luận phía sau đều sai, nên kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Hóa đơn nhiều hơn lượt khách, mã hàng đổi mã giữa kỳ, đơn online ghi nhận ở cả kho và cửa hàng, tồn kho âm, giá vốn bình quân bị cập nhật hồi tố. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng kỳ năm trước (cùng số ngày Tết, cùng số ngày cuối tuần), kế hoạch, hoặc cửa hàng cùng định dạng, và nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (vận hành vùng, ngành hàng, marketing, mua hàng) và thời điểm, kèm chỉ số theo dõi.

## Công cụ tính

```bash
python3 scripts/retail_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/retail_metrics.py luot_khach_chuyen_doi '{"truoc":{"luot_khach":10000,"hoa_don":3000,"doanh_thu":450},"nay":{"luot_khach":9880,"hoa_don":3050,"doanh_thu":480}}'
```

| Lệnh | Dùng cho |
|---|---|
| `sssg`, `luot_khach_chuyen_doi`, `gia_luong_co_cau` | Tăng trưởng cửa hàng hiện hữu với tập so sánh đúng; tách doanh thu thành lượt khách, chuyển đổi, giá trị đơn; tách giá, lượng, cơ cấu |
| `clv`, `chi_so_mua_vu` | Giá trị vòng đời theo lợi nhuận gộp; mùa vụ |
| `ton_kho`, `co_hang`, `hao_hut`, `xa_hang` | Vòng quay, số ngày tồn, GMROI; tỷ lệ có hàng và doanh thu mất; hao hụt; tỷ lệ bán hết và biên sau giảm giá |
| `khuyen_mai`, `co_gian_gia`, `doi_chung` | Lợi nhuận tăng thêm thực của khuyến mại; độ co giãn giá; hiệu quả so với nhóm đối chứng |
| `mat_bang`, `an_mon`, `dau_tu` | Tỷ lệ chi phí thuê, doanh thu hòa vốn; ăn mòn khi mở điểm mới; NPV, IRR |
| `tap_trung`, `pareto` | Phụ thuộc nhà cung cấp; xếp hạng nguyên nhân |

Script báo lỗi khi đầu vào vô lý (hóa đơn nhiều hơn lượt khách, bán nhiều hơn nhập). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích bán lẻ

- **Gọi tăng trưởng tổng là tăng trưởng cửa hàng.** Chuỗi mở mới nhanh có thể tăng 20% doanh số trong khi cửa hàng hiện hữu đi lùi. Luôn tách SSSG.
- **Đọc tăng trưởng danh nghĩa như tăng trưởng lượng.** 11 tháng 2026, tổng mức bán lẻ tăng 13,9% danh nghĩa nhưng 8,4% thực; một chuỗi báo tăng 10% có thể gần như không bán thêm được hàng.
- **So tháng có Tết với tháng không có Tết.** Tết âm lịch dịch chuyển giữa tháng 1 và tháng 2; so theo cùng số ngày trước Tết.
- **Tính ROI khuyến mại bằng doanh thu.** Phải dùng lợi nhuận gộp tăng thêm, trừ phần khách mua dồn trước, mua ít đi sau và ăn mòn mã khác.
- **Coi doanh số kênh online là doanh số tăng thêm.** Một phần là khách cửa hàng chuyển kênh; đơn nhận tại cửa hàng không nên ghi trùng.
- **Lấy giá trị đơn tăng làm tín hiệu tốt.** Kiểm tra số sản phẩm mỗi đơn; tăng chỉ nhờ giá là cửa hàng đang mất khách.
- **Cắt mã chậm bán chỉ theo doanh số.** Có mã kéo khách hoặc nằm trong giỏ của khách giá trị cao; xem lợi nhuận mã và tỷ lệ đơn có mã đó.
- **Đặt tỷ trọng bán lẻ hiện đại của hai nguồn trên cùng một trục.** Số dao động từ 19% tới 30% tùy định nghĩa.

## Trung thực với con số

- **"Chuỗi Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: tỷ lệ chuyển đổi tại cửa hàng, chi phí giao hàng và tỷ lệ giao thất bại, số thành viên chương trình khách hàng thân thiết, NPS, tỷ trọng nhãn riêng, hao hụt. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, chỉ cách tự đo, và nếu dẫn mốc quốc tế (NRF, IHL Group) thì ghi rõ là của Mỹ và năm của số.
- **Cùng chỉ số, nhiều con số.** Quy mô thương mại điện tử 2025 là 25 tỷ USD theo e-Conomy SEA hoặc khoảng 31 tỷ USD theo Bộ Công Thương. Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`.
- **Pháp lý là thông tin tham khảo.** Với khuyến mại, dữ liệu cá nhân, hóa đơn điện tử, thương mại điện tử, kèm khuyến nghị xác nhận tại văn bản gốc. Hạn mức khuyến mại sau Nghị định 239/2026/NĐ-CP còn chờ hướng dẫn.
- **Dữ liệu khách hàng là dữ liệu cá nhân.** Từ 1/1/2026, phân tích khách hàng cần cơ sở pháp lý và sự đồng ý theo Luật Bảo vệ dữ liệu cá nhân. File có tên, số điện thoại, địa chỉ thì không chép lại trong kết quả; dùng mã khách.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Lượt khách giảm, giá trị đơn tăng nhờ giá"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (giám đốc vùng, quản lý cửa hàng, trưởng ngành hàng, marketing, mua hàng, tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số, bộ lọc chính là cửa hàng, định dạng cửa hàng, ngành hàng và kỳ so sánh cùng kỳ.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (lượt khách × chuyển đổi × giá trị đơn bằng doanh thu, tồn đầu cộng nhập trừ bán bằng tồn cuối), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
