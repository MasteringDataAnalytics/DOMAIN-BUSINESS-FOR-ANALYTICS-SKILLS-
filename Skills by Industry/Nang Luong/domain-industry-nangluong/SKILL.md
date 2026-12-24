---
name: domain-industry-nangluong
description: 'Kiến thức domain ngành Năng lượng Việt Nam: điện, than, dầu khí, xăng dầu (Domain-Industry_Nang_Luong) - 36 phân tích dữ liệu, 8 nhóm: cung cầu điện, nhà máy điện, thị trường điện, lưới và khách hàng, năng lượng tái tạo và pin, khai thác dầu khí, lọc dầu và xăng dầu, phát thải - an toàn - thời tiết; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng cho EVN, công ty điện lực, nhà máy điện, Petrovietnam, xăng dầu, kể cả khi không nhắc tên skill - phụ tải, biên dự phòng, suất hao nhiệt, FOR, PPA, Qc, FMP, LCOE, tổn thất điện năng, SAIDI, SAIFI, cắt giảm công suất, BESS, trữ lượng, lifting cost, crack spread, GRM, tồn kho xăng dầu, hao hụt, cây xăng, hạn ngạch phát thải, TRIR; câu như "vì sao phát nhiều điện hơn mà lãi giảm". Không dùng cho tư vấn đầu tư cổ phiếu, tư vấn pháp lý, tính toán thiết kế điện hay dựng ebook PDF.'
---

# Domain-Industry_Nang_Luong

Giúp Data Analyst và Business User ở nhà máy điện, công ty điện lực, doanh nghiệp than, dầu khí, lọc dầu và xăng dầu đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động kịp mùa vận hành. Nền tảng là 36 phân tích (PT 01-36) chia 8 nhóm, được Mastering Data Analytics (MDA) biên soạn cho Việt Nam với số liệu có nguồn đến 12/2026. 29 phân tích chọn từ khung của Umbrex; PT 19 và PT 28-33 về thu tiền điện, lọc dầu, xăng dầu do MDA xây dựng.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("phát nhiều hơn mà lãi giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm, ví dụ truy vết, chỉ số nên theo dõi trước, bài thử một tuần | `references/groups/A.md` đến `H.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối dữ liệu, hệ thống, chọn biểu đồ, lộ trình, thuật ngữ | `references/conventions.md` |
| Cung cầu điện, giá điện, giá dầu, kết quả doanh nghiệp, chính sách, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/energy_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Cung cầu và cân đối hệ thống điện | 01-05 | Dự báo phụ tải, biên dự phòng, đủ nguồn theo mùa, dời phụ tải, cơ cấu nguồn |
| B. Vận hành nhà máy điện | 06-09 | Hệ số công suất, khả dụng và sự cố, suất hao nhiệt, nhiên liệu |
| C. Thị trường điện và tài chính phát điện | 10-14 | Hợp đồng mua bán điện, dự báo giá, phần hở và phòng vệ, giá thành quy dẫn, ROIC |
| D. Lưới điện và khách hàng | 15-19 | Tổn thất, độ tin cậy, mang tải và nghẽn, dữ liệu công tơ, thu tiền |
| E. Năng lượng tái tạo và lưu trữ | 20-22 | Cắt giảm công suất, biến động gió và mặt trời, pin lưu trữ |
| F. Thăm dò, khai thác dầu khí | 23-27 | Trữ lượng, bù trữ lượng, suy giảm sản lượng, chi phí mỗi thùng, phân bổ vốn |
| G. Lọc dầu và kinh doanh xăng dầu | 28-33 | Biên lọc dầu, cơ cấu sản phẩm, tồn kho và rủi ro giá, cửa hàng, hao hụt, biên mỗi lít |
| H. Phát thải, an toàn và rủi ro thời tiết | 34-36 | Cường độ phát thải và hạn ngạch, an toàn, chống chịu thời tiết |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo sản lượng") thành câu hỏi ("vì sao lợi nhuận nhà máy khí giảm dù sản lượng tăng?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: sản lượng đo ở đâu (đầu cực, điểm giao nhận hay công tơ khách hàng); công suất đặt hay công suất khả dụng đúng giờ cao điểm; lợi nhuận có gồm lãi, lỗ tồn kho không. Sai một trong ba thì mọi kết luận phía sau đều sai, nên kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Lệch mốc giờ, lẫn MW với MWh, kcal với kJ, dữ liệu công tơ tự điền, khách hàng gán sai trạm, xăng dầu chưa quy về 15°C, giờ công nhà thầu bị bỏ sót. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng kỳ năm trước (cùng mùa nước, cùng mức tải, tách phần giá), kế hoạch được giao, hoặc đơn vị tương đồng, và nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (trưởng ca, bảo trì, chào giá, kỹ thuật lưới, thương mại xăng dầu, tài chính, an toàn) và thời điểm: ca trực, tuần điều độ, kỳ sửa chữa, trước mùa khô hay kỳ đàm phán hợp đồng.

## Công cụ tính

```bash
python3 scripts/energy_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/energy_metrics.py doanh_thu_hop_dong '{"qm":300,"pc":2300,"ty_le_hop_dong":[70,90],"gia_thi_truong":[900,2600]}'
```

| Lệnh | Dùng cho |
|---|---|
| `sai_so_du_bao`, `bien_du_phong`, `du_nguon`, `phu_tai`, `co_cau_nguon` | MAPE và độ lệch có dấu; dự phòng theo vùng; thiếu, dư theo tháng; hạ đỉnh và hệ số phụ tải; HHI và tác động cơ cấu |
| `he_so_cong_suat`, `kha_dung`, `suat_hao_nhiet`, `nhien_lieu`, `bien_phat_dien` | Sản lượng mất theo nguyên nhân; khả dụng, FOR; tiêu hao thêm ra tiền; giá trên đơn vị nhiệt; tách lợi nhuận phát điện thành bốn phần |
| `doanh_thu_hop_dong`, `phan_ho`, `gia_thanh_quy_dan`, `roic` | Doanh thu theo Qc, Pc, FMP từng giờ; lợi nhuận khi giá đổi; LCOE; giá trị tạo ra so với chi phí vốn |
| `ton_that`, `mat_dien`, `mang_tai`, `cong_no`, `thuc_thu_moi_kwh` | Tổn thất và trạm bất thường; SAIDI, SAIFI theo nguyên nhân; giờ nghẽn; tuổi nợ; doanh thu thực thu mỗi kWh |
| `cat_giam`, `bien_dong`, `pin_luu_tru` | Tách lệnh giới hạn với hỏng thiết bị; tốc độ thay đổi và sai số dự báo; dòng tiền, hoàn vốn pin |
| `tru_luong`, `suy_giam`, `chi_phi_moi_thung`, `kinh_te_du_an` | Trữ lượng, hệ số bù; đường suy giảm và phần giữ lại; tách chi phí do sản lượng; giá dầu hòa vốn |
| `bien_loc_dau`, `co_cau_san_pham`, `ton_kho_gia`, `cua_hang`, `hao_hut`, `loi_nhuan_moi_lit` | GRM có và không có tồn kho; lệch cơ cấu ra tiền; lãi, lỗ tồn kho; hòa vốn cửa hàng; hao hụt theo khâu; lãi mỗi lít |
| `phat_thai`, `an_toan`, `ton_that_nam`, `pareto` | Vị thế hạn ngạch; TRIR; tổn thất bình quân năm; xếp hạng nguyên nhân |

Script báo lỗi khi đầu vào vô lý (điện bán nhiều hơn điện nhận, suất hao nhiệt dưới 5.000 kJ/kWh, cơ cấu sản phẩm không đủ 100%). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích năng lượng

- **Nói cả nước đủ điện.** Bộ Công Thương tính năm 2027 cả nước có thể thiếu 4.256 MW, riêng miền Bắc thiếu 5.680 MW. Luôn có cột vùng và cột giờ cao điểm tối.
- **Lấy công suất đặt làm khả năng cấp điện.** Năm 2025, năng lượng tái tạo chiếm 27,9% công suất nhưng 12,3% sản lượng.
- **Nhân giá điện bình quân tháng với sản lượng tháng.** Giá và sản lượng biến động cùng nhau; tính theo giờ rồi mới cộng.
- **Khen vận hành khi giá dầu tăng.** Tách lãi tồn kho trước; quý biên lọc dầu cao nhất chưa chắc là quý chạy tốt nhất.
- **Đọc lợi nhuận mà bỏ dòng tiền.** 9 tháng 2026, Petrolimex và PVOIL lãi tăng mạnh nhưng dòng tiền kinh doanh đều âm vì tồn kho.
- **Đọc biên xăng dầu theo phần trăm.** Giá bán tăng thì tỷ lệ giảm dù mỗi lít lãi như cũ. Dùng đồng mỗi lít.
- **Quy hết chi phí mỗi thùng tăng cho đội khai thác.** Sản lượng giảm tự nó đã đẩy chi phí mỗi thùng lên.
- **Nghi gian lận điện khi sơ đồ trạm còn sai.** Có trạm tổn thất âm thì sửa quan hệ trạm và khách hàng trước.
- **Gộp cắt giảm công suất với hỏng thiết bị.** Chỉ phần có lệnh giới hạn mới làm việc được với điều độ.
- **Tin tỷ lệ sự cố giảm** khi báo cáo tình huống suýt xảy ra cũng giảm theo.
- **Bù hạn ngạch phát thải giữa các nhà máy.** Hạn ngạch giao cho từng cơ sở.

## Trung thực với con số

- **"Tập đoàn Năng lượng Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn. Các mốc như dự phòng 15%, mang tải 90%, hòa vốn 160 m³ mỗi tháng là mốc trong ví dụ hoặc nhận định của tác giả.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: khả dụng và suất hao nhiệt theo nhà máy, sản lượng tái tạo bị cắt giảm, chi phí khai thác mỗi thùng, biên lọc dầu theo USD/thùng, sản lượng mỗi cửa hàng, tỷ lệ sự cố an toàn. Được hỏi "trung bình ngành" thì nói thẳng là chưa có và chỉ cách tự đo. Con số cắt giảm 50% là phản ánh của nhà đầu tư, không phải thống kê chính thức.
- **Phần lớn số năm 2026 là số ước thực hiện dẫn qua báo chí**; giá thị trường điện do công ty chứng khoán tổng hợp. Mức thiếu điện 2027-2030 và giá dầu 2027 là dự báo theo kịch bản. Nói rõ khi trích.
- **Cùng chỉ số, nhiều con số.** Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục. Danh sách chỗ vênh ở cuối `vietnam-context.md`.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`: giá điện, giá dầu, nghị định xăng dầu mới, định mức hao hụt, hạn ngạch phát thải.
- **Không phải tư vấn pháp lý, đầu tư.** Quy định về giá điện, mua bán điện trực tiếp, xăng dầu, phát thải cần xác nhận tại văn bản gốc. Không đưa khuyến nghị mua bán cổ phiếu ngành năng lượng.
- **An toàn vận hành do người có thẩm quyền quyết định.** Kết quả phân tích không thay quy trình kỹ thuật, lệnh điều độ hay giấy phép làm việc. Dấu hiệu rò rỉ xăng dầu, khí thì khuyên báo ngay bộ phận an toàn, đừng chờ phân tích thêm.
- **Dữ liệu công tơ theo giờ là dữ liệu cá nhân; dữ liệu lưới điện và hệ thống điều khiển là thông tin nhạy cảm.** Dùng mã thay cho tên, địa chỉ khách hàng. AI và báo cáo chỉ đọc bản sao dữ liệu, không nối vào hệ thống điều khiển.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Cả hệ thống đủ dự phòng, riêng miền Bắc chỉ còn 4%"), ghi định nghĩa và điểm đo đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (trưởng ca, giám đốc nhà máy, điều độ, giám đốc công ty điện lực, chào giá, thương mại xăng dầu, tài chính, an toàn), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số. Bộ lọc chính là vùng, tổ máy, loại nguồn, xuất tuyến, nhóm khách hàng, mỏ hoặc cửa hàng; vận hành xem theo giờ và ngày, tài chính xem theo tháng và quý.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (điện nhận trừ tổn thất bằng thương phẩm, các nguyên nhân cộng lại bằng tổng phút mất điện, cơ cấu sản phẩm đủ 100%), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
