---
name: domain-industry-detmaydagiay
description: 'Kiến thức domain ngành Dệt may - Da giày Việt Nam (Domain-Industry_Detmaydagiay) - 42 phân tích dữ liệu nhà máy gia công theo đơn hàng, 9 nhóm: đơn hàng và giá, giá thành, tiến độ và nguyên phụ liệu, năng suất chuyền, chất lượng, giao hàng và hải quan, lao động, tài chính, tuân thủ và truy xuất; kèm công thức, chẩn đoán, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về nhà máy may, giày, túi xách, kể cả khi không nhắc tên skill - CMT, FOB, ODM, phút chuẩn SMV, hiệu suất chuyền, giá gia công, định mức vải, T&A, cân bằng chuyền, học việc khi đổi mã, PPH, DHU, AQL, OTIF, hàng không, quyết toán hải quan, C/O, CPTPP, EVFTA, thuế Mỹ, làm thêm giờ, lương sản phẩm; câu như "đơn chào giá có lãi sao xuất xong lại lỗ". Không dùng cho nhà máy sản xuất chung không theo đơn gia công (dùng domain-industry-sanxuat), chuỗi bán lẻ thời trang hay dựng ebook PDF.'
---

# Domain-Industry_Detmaydagiay

Giúp Data Analyst và Business User trong nhà máy may, da giày nhận đơn gia công đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động kịp trước đơn tiếp theo. Nền tảng là 42 phân tích (PT 01-42) chia 9 nhóm, đi theo vòng đời một đơn hàng từ chào giá tới thu tiền và truy xuất. Danh mục, công thức và cây chỉ số do Mastering Data Analytics (MDA) xây dựng riêng cho hàng gia công, cách trình bày mỗi phân tích tham khảo Umbrex, số liệu có nguồn đến 23/12/2026.

Ý nền của cả skill: **nhà máy gia công bán phút, không bán chiếc**. Hai đơn cùng doanh thu có thể dùng số phút may chênh nhau nhiều lần, nên giá, năng lực, chi phí và lợi nhuận chỉ so được với nhau sau khi quy về phút chuẩn.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("đơn có lãi mà xuất xong hòa vốn") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `I.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối dữ liệu, hệ thống, chọn biểu đồ, lộ trình, bộ số giả định, thuật ngữ | `references/conventions.md` |
| Thị trường, thuế Mỹ, xuất xứ, doanh nghiệp niêm yết, quy định, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/garment_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Đơn hàng, khách hàng, giá | 01-05 | Cơ cấu CMT, FOB, ODM; mẫu thành đơn; tập trung khách hàng; giá mỗi phút; đơn nhỏ |
| B. Giá thành, lợi nhuận đơn hàng | 06-10 | Giá thành so với chào giá, lợi nhuận theo khách, chi phí mỗi phút, thuế Mỹ và giá FOB, phạt và hàng không |
| C. Tiến độ, nguyên phụ liệu | 11-15 | Lịch T&A, thời gian vải về, định mức, sơ đồ cắt vải và da, tồn dư |
| D. Kế hoạch, năng suất chuyền | 16-22 | Mức lấp đầy, hiệu suất, cân bằng chuyền, học việc, bán thành phẩm, PPH giày, gia công ngoài |
| E. Chất lượng | 23-26 | DHU, đạt lần đầu và chi phí sửa, kiểm cuối AQL, bong đế giày |
| F. Giao hàng, hải quan, xuất xứ | 27-31 | OTIF, cắt - xuất, logistics, quyết toán hải quan, C/O và ưu đãi thuế |
| G. Lao động, tiền lương | 32-36 | Nghỉ việc, vắng mặt sau Tết, làm thêm giờ, lương sản phẩm, kỹ năng |
| H. Tài chính, dòng tiền, tỷ giá | 37-39 | Chu kỳ tiền mặt, tỷ giá, hòa vốn theo mức lấp đầy |
| I. Tuân thủ, môi trường, truy xuất | 40-42 | Đánh giá nhà máy, năng lượng, truy xuất tới sợi và bông |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo giá thành") thành câu hỏi ("vì sao đơn áo khoác của khách C chào lãi 10% mà xuất xong còn 3%?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: bộ phút chuẩn (của khách, trong bảng giá hay phòng kỹ thuật đo); hiệu suất trên phút có mặt hay phút có việc; đúng hạn theo ngày cam kết đầu tiên hay ngày đã dời. Sai một trong ba thì mọi kết luận phía sau đều sai, nên kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Bảng giá bị sửa sau khi có số thực tế, mét lẫn kg giữa kho và tờ khai, hàng sửa đếm vào sản lượng hai lần, công nhân điều chuyển không ghi, xuất nhiều hơn cắt. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: bảng giá đã chào, cùng mã ở lần làm trước, chuyền cùng nhóm hàng và cùng ngày thứ mấy của mã; nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (kinh doanh, mua hàng, phòng cắt, kỹ thuật chuyền, chất lượng, xuất nhập khẩu, nhân sự) và **hạn trước mốc còn sửa được**: trước khi cắt bàn tiếp theo, trước khi chào giá mùa sau.

## Công cụ tính

```bash
python3 scripts/garment_metrics.py list      # mọi lệnh kèm ví dụ đầu vào
python3 scripts/garment_metrics.py thue_nhap_khau '{"fob":9.10,"thue_mfn":16.5,"thue_bo_sung_hien_tai":12.5,"kich_ban":[20,35]}'
```

| Lệnh | Dùng cho |
|---|---|
| `co_cau_phuong_thuc`, `gia_moi_phut`, `tap_trung`, `gia_luong_co_cau` | Lợi nhuận mỗi phút theo CMT, FOB, ODM; giá quy về phút; phụ thuộc khách; tách thay đổi doanh thu thành giá, phút, cơ cấu |
| `gia_thanh`, `dong_gop`, `chi_phi_phut`, `thue_nhap_khau` | So với bảng giá đã chào; chọn đơn theo đóng góp mỗi phút; chi phí mỗi phút và độ nhạy hiệu suất; giá sau thuế, mức giảm FOB |
| `dinh_muc`, `hieu_suat_cat` | Định mức thực tế, phần vượt theo nguyên nhân; giá da trên phần dùng được |
| `nang_luc`, `hieu_suat_chuyen`, `can_bang_chuyen`, `hoc_viec`, `ban_thanh_pham`, `pph` | Lấp đầy theo tháng; hiệu suất hai cách; thắt cổ chai; chi phí đổi mã; thời gian xuyên suốt; năng suất giày |
| `dhu`, `chi_phi_sua`, `aql` | Lỗi trên 100 sản phẩm; tiền sửa hàng; cỡ mẫu, số chấp nhận và xác suất lô đạt theo ISO 2859-1 |
| `giao_tron_ven`, `cat_xuat`, `quyet_toan`, `uu_dai` | OTIF kèm hồ sơ; chuỗi cắt - xuất; chênh lệch hải quan; ưu đãi thuế bị bỏ lỡ |
| `lam_them`, `bu_luong` | Người sắp chạm giới hạn giờ; phần bù lương tối thiểu 2027 |
| `chu_ky_tien`, `ty_gia`, `hoa_von` | Chu kỳ tiền mặt; vị thế USD; mức lấp đầy hòa vốn và đơn giá thấp |
| `dien_nen`, `pheu`, `pareto`, `doi_chung` | Điện nền và tháng bất thường; phễu mẫu hoặc truy xuất; xếp hạng nguyên nhân; hiệu quả so với chuyền đối chứng |

Script báo lỗi khi đầu vào vô lý (xuất nhiều hơn cắt, hiệu suất trên 130%). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích dệt may, da giày

- **So biên phần trăm của CMT với FOB.** Doanh thu FOB gồm cả tiền vải nên biên luôn trông thấp hơn. So lợi nhuận trên mỗi phút.
- **Chọn khách theo biên phần trăm khi chuyền đã kín.** Thứ khan hiếm là phút; xếp theo đóng góp mỗi phút (`dong_gop`), hai cách có thể ra thứ tự ngược nhau.
- **Kết luận chuyền yếu khi chuyền đang chờ vải.** Tách hiệu suất khi có việc trước khi nói về tay nghề.
- **So chuyền đang chạy mã mới với chuyền chạy mã lặp lại.** Tuần đầu của mã mới luôn thấp; so theo ngày thứ mấy của mã.
- **Cộng thời gian mọi công đoạn thành tốc độ chuyền.** Sản lượng bằng tốc độ của công đoạn chậm nhất.
- **Tính đúng hạn theo ngày đã dời.** Con số đẹp che mất số đơn phải xin lùi ngày.
- **Gọi cắt dư là hao hụt định mức.** Cắt dư làm tăng tổng mét, không làm tăng mét trên mỗi sản phẩm cắt; theo dõi ở PT 28.
- **Áp một mức thuế cho mọi sản phẩm.** Thuế tối huệ quốc khác nhau theo mã HS, chất liệu, kiểu dáng.
- **Đọc lợi nhuận mà không đọc tiền.** Chín tháng 2026, TNG lãi tăng 29% trong khi dòng tiền kinh doanh âm hơn 696 tỷ đồng (nguồn ở `vietnam-context.md`).
- **Trộn số VITAS với số Hải quan.** 44,54 và 36,9 tỷ USD cho cùng 11 tháng là hai phạm vi khác nhau.

## Trung thực với con số

- **"Công ty May - Giày Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ (hiệu suất 52%, 3.005 đồng mỗi phút, tỷ lệ đạt lần đầu 94%) làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Chưa có số công khai, độc lập cho Việt Nam** về hiệu suất chuyền, chi phí mỗi phút, tỷ lệ lỗi, chênh lệch định mức, OTIF, năng suất giày gần đây. Con số lan truyền trên mạng chủ yếu từ nhà cung cấp phần mềm, có chỉ số chênh nhau hai đến ba lần. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, đưa mốc gần nhất kèm phạm vi (nghiên cứu ở Bangladesh trong PT 17) và chỉ cách tự xây mốc nội bộ, vì người dùng có thể mang con số đi trình bày.
- **Ngưỡng đọc nhanh trong file PT** (vượt định mức 2-3%, chênh giá thành 5%, lấp đầy 85-105%) là kinh nghiệm của tác giả, không phải chuẩn ngành. Dùng làm điểm khởi đầu rồi thay bằng ngưỡng nội bộ.
- **Mức đề xuất không phải mức đang thu.** Thuế 35% của Mỹ là đề xuất, 20% là kỳ vọng, 12,5% là mức đang áp dụng lúc chốt. Luôn ghi trạng thái và ngày.
- **Số thị trường và quy định chốt ở 23/12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`.
- **Pháp lý là thông tin tham khảo.** Với thuế, xuất xứ, quyết toán hải quan, làm thêm giờ, lương tối thiểu, kèm khuyến nghị xác nhận tại văn bản gốc hoặc với bộ phận pháp lý.
- **Không giúp làm khớp hồ sơ sai.** Chênh lệch quyết toán, hai bộ chấm công, gia công lại không khai báo: giúp tìm nguyên nhân và đường báo cáo, không giúp sửa số cho đẹp.
- **Dữ liệu công nhân là dữ liệu cá nhân, giá bán là bí mật kinh doanh.** File có tên, căn cước, lương thì không chép lại trong kết quả, dùng mã nhân viên. Dự báo nghỉ việc chỉ báo cáo ở cấp nhóm.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Khổ vải hẹp gây ra 40% phần vượt định mức"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, hạn, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (chuyền trưởng, quản đốc, kế hoạch, theo dõi đơn hàng, chất lượng, xuất nhập khẩu, giám đốc tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số. Bộ lọc chính là **đơn hàng, mã hàng, khách hàng, chuyền**; theo tháng kế toán thì chi phí trễ và bồi hoàn sẽ rơi sang kỳ khác.

**Bài giảng, case study**: lấy cấu trúc từ file PT, dùng bộ số giả định ở `conventions.md` mục 8 hoặc đặt bộ mới cho khớp nhau (phút có mặt × hiệu suất bằng phút chuẩn, cắt trừ các khoản mất bằng xuất), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, nói rõ "FOB" đang chỉ giá giao lên tàu hay phương thức mua đứt bán đoạn, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
