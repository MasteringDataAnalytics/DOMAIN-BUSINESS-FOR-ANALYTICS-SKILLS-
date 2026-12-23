---
name: domain-industry-sanxuat
description: 'Kiến thức domain ngành Sản xuất, chế biến chế tạo Việt Nam (Domain-Industry_Sanxuat) - 47 phân tích dữ liệu nhà máy, 7 nhóm: vận hành, chuỗi cung ứng và mua hàng, công nghệ và tự động hóa, tài chính và tài sản, phát triển sản phẩm và quy trình, môi trường và phát triển bền vững, logistics, dịch vụ sau bán và an toàn; kèm cây chỉ số, công thức, chẩn đoán theo triệu chứng, bối cảnh 2025-2027 và công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về nhà máy, kể cả khi không nhắc tên skill - OEE, mức sử dụng công suất, điểm nghẽn, dừng máy, MTBF, MTTR, đổi khuôn, tỷ lệ lỗi, FPY, phế phẩm, BOM, giá thành định mức, chênh lệch giá và lượng, PPM nhà cung cấp, tổng chi phí sở hữu, tự làm hay thuê ngoài, WIP, lead time, dự báo nhu cầu, MTS, MTO, CapEx, ROIC, vốn lưu động, năng lượng, phát thải, CBAM, hạn ngạch carbon, TRIR; câu như "sản lượng tăng mà giá thành không giảm". Không dùng để hướng dẫn vận hành máy, an toàn kỹ thuật cụ thể hay dựng ebook PDF.'
---

# Domain-Industry_Sanxuat

Giúp Data Analyst và Business User trong nhà máy đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động cụ thể ở dây chuyền, kho, mua hàng hay tài chính. Nền tảng là 47 phân tích (PT 01-47) chia 7 nhóm, dựa trên khung của Umbrex, được Mastering Data Analytics (MDA) biên soạn lại cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("sản lượng tăng mà giá thành không giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `G.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, hệ thống, so sánh, chọn biểu đồ, lộ trình, thuật ngữ | `references/conventions.md` |
| Thị trường, doanh nghiệp tiêu biểu, quy định, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/mfg_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Vận hành | 01-17 | Công suất, OEE, logistics, lead time, tinh gọn, tồn kho, chất lượng, mở rộng công suất, bảo trì, mặt bằng, điểm nghẽn, kế hoạch sản xuất, chuẩn hóa giữa nhà máy, WIP, vận chuyển nội bộ, kho thành phẩm, vùng đệm công suất |
| B. Chuỗi cung ứng và mua hàng | 18-23 | BOM và cơ cấu chi phí, phụ thuộc nhà cung cấp, chất lượng nhà cung cấp, tìm nguồn, VMI, tự làm hay thuê ngoài |
| C. Công nghệ và tự động hóa | 24-30 | Đầu tư tự động hóa, robot, đổi khuôn, dừng máy và nguyên nhân gốc, phụ tùng và bảo trì dự đoán, thời gian chu kỳ, năng lượng |
| D. Tài chính và tài sản | 31-35 | CapEx, giá vốn và biên lợi nhuận, vòng đời tài sản, ROIC, vốn lưu động |
| E. Phát triển sản phẩm và quy trình | 36-40 | Thiết kế mô-đun, ra mắt sản phẩm mới, cỡ lô, thu hồi và phế phẩm, MTS hay MTO |
| F. Môi trường và bền vững | 41-44 | Phát thải, nhiệt, nước, chất thải, tuân thủ môi trường, logistics ngược |
| G. Logistics, dịch vụ sau bán và an toàn | 45-47 | Phụ tùng thay thế, mạng lưới nhiều nhà máy, an toàn lao động |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo OEE") thành câu hỏi ("vì sao dây chuyền 2 không đạt sản lượng kế hoạch dù không thiếu đơn hàng?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: mẫu số của công suất và OEE (thiết kế, khả dụng hay kế hoạch; có trừ nghỉ ca, bảo trì kế hoạch không); sản lượng tính theo thành phẩm đạt hay tổng ra máy; giá thành thực tế hay định mức, có gồm chi phí chung không. Sai một trong ba thì mọi kết luận phía sau đều sai, nên kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Hiệu suất trên 100%, dừng ngắn không ghi, sản phẩm sửa lại đếm như đạt lần đầu, mã vật tư đổi giữa kỳ, sổ ca nhập tay lệch với MES. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng kỳ, kế hoạch, định mức, hoặc dây chuyền, nhà máy tương đồng, và nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (sản xuất, bảo trì, chất lượng, mua hàng, kế hoạch, tài chính) và thời điểm, kèm chỉ số theo dõi.

## Công cụ tính

```bash
python3 scripts/mfg_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/mfg_metrics.py oee '{"thoi_gian_ke_hoach_phut":960,"dung_may_phut":150,"chu_ky_ly_tuong_giay":30,"tong_san_pham":1400,"san_pham_dat":1330}'
```

| Lệnh | Dùng cho |
|---|---|
| `oee`, `cong_suat`, `diem_nghen`, `mtbf_mttr` | OEE và thành phần kéo xuống; công suất theo mẫu số rõ ràng; công đoạn chậm nhất; độ tin cậy máy |
| `fpy`, `pareto` | Đạt lần đầu từng công đoạn và xuyên suốt; xếp hạng nguyên nhân lỗi, dừng máy |
| `chenh_lech_dinh_muc`, `gia_luong_co_cau`, `co_lo` | Chênh lệch vật tư do lượng và do giá; tách doanh thu, lợi nhuận; giá thành theo cỡ lô |
| `tco`, `tu_lam_hay_thue`, `tap_trung` | Tổng chi phí sở hữu theo nhà cung cấp; tự làm hay thuê ngoài; phụ thuộc nhà cung cấp |
| `du_bao`, `chi_so_mua_vu` | Sai số và độ lệch dự báo; mùa vụ |
| `vong_quay_tien`, `roic`, `dau_tu` | DSO, DIO, DPO, chu kỳ tiền mặt; ROIC so với chi phí vốn; NPV, IRR |
| `nang_luong`, `trir`, `doi_chung` | Cường độ năng lượng và phát thải ước tính; tần suất sự cố an toàn; hiệu quả cải tiến so với đối chứng |

Script báo lỗi khi đầu vào vô lý (hiệu suất trên 100%, số đạt lớn hơn số đưa vào). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích nhà máy

- **So OEE giữa hai nhà máy dùng hai định nghĩa thời gian kế hoạch.** Một nơi trừ nghỉ ca và bảo trì kế hoạch, nơi kia không, nên chênh hàng chục điểm mà không phản ánh vận hành.
- **Tăng năng lực ở công đoạn không phải điểm nghẽn.** Sản lượng dây chuyền bằng công đoạn chậm nhất; đầu tư chỗ khác chỉ làm tăng WIP.
- **Coi công suất thiết kế là công suất có thể bán.** Nhà máy mới cần thời gian vào guồng; vốn FDI đăng ký không phải vốn đã thành máy chạy được.
- **Đếm hàng sửa lại như hàng đạt.** Tỷ lệ lỗi cuối dây chuyền thấp có thể che một FPY rất thấp và chi phí sửa lớn.
- **Đọc biên gộp tăng như nhà máy hiệu quả hơn.** Trước hết tách phần do giá nguyên liệu đầu vào: biên gộp của doanh nghiệp thực phẩm nhạy với giá nguyên liệu.
- **Chọn nhà cung cấp theo đơn giá.** So tổng chi phí sở hữu gồm vận chuyển, thuế, kiểm tra, lưu kho và chi phí lỗi.
- **Dùng một mức thuế, một giá điện cho cả năm.** Thuế Mỹ đổi nhiều lần từ 4/2025 đến 7/2026, giá điện đổi từ 10/5/2025 và từ 1/11/2026; mô hình chi phí phải lưu theo phiên bản thời gian.
- **Quy đổi số tai nạn lao động Việt Nam sang TRIR để so quốc tế.** Tỷ lệ báo cáo thấp làm con số không so được.

## Trung thực với con số

- **"Nhà máy Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: OEE, PPM nhà cung cấp, phế phẩm, thời gian đổi khuôn, thời gian ra mắt sản phẩm mới, ROIC theo ngành, tỷ trọng dịch vụ sau bán, mật độ robot. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, chỉ cách tự đo; nếu dẫn mốc quốc tế (IFR, Siemens, The Hackett Group) thì ghi rõ nguồn, năm và phạm vi.
- **Cùng chỉ số, nhiều con số.** Số dệt may của hiệp hội có thể gồm sợi, vải, phụ liệu, khác số hải quan chỉ tính hàng may mặc; mật độ robot giữa các ấn bản IFR không so được. Nêu nguồn và phạm vi, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`.
- **Pháp lý là thông tin tham khảo.** Với thuế quan, carbon, CBAM, môi trường, an toàn lao động, lương tối thiểu, kèm khuyến nghị xác nhận tại văn bản gốc.
- **Không đưa thông số vận hành máy hay quy trình an toàn cụ thể.** Chỉ ra dây chuyền, máy cần xem và chuyển cho kỹ sư, bộ phận an toàn.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Khả dụng kéo OEE xuống nhiều nhất, chủ yếu do đổi khuôn"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (giám đốc nhà máy, trưởng ca, bảo trì, chất lượng, kế hoạch, mua hàng, tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số, bộ lọc chính là nhà máy, dây chuyền, ca và mã sản phẩm.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (khả dụng × hiệu suất × chất lượng bằng OEE, cân bằng vật tư, giá thành bằng tổng các khoản), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
