---
name: domain-industry-dientubandan
description: 'Kiến thức domain ngành Điện tử - Bán dẫn Việt Nam (Domain-Industry_Dientubandan) - 40 phân tích dữ liệu nhà máy lắp ráp điện tử và đóng gói, kiểm thử chip, 8 nhóm: doanh thu đơn hàng, tồn kho linh kiện, sản xuất công suất, chất lượng tỷ lệ đạt, chip, chuỗi cung ứng xuất xứ thuế, chi phí vốn, con người năng lượng; kèm công thức, chẩn đoán, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về nhà máy điện tử, EMS, bo mạch, SMT, chip, kể cả khi không nhắc tên skill - OEE, yield, FPY, RTY, DPMO, DPPM, Cpk, COPQ, AOI, đổi mã hàng, thiếu linh kiện, đủ bộ, giá bộ nhớ, PPV, book-to-bill, wafer, chi phí kiểm thử, RVC, thuế Mục 301, UPPH, chu kỳ tiền mặt; câu như "tỷ lệ đạt cuối 99% sao chi phí sửa vẫn cao". Không dùng cho nhà máy ngành khác (dùng domain-industry-sanxuat), chuỗi bán lẻ điện máy, sửa thiết bị, thiết kế mạch hay dựng ebook PDF.'
---

# Domain-Industry_Dientubandan

Giúp Data Analyst và Business User trong nhà máy điện tử, xưởng đóng gói và kiểm thử chip đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động có người phụ trách. Nền tảng là 40 phân tích (PT 01-40) chia 8 nhóm, đi từ đơn hàng, linh kiện, dây chuyền tới lợi nhuận và tuân thủ. Khung do Mastering Data Analytics (MDA) xây dựng, có tham khảo Umbrex, số liệu có nguồn đến 23/12/2026.

Ý nền của cả skill: **trong ngành này, con số tổng thường đẹp vì che mất phần bên dưới**. Doanh thu tăng vì giá bộ nhớ, tỷ lệ đạt cao vì đã sửa, giao đúng hạn vì đã dời ngày, tồn kho đủ 99 mã nhưng thiếu mã thứ 100. Việc của người phân tích là tách giá khỏi lượng, lần đầu khỏi sau sửa chữa, trạm nghẽn khỏi bình quân.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("OEE giảm", "lỗi khách trả tăng") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `H.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối dữ liệu, hệ thống, chọn biểu đồ, lộ trình, bộ số giả định, thuật ngữ | `references/conventions.md` |
| Thị trường, giá bộ nhớ, thuế Hoa Kỳ, doanh nghiệp, quy định, lao động, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/electronics_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Doanh thu, đơn hàng, khách hàng | 01-05 | Giá, lượng, cơ cấu; đơn hàng trên doanh thu; tập trung khách hàng; giảm giá theo thời gian; báo giá |
| B. Kế hoạch, tồn kho, linh kiện | 06-10 | Dự báo lệch, ngày tồn kho, mức đủ bộ, linh kiện dư và ngừng sản xuất, giao đúng hạn |
| C. Sản xuất, công suất | 11-16 | OEE, điểm nghẽn, đổi mã hàng, thời gian chu kỳ, công suất và hòa vốn, dừng máy |
| D. Chất lượng, tỷ lệ đạt | 17-22 | Đạt lần đầu và suốt chuỗi, loại lỗi, năng lực quá trình, lỗi tới khách, chi phí chất lượng kém, lưới kiểm tra |
| E. Thiết kế, đóng gói, kiểm thử chip | 23-27 | Tỷ lệ đạt wafer, đạt sau đóng gói, thời gian kiểm thử, đường tăng tỷ lệ đạt, tiến độ thiết kế |
| F. Chuỗi cung ứng, xuất xứ, thuế | 28-31 | Nguồn duy nhất, nhà cung cấp, hàm lượng khu vực, kịch bản thuế |
| G. Chi phí, lợi nhuận, vốn | 32-36 | Giá mua linh kiện, giá thành, biên theo khách, chu kỳ tiền mặt, đầu tư máy |
| H. Con người, năng lượng, tuân thủ | 37-40 | Nghỉ việc và thâm niên, năng suất và làm thêm, điện nước, phát thải và tái chế |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo sản lượng") thành câu hỏi ("vì sao lợi nhuận dòng bo nguồn giảm 2 điểm dù sản lượng không đổi?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: tỷ lệ đạt tính lần đầu hay sau sửa chữa; công suất chia cho giờ lịch, giờ kế hoạch hay công suất danh định; đúng hạn theo ngày khách yêu cầu, ngày cam kết đầu tiên hay ngày đã dời. Kiểm tra cả khi người dùng không hỏi, vì sai một chỗ là mọi kết luận phía sau sai theo. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Bo đo lại nhiều lần, mã hàng đổi phiên bản, cảnh báo thô của máy kiểm tra, tồn kho hệ thống lệch thực tế, lô nằm ngoài hệ thống. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: chính dây chuyền đó ở kỳ trước với cùng mã hàng, kế hoạch, hoặc nhóm cùng độ phức tạp; nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (kế hoạch, mua hàng, kỹ thuật quy trình, chất lượng, bảo trì, kinh doanh, tài chính) và thời hạn. Hai việc trùng thời điểm chưa phải nhân quả: nêu cách kiểm chứng rẻ nhất trước khi kết luận.

## Công cụ tính

```bash
python3 scripts/electronics_metrics.py list      # mọi lệnh kèm ví dụ đầu vào
python3 scripts/electronics_metrics.py thue_quan '{"ma_hang":{"Bo nguồn":{"bien_gop":13,"mien_tru":false}},"nha_may_chiu":30,"muc_thue":[12.5,20,35]}'
```

| Lệnh | Dùng cho |
|---|---|
| `gia_luong_co_cau`, `don_hang_doanh_thu`, `tap_trung`, `khoang_cach_gia`, `pheu` | Tách thay đổi doanh thu; đơn hàng đang dày lên hay mỏng đi; phụ thuộc khách; giá bán so với chi phí linh kiện; phễu báo giá |
| `du_bao`, `ngay_ton_kho`, `du_bo`, `ton_du`, `mua_cuoi`, `giao_dung_han` | Khách báo cao hay lệch hai chiều; tầng tồn kho nào tăng; mã nào chặn bộ; tiền dư thừa; lượng mua cuối; đúng hạn hai cách |
| `oee`, `diem_nghen`, `doi_ma`, `hang_dang_lam`, `cong_suat`, `do_tin_cay` | Khoản mất lớn nhất; trạm nghẽn và nghẽn kế tiếp; cỡ lô; định luật Little; hòa vốn công suất; MTBF, MTTR |
| `ty_le_dat`, `dpmo`, `cpk`, `dppm`, `chi_phi_chat_luong`, `luoi_kiem_tra` | Lần đầu và suốt chuỗi; loại lỗi; ổn định trước rồi mới Cpk; lỗi tới khách kèm khoảng tin cậy; tiền mất vì chất lượng; báo giả và lỗi lọt |
| `wafer`, `chip_dat`, `lo_chip`, `kiem_thu`, `song_song`, `tang_ty_le_dat`, `tien_do` | Tỷ lệ đạt dự tính; chi phí mỗi chip đạt; giữ lô; chi phí kiểm thử; đường tăng tỷ lệ đạt; khâu gây chậm |
| `nguon_linh_kien`, `chi_phi_that`, `xuat_xu`, `thue_quan` | Doanh thu chịu rủi ro; nhà cung cấp rẻ thật; hàm lượng khu vực; biên sau thuế |
| `gia_mua`, `gia_thanh`, `bien_khach`, `chu_ky_tien`, `dau_tu` | Do thị trường hay do mua hàng; chi phí thiếu việc; xếp khách theo giờ nghẽn; vốn phải vay; NPV |
| `nghi_viec`, `nang_suat`, `dien_nen`, `phat_thai` | Chi phí thay người; UPPH và giờ chuẩn; điện nền; phát thải phạm vi 1, 2 |
| `pareto`, `ty_so_rui_ro`, `doi_chung` | Xếp hạng nguyên nhân; lỗi dồn vào một máy, ca, lô; hiệu quả so với chuyền đối chứng |

Script báo lỗi khi đầu vào vô lý (tốc độ vượt 100%, bo đạt nhiều hơn bo vào). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích điện tử, bán dẫn

- **Coi doanh thu tăng là nhu cầu tăng.** Giá linh kiện chuyển sang khách làm doanh thu phình mà không kèm lợi nhuận. Tách giá, lượng, cơ cấu và để riêng phụ phí linh kiện.
- **Báo cáo tỷ lệ đạt sau sửa chữa.** 99,4% và 92,1% có thể cùng đúng cho một dây chuyền; khoảng cách giữa hai số chính là chi phí sửa. Luôn đưa cả hai.
- **Tính Cpk khi quá trình đang trôi.** Con số trung bình trông đạt trong khi các mẫu cuối đã xấu. Xem ổn định trước.
- **Mừng vì máy kiểm tra ít báo lỗi.** Báo giả thấp đi cùng lỗi lọt cao nghĩa là máy đang bỏ qua. Đọc hai số cùng nhau, thêm độ phủ.
- **Mua máy cho trạm không nghẽn.** Sản lượng không đổi, chỉ thêm khấu hao.
- **Giục cả danh sách thiếu hàng.** Thường một vài mã chặn cả bộ; tìm đúng mã đó.
- **Ra lệnh cắt tồn kho đồng loạt.** Tách tầng, tách mã trước: phần thừa và phần thiếu nằm cùng một kho.
- **So wafer của chip lớn với chip nhỏ.** Chip lớn tự nhiên đạt thấp hơn; so với mức dự tính theo diện tích.
- **Áp một mức thuế cho mọi sản phẩm.** Miễn trừ xét theo mã hàng, phần lớn máy tính, điện thoại, chip đang được miễn mức 12,5%.
- **Trộn số 15 ngày với số trọn tháng.** Kim ngạch "11 tháng" có bài ghi 162 tỷ, có bài ghi 178,4 tỷ USD; bản thứ hai mới là trọn tháng.

## Trung thực với con số

- **"Công ty Điện tử Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ (OEE 65,5%, tỷ lệ đạt 92,1%, chi phí chất lượng kém 2,9%) làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Chưa có số công khai cho Việt Nam** về OEE, tỷ lệ đạt, DPPM, Cpk, mức sử dụng công suất, chi phí kiểm thử, cường độ điện. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, đưa mốc quốc tế gần nhất kèm phạm vi và năm (mục tham chiếu của file PT), rồi chỉ cách xây mốc nội bộ. Người dùng có thể mang con số đi trình bày nên đừng lấp chỗ trống bằng số đoán.
- **Ngưỡng trong file PT** (tập trung khách 30%, nguồn duy nhất 50%, biến động lao động 3% mỗi tháng) là điểm khởi đầu nội bộ, không phải chuẩn ngành. Cpk 1,33 là yêu cầu của nhiều khách hàng, mức cụ thể theo hợp đồng.
- **Mức đề xuất không phải mức đang thu.** Thuế bổ sung tới 35% của Hoa Kỳ là đề xuất, 20% là khả năng, 12,5% là mức đang áp dụng lúc chốt. Luôn ghi trạng thái và ngày.
- **Số thị trường và quy định chốt ở 23/12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`.
- **Pháp lý là thông tin tham khảo.** Thuế, xuất xứ, dữ liệu cá nhân, AI, tái chế, giờ làm thêm: kèm khuyến nghị xác nhận tại văn bản gốc hoặc với bộ phận pháp lý.
- **Không giúp làm khớp hồ sơ sai.** Hàm lượng khu vực không đủ, kết quả kiểm thử bị sửa, hai bộ chấm công: giúp tìm nguyên nhân và đường báo cáo, không giúp sửa số cho đạt.
- **Dữ liệu khách hàng và công nhân cần được bảo vệ.** Không đưa tên, lương, mã số cá nhân vào kết quả; dự báo nghỉ việc chỉ báo cáo ở cấp nhóm. Giá, tỷ lệ đạt của từng khách thường nằm trong thỏa thuận bảo mật, nên nhắc người dùng kiểm tra trước khi chia sẻ.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Kiểm tra chức năng là trạm chặn sản lượng"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, hạn, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (trưởng ca, kỹ sư quy trình, kế hoạch, mua hàng, chất lượng, giám đốc nhà máy, tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số. Bộ lọc chính là **mã hàng, dây chuyền, khách hàng, tuần**; bình quân toàn nhà máy trộn bo đơn giản với bo phức tạp nên ít khi dùng để ra quyết định.

**Bài giảng, case study**: lấy cấu trúc từ file PT, dùng bộ số giả định ở `conventions.md` mục 8 hoặc đặt bộ mới cho khớp nhau (mức sẵn sàng × tốc độ × chất lượng bằng OEE, các tầng tồn kho cộng lại bằng tổng), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu. Gọi yield là "tỷ lệ đạt", chỉ dùng "sản lượng đạt" cho số lượng. Viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
