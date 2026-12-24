---
name: domain-industry-fnb
description: 'Kiến thức domain ngành F&B Việt Nam (Domain-Industry_FnB) - 32 phân tích dữ liệu chuỗi nhà hàng, cà phê, trà sữa, 8 nhóm: doanh thu cửa hàng, thực đơn và giá, giá vốn, vận hành và nhân sự, lợi nhuận cửa hàng, kênh bán, khách hàng, mạng lưới; kèm công thức, cây chỉ số, chẩn đoán theo triệu chứng, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về quán, chuỗi ăn uống, kể cả khi không nhắc tên skill - SSSG, lượt khách, hóa đơn bình quân, food cost, prime cost, giá vốn lý thuyết, hao hụt, hết món, xếp ca, vòng quay bàn, RevPASH, hòa vốn, tiền thuê, ShopeeFood, GrabFood, hoa hồng, combo, voucher, hội viên, RFM, CLV, chọn mặt bằng, ăn mòn, nhượng quyền, đóng cửa hàng; câu như "quán đông mà sao không có lãi". Không dùng cho hàng tiêu dùng nhanh đóng gói (dùng domain-industry-tieudungnhanh), chuỗi bán lẻ (dùng domain-industry-banle) hay dựng ebook PDF.'
---

# Domain-Industry_FnB

Giúp Data Analyst và Business User trong chuỗi nhà hàng, cà phê đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động cụ thể ở từng cửa hàng, từng ca, từng món. Nền tảng là 32 phân tích (PT 01-32) chia 8 nhóm, do Mastering Data Analytics (MDA) chọn lọc và biên soạn cho Việt Nam, có tham khảo khung của Umbrex, số liệu có nguồn đến 12/2026.

Chuỗi F&B sản xuất và bán ngay tại cửa hàng của mình, nên đơn vị phân tích là **cửa hàng, ngày, khung giờ, ca**. Mang cách phân tích hàng tiêu dùng nhanh (độ phủ, nhà phân phối, tháng) vào đây sẽ bỏ qua đúng những thứ quyết định lãi lỗ: giờ công, phần chênh giá vốn, tiền thuê.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("đông khách mà không có lãi") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `H.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, hệ thống, so sánh, chọn biểu đồ, nhịp đọc số, lộ trình, thuật ngữ | `references/conventions.md` |
| Thị trường, kết quả các chuỗi, lương, thuế, mặt bằng, quy định, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/fnb_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Doanh thu cửa hàng | 01-04 | Tăng trưởng cùng cửa hàng, lượt khách và hóa đơn bình quân, doanh thu trên m², khung giờ và mùa vụ |
| B. Thực đơn và giá | 05-07 | Ma trận thực đơn, độ nhạy với giá, khuyến mại, combo, gọi thêm |
| C. Giá vốn và nguyên liệu | 08-11 | Giá vốn lý thuyết và thực tế, hao hụt, hết món, giá nguyên liệu |
| D. Vận hành và nhân sự | 12-16 | Xếp ca, vòng quay bàn, thời gian phục vụ, nghỉ việc, an toàn thực phẩm |
| E. Lợi nhuận cửa hàng | 17-20 | Lãi lỗ cửa hàng, chi phí gốc, tiền thuê, hòa vốn và kịch bản 2027 |
| F. Kênh bán | 21-23 | Lợi nhuận góp theo kênh, chi tiêu trên ứng dụng giao hàng, bán thêm hay thay thế |
| G. Khách hàng | 24-27 | Giữ chân hội viên, phân nhóm khách, giá trị vòng đời, đánh giá |
| H. Mạng lưới cửa hàng | 28-32 | Chọn mặt bằng, hoàn vốn, ăn mòn, nhượng quyền, rà soát danh mục |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo cửa hàng") thành câu hỏi ("vì sao lợi nhuận khu trung tâm giảm 3 điểm dù doanh thu vẫn tăng?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Hỏi hoặc suy ra mô hình cửa hàng.** Kiosk, quán cà phê, trà sữa, nhà hàng lẩu có cấu trúc chi phí khác nhau; một tỷ lệ tốt ở mô hình này là xấu ở mô hình khác.
3. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
4. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: doanh thu trước hay sau thuế và giảm giá; cửa hàng bao nhiêu tháng tuổi thì là cửa hàng cũ; hoa hồng ứng dụng ghi là chi phí hay trừ thẳng vào doanh thu. Sai một trong ba thì mọi kết luận phía sau đều sai, nên kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
5. **Kiểm tra dữ liệu.** Mã món và mã cửa hàng khác nhau giữa máy bán hàng và ứng dụng giao hàng, cửa hàng ghi hủy bằng không, bếp bấm "xong" hàng loạt, hóa đơn hủy, kiểm kê sai. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
6. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
7. **So với một mốc**: cùng kỳ năm trước (căn theo ngày Tết và số ngày cuối tuần), kế hoạch, hoặc cửa hàng cùng mô hình, và nói rõ đang dùng mốc nào.
8. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc gắn với cửa hàng hoặc ca cụ thể, có người phụ trách (quản lý cửa hàng, quản lý vùng, marketing, thu mua, phát triển mạng lưới), thời điểm và cách đo lại.

## Công cụ tính

```bash
python3 scripts/fnb_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/fnb_metrics.py hoa_von '{"chi_phi_co_dinh":288,"bien_doi_phan_tram":38,"doanh_thu_hien_tai":600,"hoa_don_binh_quan":0.08}'
```

| Lệnh | Dùng cho |
|---|---|
| `sssg`, `luot_khach_hoa_don`, `doanh_thu_m2` | Tăng trưởng cùng cửa hàng và đóng góp của cửa hàng mới; tách lượt khách, giá, cơ cấu món; doanh thu trên m² |
| `ma_tran_thuc_don`, `tang_gia`, `khuyen_mai` | Xếp món vào bốn ô; độ nhạy và mức giảm lượng chấp nhận được khi tăng giá; lợi nhuận thực của khuyến mại |
| `gia_von`, `pareto`, `gia_nguyen_lieu` | Phần chênh giá vốn; xếp hạng nguyên nhân hủy, phàn nàn; tác động giá nguyên liệu lên một món |
| `xep_ca`, `ghe`, `thoi_gian_phuc_vu` | Số người cần theo giờ, giờ dư và thiếu; RevPASH, vòng quay bàn; trung vị và mức 90% |
| `lai_lo_cua_hang`, `hoa_von`, `kich_ban_chi_phi`, `tien_thue` | Lãi lỗ, chi phí gốc; điểm hòa vốn; kịch bản lương, thuế, tiền thuê, tăng giá; doanh thu cần có để trả tiền thuê |
| `kenh`, `thay_the_kenh` | Lợi nhuận góp mỗi đơn theo kênh; lãi tăng thật của giao hàng |
| `vong_doi`, `giu_chan` | CLV theo lợi nhuận góp so với CAC; tỷ lệ quay lại theo đợt gia nhập |
| `mat_bang`, `hoan_von`, `an_mon`, `nhuong_quyen`, `dong_cua_hang` | Chấm địa điểm; tháng hoàn vốn; ăn mòn tính cả khu vực; so mô hình; đóng hay giữ |
| `doi_chung` | Hiệu quả của một thay đổi so với nhóm cửa hàng không đổi |

Script báo lỗi khi đầu vào vô lý. Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích F&B

- **Gọi tăng trưởng tổng là sức khỏe của chuỗi.** Quý III/2026 doanh số hệ thống của Highlands Coffee tăng 40,7% nhưng cửa hàng cũ chỉ góp 5,7 điểm. Luôn tách tăng trưởng cùng cửa hàng.
- **Đọc hóa đơn bình quân tăng như khách chi nhiều hơn.** Giá ăn uống ngoài gia đình tăng 7,06% trong 11 tháng 2026; phần còn lại sau khi trừ giá mới là khách gọi thêm.
- **Lấy số đơn giao hàng tăng làm tin vui.** Tính lợi nhuận góp mỗi đơn, rồi trừ phần khách vốn đã mua tại quán.
- **Đo khuyến mại bằng doanh thu.** Phần giảm giá cho người vốn đã mua thường là khoản mất lớn nhất.
- **Đánh giá món bằng tỷ lệ giá vốn.** Món giá vốn 40% để lại 60.000 đồng tốt hơn món giá vốn 20% để lại 15.000 đồng.
- **Nhìn tổng giờ công cả ngày.** Giờ dư buổi chiều không bù được giờ thiếu buổi sáng.
- **Dùng thời gian chờ bình quân.** Khách nhớ lần chờ lâu nhất; xem mức 90%.
- **Khen cửa hàng ghi hủy bằng không.** Thường là không ghi; đối chiếu với phần chênh giá vốn.
- **Đánh giá cửa hàng mới bằng hai tháng khai trương**, hoặc chỉ xem báo cáo riêng của nó mà quên cửa hàng cũ bên cạnh mất khách.
- **Lấy tỷ lệ chi phí của Mỹ làm mục tiêu cho Việt Nam.** Tỷ trọng nhân công và tiền thuê ở hai nơi thường khác nhau, và chưa có số công khai để quy đổi.

## Trung thực với con số

- **"Chuỗi F&B Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ (biên 14%, tiền thuê 18%, chênh giá vốn một điểm...) làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Nhiều chỉ số chưa tìm thấy số công khai cho Việt Nam**: biên lợi nhuận cửa hàng, vốn đầu tư và thời gian hoàn vốn, doanh thu trên m², phần chênh giá vốn, tỷ lệ hủy, thời gian phục vụ, tỷ lệ quay lại, tỷ lệ thay thế kênh. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, chỉ cách tự đo, và nếu dẫn mốc quốc tế (Chipotle, Haidilao, National Restaurant Association) thì ghi rõ nước, năm và phạm vi chi phí.
- **Hai thước đo quy mô thị trường khác phạm vi.** Số của Cục Thống kê gồm cả lưu trú, số của iPOS.vn chỉ gồm F&B và là ước tính từ khảo sát. Không cộng, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo, tư vấn hoặc nội dung công khai, nhất là thuế giá trị gia tăng năm 2027 và các mục đổi nhanh ở đầu `vietnam-context.md`.
- **Pháp lý là thông tin tham khảo.** Các quy định về lương, thuế, hóa đơn, an toàn thực phẩm và dữ liệu cá nhân được đọc qua báo chí và trang tổng hợp, chưa đối chiếu với văn bản gốc; kèm khuyến nghị xác nhận tại văn bản gốc hoặc với cơ quan thuế.
- **Dữ liệu hội viên là dữ liệu cá nhân.** File có tên, số điện thoại thì không chép lại trong kết quả; dùng mã khách, và chỉ phân tích trong phạm vi khách đã đồng ý.
- **Hai chỉ số cùng xấu chưa phải là nguyên nhân.** Thiếu người ca sáng và chờ lâu ca sáng đi cùng nhau; muốn kết luận thì thử ở vài cửa hàng rồi so với nhóm đối chứng.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Ca sáng thiếu người, từ trưa tới chiều lại dư người"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi, quy ra tiền mỗi tháng khi tính được.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và nhịp ra quyết định (quản lý ca xem trong ca, quản lý cửa hàng xem mỗi ngày, quản lý vùng mỗi tuần, ban điều hành mỗi quý; bảng ở `conventions.md` mục 6), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số. Bộ lọc chính là cửa hàng, mô hình cửa hàng, khu vực, kênh, khung giờ và tuổi cửa hàng.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (số hóa đơn × hóa đơn bình quân bằng doanh thu, các khoản chi cộng lợi nhuận bằng doanh thu, tồn đầu cộng nhập trừ dùng bằng tồn cuối), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
