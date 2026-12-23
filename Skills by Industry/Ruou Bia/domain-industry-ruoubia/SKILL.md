---
name: domain-industry-ruoubia
description: 'Kiến thức domain ngành Rượu bia và đồ uống có cồn Việt Nam (Domain-Industry_Ruoubia) - 48 phân tích dữ liệu, 8 nhóm: thị trường và người tiêu dùng, thương hiệu và marketing, đổi mới sản phẩm, chuỗi cung ứng và nguyên liệu, sản xuất và chất lượng, pháp lý và tuân thủ, tài chính và tối ưu doanh thu, bền vững; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về doanh nghiệp bia, rượu, vang, kể cả khi không nhắc tên skill - sell-in, sell-out, nhồi hàng, kênh tại chỗ và mang về, mùa Tết, thuế tiêu thụ đặc biệt 65% lên 90%, giá bán qua các lớp thuế, cao cấp hóa, độ phủ điểm bán, trưng bày, OEE chiết rót, hao hụt ủ thùng, lít cồn nguyên chất, EPR bao bì, nồng độ cồn khi lái xe, nhãn hàng hóa; câu như "vì sao doanh thu giữ mà lãi giảm". Không dùng để khuyến khích uống rượu, nhắm tới người dưới 18 tuổi hay dựng ebook PDF.'
---

# Domain-Industry_Ruoubia

Giúp Data Analyst và Business User trong doanh nghiệp bia, rượu, vang và nhà phân phối đồ uống có cồn đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động tuân thủ quy định. Nền tảng là 48 phân tích (PT 01-48) chia 8 nhóm, đi từ người tiêu dùng tới thương hiệu, sản xuất, thuế và lợi nhuận, dựa trên khung của Umbrex, được Mastering Data Analytics (MDA) biên soạn lại cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("doanh thu giữ mà lãi giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: kiến thức ngành, dữ liệu, cách làm, công thức, diễn giải, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `H.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối, bản đồ phân tích, mốc tham chiếu, sổ tay công thức, thuật ngữ | `references/conventions.md` |
| Chuỗi giá trị, lớp thuế, thị trường, kênh, pháp lý, chỉ số 2027, số liệu vênh | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/beverage_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Thị trường và người tiêu dùng | 01-09 | Phân khúc, nhân khẩu học, khẩu vị vùng, xu hướng, kênh bán, dự báo mùa vụ, thương mại điện tử, khách tham quan, hội chợ |
| B. Thương hiệu và chiến lược marketing | 10-19 | Danh mục và tài sản thương hiệu, cạnh tranh, cao cấp hóa, KOL, đại sứ, phiên bản giới hạn, thủ công và đại trà, giải thưởng, trưng bày |
| C. Đổi mới và phát triển sản phẩm | 20-25 | Danh mục đổi mới, thử nghiệm hương vị, không cồn và ít cồn, ủ thùng gỗ, niên vụ, tự làm hay thuê ngoài |
| D. Chuỗi cung ứng và nguồn nguyên liệu | 26-31 | Nguyên liệu, nhà phân phối, thùng gỗ, dự báo thu hoạch, vi khí hậu, biến đổi khí hậu |
| E. Sản xuất và kiểm soát chất lượng | 32-36 | Hiệu suất nhà máy, chiết rót, chi phí ủ và lưu kho, hội đồng thử nếm, thu hồi sản phẩm |
| F. Pháp lý và tuân thủ | 37-40 | Quy định, nồng độ cồn, nhãn hàng hóa, thuế nhập khẩu và tiêu thụ đặc biệt |
| G. Tài chính và tối ưu doanh thu | 41-46 | Giá và biên theo sản phẩm, vùng; bán trực tiếp; chi phí marketing; đường ra thị trường; bao bì; khách hàng trung thành |
| H. Phát triển bền vững và môi trường | 47-48 | Thực hành bền vững, thổ nhưỡng và xuất xứ |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo sản lượng") thành câu hỏi ("vì sao biên gộp quý I giảm 2 điểm dù sản lượng sell-in tăng?"). Đủ dữ kiện thì làm luôn và nêu giả định.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md`. Chủ đề thì vào `index.md`.
3. **Khóa thước đo và kỳ.** Ba chỗ hay lệch nhất: sản xuất, sell-in (doanh nghiệp bán cho nhà phân phối) hay sell-out (bán tới người tiêu dùng); doanh thu trước hay sau thuế tiêu thụ đặc biệt; so cùng kỳ có điều chỉnh Tết âm lịch không. Bốn con số sản lượng bia 2024-2025 chênh nhau hơn một tỷ lít vì đo bốn đại lượng khác nhau. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Đơn vị két, thùng, lít, hectolit lẫn nhau; khuyến mãi hàng tặng ghi thành bán; hàng trả về, đổi lô; tồn kho nhà phân phối không cập nhật. Báo số dòng bị loại và lý do.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng kỳ âm lịch năm trước, kế hoạch, vùng hoặc kênh tương đồng; nói rõ mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc có người phụ trách, chỉ số theo dõi, và **kiểm tra ràng buộc của Luật Phòng, chống tác hại của rượu, bia** trước khi đề xuất hoạt động marketing hay bán hàng.

## Công cụ tính

```bash
python3 scripts/beverage_metrics.py list       # mọi lệnh kèm ví dụ đầu vào
python3 scripts/beverage_metrics.py gia_ban_thue '{"gia_tinh_thue_ttdb":10000,"nam":2027}'
```

| Lệnh | Dùng cho |
|---|---|
| `gia_ban_thue`, `lo_trinh_ttdb`, `co_dan_gia` | Giá đến tay người mua qua thuế tiêu thụ đặc biệt, VAT, các tầng phân phối; tác động lộ trình 2026-2031 tới giá và sản lượng; độ co giãn theo giá |
| `gia_luong_co_cau`, `bien_kenh`, `roi_marketing` | Tách thay đổi doanh thu, lợi nhuận thành giá, sản lượng, cơ cấu; biên đóng góp theo kênh; ROI marketing theo lợi nhuận gộp tăng thêm |
| `don_vi_con`, `u_thung`, `oee`, `epr` | Quy đổi lít cồn nguyên chất, đơn vị cồn chuẩn, hectolit; hao hụt và giá vốn ủ thùng; OEE chiết rót; nghĩa vụ tái chế bao bì |
| `chi_so_mua_vu`, `sai_so_du_bao`, `pheu` | Mùa vụ, Tết; sai số dự báo; phễu khách tham quan, thương mại điện tử |
| `tap_trung`, `pareto`, `dau_tu` | Phụ thuộc nhà phân phối, nhà cung cấp; nguyên nhân lỗi, thu hồi; NPV, IRR của khoản đầu tư |

Script báo lỗi khi đầu vào vô lý (hiệu suất chiết rót vượt 100%, năm ngoài lộ trình thuế). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được.

## Những lỗi làm hỏng một bài phân tích ngành rượu bia

- **Lẫn sản lượng sản xuất, sản lượng bán và tiêu dùng.** Luôn ghi rõ đo cái gì và kỳ nào.
- **So quý với cùng kỳ mà không điều chỉnh Tết.** Tết âm lịch dịch chuyển sản lượng giữa quý 4 và quý 1 (PT 06).
- **Coi dữ liệu nhập hàng của nhà phân phối là nhu cầu thật.** Nhồi hàng làm sell-in tăng trong khi bán ra giảm (PT 27).
- **So doanh thu, biên giữa các năm khi thuế tiêu thụ đặc biệt tăng.** Tách doanh thu trước và sau thuế; một phần "giảm biên" là thuế, không phải giá vốn (PT 40, 41).
- **So biên giữa các năm khi phạm vi hợp nhất thay đổi.** Một phần cải thiện có thể chỉ do kế toán (PT 41).
- **Dùng số tiêu thụ đã ghi nhận để nói về toàn bộ thị trường rượu.** Tiêu thụ ghi nhận khoảng 3,41 lít cồn nguyên chất mỗi người, so với ước tính tổng 9,3 lít; phần lớn rượu mạnh nằm ngoài số chính thức.
- **Gộp kênh tại chỗ và kênh mang về.** Quy định không có nồng độ cồn khi lái xe tác động khác nhau lên hai kênh.

## Trung thực với con số và trách nhiệm xã hội

- **Ví dụ trong file PT là tình huống giả định.** Không lấy làm số của người dùng, trung bình ngành hay ngưỡng chuẩn.
- **Nhiều chỉ số chưa có số công khai đáng tin cậy cho Việt Nam**: sell-out theo kênh, thị phần rượu mạnh, độ co giãn theo giá, hiệu quả KOL. Được hỏi "trung bình ngành" thì nói thẳng là chưa có và chỉ cách tự đo.
- **Cùng chỉ số, nhiều con số.** Sản lượng bia, nhập khẩu vang, lợi nhuận hợp nhất và công ty mẹ có nhiều số. Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai.
- **Pháp lý là thông tin tham khảo.** Với quảng cáo, nhãn, thuế, giấy phép, kèm khuyến nghị xác nhận tại văn bản gốc và với pháp chế.
- **Trình bày trung lập, phục vụ phân tích kinh doanh.** Không đề xuất hoạt động nhắm tới người dưới 18 tuổi, khuyến khích uống nhiều, hay quảng cáo trái quy định (đồ uống từ 15 độ, khung giờ truyền hình); không gợi ý cách lách thuế hay quy định nồng độ cồn.
- **Dữ liệu người tiêu dùng là dữ liệu cá nhân.** Không chép tên, số điện thoại của thành viên chương trình khách hàng thân thiết vào kết quả; dùng mã.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số, thước đo và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Thuế tiêu thụ đặc biệt giải thích 60% phần biên gộp giảm"), ghi thước đo và kỳ đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm theo lịch mùa vụ (Tết, mùa hè, lễ hội), chỉ số theo dõi, ràng buộc pháp lý.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (giám đốc kinh doanh vùng, quản lý thương hiệu, trade marketing, chuỗi cung ứng, giám đốc nhà máy, tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi thước đo (sell-in hay sell-out), định nghĩa và hệ thống nguồn; bộ lọc chính là kênh, vùng, thương hiệu và kỳ theo âm lịch.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (giá qua các lớp thuế cộng đúng, sell-in trừ sell-out bằng thay đổi tồn kho nhà phân phối), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "thuế tiêu thụ đặc biệt", "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
