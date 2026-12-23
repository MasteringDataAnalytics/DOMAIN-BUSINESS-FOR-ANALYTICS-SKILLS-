---
name: domain-industry-batdongsan
description: 'Kiến thức domain ngành Bất động sản Việt Nam (Domain-Industry_Batdongsan) - 45 phân tích dữ liệu, 9 nhóm: quỹ đất và danh mục dự án, khả thi và tài trợ, bán hàng giá và tồn kho, thi công, khách hàng vay mua nhà và thu tiền, tài sản cho thuê và khách sạn, vốn nợ trái phiếu và dòng tiền, pháp lý và công trình xanh, dữ liệu thị trường; mười góc nhìn từ chủ đầu tư tới ngân hàng, quỹ, môi giới, nhà thầu; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về doanh nghiệp bất động sản, kể cả khi không nhắc tên skill - GDV, IRR, giá đất tối đa, tiền sử dụng đất, tỷ lệ hấp thụ, giá thực thu, chiết khấu, tồn kho, backlog, doanh số và doanh thu, đặt cọc 5%, LTV, DSR, lãi thả nổi, NOI, cap rate, WALE, RevPAR, đáo hạn trái phiếu, nhà ở xã hội, đấu giá đất; câu như "vì sao bán được nhiều mà thiếu tiền". Không dùng để tư vấn mua bán bất động sản cụ thể, định giá thẩm định chính thức hay dựng ebook PDF.'
---

# Domain-Industry_Batdongsan

Giúp Data Analyst và Business User trong doanh nghiệp bất động sản đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động khớp với tiến độ pháp lý và dòng tiền. Nền tảng là 45 phân tích (PT 01-45) chia 9 nhóm, đi từ quỹ đất tới bán hàng, thi công, thu tiền, cho thuê, nợ và pháp lý, đứng ở hai góc nhìn chính là chủ đầu tư phát triển để bán và doanh nghiệp sở hữu tài sản cho thuê, kinh doanh. Khung do Mastering Data Analytics (MDA) biên soạn cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("bán được nhiều mà thiếu tiền") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Người hỏi là ngân hàng, quỹ, môi giới, nhà thầu, quản lý vận hành: bên nào dùng phân tích nào | `references/conventions.md` mục bản đồ góc nhìn (Bảng 3.2) |
| Chi tiết một phân tích: kiến thức ngành, dữ liệu, cách làm, công thức, diễn giải, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `I.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối, bản đồ phân tích, mốc tham chiếu, sổ tay công thức, thuật ngữ | `references/conventions.md` |
| Mô hình kinh doanh, vòng đời dự án, thanh khoản, giá, tồn kho, tín dụng và trái phiếu, doanh nghiệp niêm yết, pháp lý, chỉ số 2027, số liệu vênh | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/realestate_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Quỹ đất và danh mục dự án | 01-07 | Vòng đời quỹ đất, vị trí, hạ tầng và quy hoạch, cơ cấu sản phẩm, nguồn cung cạnh tranh, nhà ở xã hội, đấu giá đất và mua lại dự án |
| B. Khả thi, chi phí và tài trợ dự án | 08-12 | GDV, biên, IRR; tiền sử dụng đất; độ nhạy; cấu trúc vốn; giá trị tài sản ròng đánh giá lại |
| C. Bán hàng, giá và tồn kho | 13-19 | Tốc độ bán và hấp thụ, bảng giá theo căn, chiết khấu và giá thực thu, tồn kho, đại lý, phễu khách hàng, doanh số và doanh thu |
| D. Thi công và chi phí xây dựng | 20-23 | Tiến độ và mốc đủ điều kiện bán, dự toán, giá vật liệu, chất lượng bàn giao |
| E. Khách hàng, vay mua nhà và thu tiền | 24-27 | Thu tiền theo tiến độ, khả năng chi trả, hủy hợp đồng, trải nghiệm cư dân |
| F. Tài sản cho thuê và kinh doanh | 28-33 | Văn phòng, bán lẻ, khu công nghiệp, đáo hạn hợp đồng thuê, NOI và cap rate, khách sạn và nghỉ dưỡng |
| G. Vốn, nợ, trái phiếu và dòng tiền | 34-39 | Dòng tiền và chu kỳ vốn, đòn bẩy, đáo hạn trái phiếu, chất lượng lợi nhuận, chi phí bộ máy, rủi ro tín dụng phía ngân hàng |
| H. Pháp lý, tuân thủ và công trình xanh | 40-42 | Tiến độ pháp lý, điều kiện bán và đặt cọc, thuế, công trình xanh và rủi ro khí hậu |
| I. Dữ liệu thị trường và công nghệ | 43-45 | Dữ liệu tin đăng, năng lực dữ liệu, chu kỳ thị trường và chỉ báo sớm |

## Cách làm

1. **Chốt câu hỏi quyết định và góc nhìn.** Đổi yêu cầu dạng báo cáo ("làm báo cáo bán hàng") thành câu hỏi ("vì sao dự án bán 70% giỏ hàng mà dòng tiền quý tới vẫn âm?"), và xác định người hỏi đứng ở vị trí nào: chủ đầu tư, chủ tài sản cho thuê, ngân hàng, quỹ, môi giới hay nhà thầu.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md`. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: doanh số ký mới hay doanh thu bàn giao (9 tháng 2026, Vinhomes có doanh số 219,6 nghìn tỷ đồng và doanh thu thuần 202.586 tỷ đồng); mẫu số của tỷ lệ hấp thụ (cùng quý III/2026, VARS IRE ghi 39,3% trên nguồn cung mới, DKRA khoảng 26% trên tổng nguồn cung căn hộ sơ cấp); giá niêm yết hay giá thực thu, có VAT hay không. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Căn bị giữ chỗ, căn đã hủy vẫn nằm trong doanh số; hợp đồng chuyển nhượng ghi thành bán mới; phạm vi "Thành phố Hồ Chí Minh" thay đổi sau sắp xếp hành chính 2025. Báo số dòng bị loại và lý do.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng phân khúc, cùng khu vực, cùng giai đoạn mở bán; nói rõ nguồn mốc vì CBRE, DKRA, VARS IRE dùng mẫu và cách tính giá khác nhau.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc có người phụ trách và **mốc thời gian theo tiến độ pháp lý, thi công và lịch đáo hạn nợ**. Một kế hoạch bán hàng đúng mà chưa đủ điều kiện mở bán thì chưa thu được tiền.

## Công cụ tính

```bash
python3 scripts/realestate_metrics.py list       # mọi lệnh kèm ví dụ đầu vào
python3 scripts/realestate_metrics.py kha_nang_tra '{"khoan_vay":3,"gia_tri_tai_san":4.5,"thu_nhap_thang":0.075,"lai_suat_uu_dai_pct":6.5,"thang_uu_dai":24,"lai_suat_tha_noi_pct":11.5,"ky_han_thang":300}'
```

| Lệnh | Dùng cho |
|---|---|
| `hieu_qua_du_an`, `gia_dat_toi_da`, `do_nhay`, `cham_phap_ly` | Lợi nhuận, biên, IRR, đỉnh vốn âm; giá đất tối đa theo phương pháp thặng dư; độ nhạy giá và chi phí; chi phí vốn của chậm pháp lý |
| `hap_thu`, `gia_thuc_thu`, `tuoi_ton_kho`, `pheu` | Tỷ lệ hấp thụ, tốc độ bán, số tháng tồn kho; giá thực thu sau ưu đãi và hiện giá lịch thanh toán; tuổi tồn kho; phễu khách hàng |
| `thu_tien`, `kha_nang_tra`, `kiem_tra_dat_coc` | Thu đúng hạn và công nợ quá hạn; LTV, DSR ở lãi ưu đãi và lãi thả nổi; đặt cọc không quá 5% |
| `noi_cap_rate`, `wale`, `khach_san` | NOI, giá trị tài sản và độ nhạy cap rate; WALE, đáo hạn hợp đồng thuê; công suất phòng, ADR, RevPAR, hệ số phủ cam kết |
| `dao_han_no`, `tap_trung`, `dau_tu` | Hệ số phủ đáo hạn lũy kế theo quý; tập trung khách thuê, dư nợ; NPV, IRR |
| `gia_luong_co_cau`, `chi_so_mua_vu`, `sai_so_du_bao`, `pareto` | Tách thay đổi giá bình quân thành giá và cơ cấu dự án; mùa vụ giao dịch; sai số dự báo; lỗi bàn giao |

Script báo lỗi khi đầu vào vô lý (bán vượt số mở bán, lịch thanh toán không cộng đủ 100%). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được.

## Những lỗi làm hỏng một bài phân tích bất động sản

- **Lẫn doanh số bán hàng với doanh thu.** Doanh số năm nay thường là doanh thu của các năm sau (PT 19).
- **So tỷ lệ hấp thụ khác mẫu số.** Ba nguồn có thể cho ba con số cùng đúng (PT 13).
- **Lẫn tồn kho thị trường với hàng tồn kho kế toán.** Một bên là sản phẩm đủ điều kiện bán, một bên gồm cả quỹ đất và dự án dở dang (PT 16).
- **Đọc giá bình quân mà bỏ qua hiệu ứng cơ cấu.** Một dự án lớn giá thấp có thể kéo giá bình quân giảm mạnh (`gia_luong_co_cau`, PT 14).
- **Coi lợi nhuận bất thường là lợi nhuận kinh doanh.** Lãi mua rẻ, chuyển nhượng, đánh giá lại không lặp lại (PT 37).
- **Kiểm khả năng trả nợ của người mua theo lãi ưu đãi.** Lãi thả nổi quý III/2026 khoảng 12-15%/năm; tính DSR sau ưu đãi (`kha_nang_tra`, PT 25).
- **Lập kế hoạch dòng tiền không có thời gian pháp lý thực tế.** Pháp lý là biến số tiến độ lớn nhất (PT 40).

## Trung thực với con số

- **Ví dụ trong file PT là tình huống giả định.** Không lấy làm số của người dùng, trung bình ngành hay ngưỡng chuẩn.
- **Nhiều chỉ số chưa có số công khai đáng tin cậy cho Việt Nam**: tỷ lệ hủy hợp đồng, LTV và DSR thực tế của người vay, thời gian pháp lý chuẩn theo bước. Được hỏi "trung bình ngành" thì nói thẳng là chưa có và chỉ cách tự đo.
- **Cùng chỉ số, nhiều con số.** Giá (thông thủy hay tim tường, có hay không VAT), tồn kho, dư nợ bất động sản, trái phiếu đáo hạn có nhiều số theo nguồn. Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường, lãi suất và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`.
- **Pháp lý là thông tin tham khảo.** Với đặt cọc, điều kiện bán, tiền sử dụng đất, thuế, nhà ở xã hội, kèm khuyến nghị xác nhận tại văn bản gốc và với pháp chế.
- **Không tư vấn mua, bán, đầu tư một bất động sản cụ thể và không thay thẩm định giá.** Phân tích chỉ ra giả định, độ nhạy và rủi ro; quyết định thuộc người có thẩm quyền.
- **Dữ liệu khách mua, khách thuê là dữ liệu cá nhân.** Không chép họ tên, căn cước, số điện thoại, mã căn gắn với người cụ thể vào kết quả; dùng mã khách.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số, mẫu số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Chiết khấu thanh toán nhanh làm giá thực thu thấp hơn niêm yết 11%"), ghi định nghĩa và phạm vi đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, mốc theo tiến độ pháp lý, thi công hoặc đáo hạn nợ, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (ban điều hành, phát triển dự án, kinh doanh, tài chính và nguồn vốn, quản lý thi công, quản lý tài sản cho thuê, hoặc phía ngân hàng và quỹ), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa, mẫu số và hệ thống nguồn; bộ lọc chính là dự án, giai đoạn mở bán, phân khúc và khu vực.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (GDV trừ các khoản chi phí bằng lợi nhuận, doanh số cộng dồn trừ doanh thu đã ghi nhận bằng giá trị chưa bàn giao), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", "nhà ở xã hội", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
