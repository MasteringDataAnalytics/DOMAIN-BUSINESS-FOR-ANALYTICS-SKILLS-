---
name: domain-industry-dulichkhachsan
description: 'Kiến thức domain ngành Du lịch - Khách sạn Việt Nam (Domain-Industry_Dulichkhachsan) - 36 phân tích dữ liệu, 8 nhóm: doanh thu phòng và kênh đặt, gói và doanh thu bổ sung, trải nghiệm khách, vận hành và ẩm thực, tiếp thị, sở hữu và tài chính, sự kiện và spa, hàng không và lữ hành; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về khách sạn, khu nghỉ dưỡng, công ty lữ hành, khu vui chơi, kể cả khi không nhắc tên skill - công suất phòng, ADR, RevPAR, GOPPAR, USALI, hoa hồng OTA, nhịp đặt phòng, hủy phòng, khách đoàn, buồng phòng, chi phí thực phẩm, MICE, spa, tour, homestay, PMS, NPS; câu như "vì sao phòng đầy mà lợi nhuận không tăng". Không dùng để tìm chỗ ở, lên lịch trình du lịch cá nhân, phân tích hãng bay, chuỗi nhà hàng ngoài khách sạn hay dựng ebook PDF.'
---

# Domain-Industry_Dulichkhachsan

Giúp Data Analyst và Business User trong khách sạn, khu nghỉ dưỡng, công ty lữ hành và khu vui chơi đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động trước khi đêm phòng đó trôi qua. Nền tảng là 36 phân tích (PT 01-36) chia 8 nhóm: PT 01-33 lấy tên và phạm vi theo khung của Umbrex, PT 34-36 do Mastering Data Analytics (MDA) bổ sung. MDA biên soạn toàn bộ cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("phòng đầy mà lãi giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `H.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối dữ liệu, hệ thống, chọn biểu đồ, thuật ngữ | `references/conventions.md` |
| Thị trường, chính sách, doanh nghiệp niêm yết, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/hotel_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Doanh thu phòng, giá và kênh đặt | 01-07 | Công suất, ADR, RevPAR, kênh bán, khách đoàn, số đêm ở, nhịp đặt, website |
| B. Gói dịch vụ và doanh thu bổ sung | 08-13 | Tour bán kèm, tiện nghi, chương trình trẻ em, ở dài ngày, gói trọn gói, giá dịp sự kiện |
| C. Trải nghiệm khách và công nghệ | 14-16 | Điểm đánh giá, NPS, phân khúc khách, công nghệ trong phòng |
| D. Vận hành và ẩm thực | 17-23 | Buồng phòng, trả phòng muộn, thực đơn, nhà hàng, cửa hàng, ăn tại phòng |
| E. Tiếp thị và vị thế cạnh tranh | 24-25 | Quảng bá điểm đến, đối tác, căn hộ và homestay |
| F. Sở hữu và tài chính | 26-28 | Nhượng quyền hay thuê quản lý, chuẩn USALI, GOP, sở hữu kỳ nghỉ |
| G. Sự kiện, spa và dịch vụ mở rộng | 29-33 | Phòng họp, lợi nhuận sự kiện, spa, xe đưa đón |
| H. Hàng không, lữ hành và điểm vui chơi | 34-36 | Ghế bay và nhu cầu phòng, tour, khu vui chơi |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo công suất") thành câu hỏi ("vì sao phần doanh thu giữ lại sau hoa hồng quý III giảm dù công suất không đổi?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Bốn chỗ hay lệch nhất: phòng sẵn có có trừ phòng hỏng hay không; giá phòng trước hay sau thuế và phí phục vụ; bữa sáng đã tách khỏi giá phòng chưa; doanh thu kênh ghi trước hay sau hoa hồng. Kiểm tra kể cả khi người dùng không hỏi, vì sai một chỗ là mọi so sánh phía sau đều sai. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Phòng bán nhiều hơn phòng sẵn có, mã nguồn đặt phòng "Khác" quá lớn, phòng miễn phí lẫn vào ADR, lượt hủy chưa loại, Tết lệch tháng. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng thứ cùng kỳ lễ năm trước, kế hoạch, hoặc nhóm cạnh tranh, và nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách và **mốc ngày trước ngày đến**. Phòng trống đêm nay không bán lại được vào ngày mai, nên khuyến nghị giá đúng nhưng đến khi khách đã mua vé máy bay, đặt nơi khác thì chỉ còn dùng cho mùa sau.

## Công cụ tính

```bash
python3 scripts/hotel_metrics.py list       # mọi lệnh kèm ví dụ đầu vào
python3 scripts/hotel_metrics.py revpar_rong '{"revpar":1340,"ty_trong_kenh_phi":45,"hoa_hong":18,"ty_trong_kenh_phi_1":58,"hoa_hong_1":20,"so_phong":300}'
```

| Lệnh | Dùng cho |
|---|---|
| `cong_suat_gia`, `tach_revpar`, `so_nhom_canh_tranh` | Công suất, ADR, RevPAR có trọng số, đêm kín mà giá chưa nhích; tách công suất với giá; MPI, ARI, RGI |
| `kenh`, `revpar_rong` | ADR ròng theo kênh; RevPAR sau chi phí kênh, tách tỷ trọng với mức hoa hồng |
| `doan`, `so_dem_o`, `nhip_dat`, `pheu` | Nhận hay từ chối đoàn; giá sau chi phí theo số đêm; mốc bắt đầu tụt nhịp; phễu website |
| `goi`, `dai_ngay`, `su_kien_gia`, `chuong_trinh`, `dich_vu_bo_sung`, `tra_muon` | Gói còn lại bao nhiêu cho phòng; ngưỡng nhận khách dài ngày; giá dịp sự kiện; chương trình trẻ em; hoa hồng tour; phí trả muộn |
| `nps`, `phan_khuc`, `pareto` | Chỉ số giới thiệu; chi tiêu theo phân khúc; xếp hạng chủ đề phàn nàn |
| `buong_phong`, `thuc_don`, `chi_phi_thuc_pham`, `diem_ban`, `an_tai_phong`, `hoan_von` | Ca buồng phòng; bốn nhóm món; vượt định lượng; RevPASH và biên từng điểm bán; khung giờ lỗ; vốn nhà hàng |
| `quang_ba`, `mo_hinh_so_huu`, `so_chuan`, `goppar`, `ky_nghi` | Hòa vốn quảng bá; nhượng quyền so với quản lý; vượt chuẩn quy ra tiền; GOPPAR; sở hữu kỳ nghỉ |
| `su_kien`, `khai_thac`, `spa_mo_hinh`, `tuyen_xe` | Lợi nhuận góp sự kiện; khai thác phòng họp, spa; tự làm hay cho thuê; tuyến xe |
| `ghe_bay`, `khach_bay`, `tour`, `khu_vui_choi` | Tương quan ghế bay có loại mùa vụ; đêm phòng từ đường bay; hòa vốn tour; chi tiêu mỗi khách |
| `gia_luong_co_cau`, `doi_chung`, `dau_tu` | Tách giá, lượng, cơ cấu; tác động ròng so với nhóm đối chứng; NPV, IRR |

Script báo lỗi khi đầu vào vô lý (phòng bán nhiều hơn phòng sẵn có, bước phễu tăng ngược). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích du lịch, khách sạn

- **Đọc công suất một mình.** Phòng đầy nhờ giảm giá có thể để lại ít hơn phòng vắng hơn mà giữ giá, vì mỗi phòng bán thêm kéo theo dọn phòng, giặt là, bữa sáng.
- **So kênh bằng doanh thu trước hoa hồng.** So bằng ADR ròng, và nhớ kênh trực tiếp cũng tốn quảng cáo, phí thẻ, công cụ đặt phòng.
- **So cùng ngày dương lịch.** Lệch thứ trong tuần và lệch Tết Âm lịch tạo ra tăng giảm giả. So cùng thứ, gộp tháng 1 với tháng 2.
- **Lấy bình quân của các tỷ lệ.** ADR cả tháng là tổng doanh thu chia tổng phòng bán, không phải trung bình 30 con số ADR.
- **Gán tác động cho chương trình khi khách tự chọn tham gia.** Gia đình ở lâu hơn vốn dễ tham gia câu lạc bộ trẻ em hơn. Cần nhóm đối chứng.
- **Coi tương quan ghế bay và công suất là nguyên nhân.** Cả hai cùng tăng mùa hè; phải so với cùng kỳ trước khi kết luận.
- **So điểm phần trăm giữa các bộ phận.** Mỗi bộ phận chia cho một doanh thu khác nhau, nên quy ra tiền rồi mới xếp ưu tiên.
- **Bỏ quên chi phí không có hóa đơn**: phòng miễn phí, nhân viên thời vụ, chuyến xe về rỗng.

## Trung thực với con số

- **"Công ty Du lịch Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: hoa hồng thực trả theo kênh, tỷ lệ hủy, phút dọn phòng, chi phí thực phẩm, biên GOP gần đây, khai thác phòng họp và spa. Được hỏi "trung bình ngành" thì nói thẳng là chưa có và chỉ cách tự đo, vì người dùng có thể mang con số đi trình bày. Mốc của D-Edge, Cloudbeds, CBRE là số nước ngoài hoặc số của khách hàng dùng công nghệ của họ, phải ghi rõ khi dẫn.
- **Cùng chỉ số, nhiều con số.** Chi tiêu khách quốc tế có ba số, công suất Hà Nội có hai. Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`. Một phần số liệu được dẫn qua báo chí, chưa đối chiếu bản gốc; mục độ tin cậy trong file đó liệt kê.
- **Pháp lý, thuế, hợp đồng là thông tin tham khảo.** Kèm khuyến nghị xác nhận tại văn bản gốc hoặc chuyên gia, nhất là thuế GTGT, dữ liệu cá nhân, lưu trú trong chung cư, hợp đồng quản lý và sở hữu kỳ nghỉ.
- **Dữ liệu khách là dữ liệu cá nhân.** File có tên, hộ chiếu, số thẻ, lịch sử lưu trú thì không chép lại trong kết quả; dùng mã khách, báo người dùng nếu số thẻ nằm trong file phân tích.
- **Không gợi ý trao đổi giá tương lai với đối thủ** khi làm phân tích nhóm cạnh tranh. Dùng giá niêm yết công khai hoặc dữ liệu tổng hợp ẩn danh.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Tỷ trọng OTA tăng giải thích phần lớn mức hụt"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, mốc thời gian theo ngày đến hoặc theo mùa, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (giám đốc doanh thu, tổng quản lý, trưởng buồng phòng, ẩm thực, kinh doanh sự kiện, chủ sở hữu), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số. Trang doanh thu cần cả hai trục thời gian: **ngày lưu trú** (đêm nào đang trống) và **ngày đặt** (nhịp đang nhanh hay chậm).

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (doanh thu phòng bằng công suất nhân phòng sẵn có nhân ADR, tổng kênh bằng tổng khách sạn), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", "doanh nghiệp", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
