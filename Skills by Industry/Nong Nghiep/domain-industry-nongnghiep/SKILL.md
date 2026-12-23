---
name: domain-industry-nongnghiep
description: 'Kiến thức domain ngành Nông nghiệp và chế biến thực phẩm Việt Nam (Domain-Industry_Nongnghiep) - 42 phân tích dữ liệu, 9 nhóm: canh tác, sau thu hoạch, tài chính mùa vụ, thị trường, khí hậu, vận hành nhà máy, an toàn thực phẩm và truy xuất, thương mại chế biến, công nghệ; kèm công thức, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về doanh nghiệp nông nghiệp, kể cả khi không nhắc tên skill - năng suất lúa, cà phê, sầu riêng, độ ẩm quy đổi, vùng trồng, thu mua, phiếu cân, thất thoát, chuỗi lạnh, bẻ kèo, liên kết hợp tác xã, giá phân bón, dòng tiền vụ, phòng vệ giá, tỷ lệ thu hồi, OEE, giá thành SKU, EUDR, mã số vùng trồng, VietGAP, hạn mặn, phát thải lúa; câu như "vì sao kim ngạch tăng mà lãi giảm". Không dùng để tư vấn kỹ thuật trồng trọt, liều thuốc bảo vệ thực vật hay dựng ebook PDF.'
---

# Domain-Industry_Nongnghiep

Giúp Data Analyst và Business User trong doanh nghiệp nông nghiệp, chế biến thực phẩm đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động kịp mùa vụ. Nền tảng là 42 phân tích (PT 01-42) chia 9 nhóm, đi từ ruộng tới nhà máy và thị trường, dựa trên khung của Umbrex, được Mastering Data Analytics (MDA) biên soạn lại cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("năng suất không đổi mà lãi giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `I.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối dữ liệu, hệ thống, chọn biểu đồ, thuật ngữ | `references/conventions.md` |
| Thị trường, chính sách, doanh nghiệp niêm yết, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/agri_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Năng suất và hiệu quả canh tác | 01-06 | Năng suất, đất, vật tư, nước tưới, lao động, máy móc |
| B. Chuỗi cung ứng và sau thu hoạch | 07-11 | Thất thoát, chuỗi lạnh, tồn hàng tươi, nhà cung cấp, logistics |
| C. Tài chính nông nghiệp | 12-17 | Biên gộp theo cây, dòng tiền vụ, phòng vệ giá, đầu tư, hợp đồng liên kết, chính sách hỗ trợ |
| D. Thị trường và thương mại | 18-21 | Xuất khẩu và nội địa, khách hàng lớn, chứng nhận, giá theo mùa |
| E. Bền vững và rủi ro khí hậu | 22-24 | Hạn, mặn, phát thải, nguồn nước |
| F. Vận hành chế biến | 25-30 | Tỷ lệ thu hồi, OEE, chất lượng, năng lượng, phụ phẩm, giá thành SKU |
| G. An toàn thực phẩm và tuân thủ | 31-34 | HACCP, truy xuất, thu hồi sản phẩm, điều kiện xuất khẩu |
| H. Tài chính và thương mại chế biến | 35-39 | Biên SKU, tồn thành phẩm, nhãn riêng, phân phối, tập trung kênh |
| I. Công nghệ và đổi mới | 40-42 | Nông nghiệp chính xác, tự động hóa, sản phẩm mới |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo năng suất") thành câu hỏi ("vì sao biên lợi nhuận lúa Hè Thu giảm 3 điểm dù năng suất không đổi?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: khối lượng theo hàng tươi hay quy đổi độ ẩm chuẩn; diện tích gieo trồng hay thu hoạch; so cùng vụ hay so liền kề. Sai một trong ba thì mọi kết luận phía sau đều sai, nên kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Độ ẩm thiếu hoặc vô lý, đơn vị "công" hay "sào", bước sau nặng hơn bước trước, phiếu trùng, hàng mua ngoài lẫn vào vùng liên kết. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng vụ năm trước, kế hoạch, hoặc vùng tương đồng, và nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách và **thời điểm theo lịch mùa vụ**. Một khuyến nghị bón phân đúng nhưng đưa ra sau khi đã bón thúc thì phải đợi vụ sau.

## Công cụ tính

```bash
python3 scripts/agri_metrics.py list       # mọi lệnh kèm ví dụ đầu vào
python3 scripts/agri_metrics.py that_thoat '{"dau_vao":100,"buoc":[["Thu hoạch",96.8],["Phơi sấy",92.7]]}'
```

| Lệnh | Dùng cho |
|---|---|
| `quy_doi_am`, `gia_quy_doi_am`, `nang_suat` | Quy độ ẩm chuẩn; năng suất có trọng số, khoảng cách giữa nhóm lô cao và thấp |
| `vat_tu`, `bien_gop_cay`, `hoa_von_may` | Phân bón nguyên chất và mức vượt khuyến cáo; biên gộp mỗi ha, điểm hòa vốn, độ nhạy; mua hay thuê máy |
| `that_thoat`, `thu_hoi`, `gia_nguyen_lieu`, `oee`, `gia_thanh` | Thất thoát theo bước; cân bằng khối lượng; tách giá với thu hồi; A, P, Q; giá thành SKU |
| `gia_luong_co_cau` | Tách thay đổi doanh thu hoặc lợi nhuận thành giá, sản lượng, cơ cấu |
| `dong_tien`, `vi_the_gia`, `tru_hang`, `chi_so_mua_vu`, `dau_tu` | Đỉnh thiếu tiền; lãi lỗ theo kịch bản giá; giữ hàng hay bán ngay; mùa vụ giá; NPV, IRR |
| `hop_dong`, `tap_trung`, `chung_nhan` | Bẻ kèo tách khỏi mất mùa; phụ thuộc đối tác; chứng nhận có đáng tiền không |
| `ton_that_khi_hau`, `can_bang_nuoc`, `truy_xuat`, `pheu_thu_hoi` | Tổn thất kỳ vọng; thiếu nước; lô truy xuất đủ và phạm vi khi một mã vùng bị đình chỉ; thu hồi hàng |
| `doi_chung`, `pareto` | Hiệu quả công nghệ so với đối chứng; xếp hạng nguyên nhân |

Script báo lỗi khi đầu vào vô lý (bước sau nặng hơn bước trước). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích nông nghiệp

- **Đếm nước bay hơi thành thất thoát hoặc mất năng suất.** 100 tấn lúa ở độ ẩm 24% chỉ là 88,4 tấn ở độ ẩm 14%. Quy đổi trước khi so.
- **So lúa với gạo.** Số quốc tế nhiều khi tính theo gạo xát; so với năng suất tính theo lúa thì lệch khoảng một phần ba.
- **So Đông Xuân với Hè Thu rồi kết luận là đi xuống.** Hai vụ vốn khác nhau khoảng 11 tạ/ha.
- **Tối đa hóa sản lượng thay vì lợi nhuận.** Lô năng suất cao nhất có thể đang bón thừa.
- **Gọi mọi phần không giao là bẻ kèo.** Tách mất mùa có xác nhận trước khi nói tới phạt.
- **Coi giữ hàng chờ giá là lợi nhuận.** Đó là một vị thế rủi ro giá, phải có hạn mức và chi phí vốn.
- **Nhìn cây lâu năm bằng một vụ giá cao.** Tính cả kiến thiết cơ bản và xem ít nhất ba vụ.
- **Gán hiệu quả cho công nghệ khi thời tiết cũng đổi.** Cần lô đối chứng cùng vụ.

## Trung thực với con số

- **"Công ty Nông nghiệp Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: tỷ lệ bẻ kèo, tỷ lệ doanh nghiệp phòng vệ giá, OEE và tỷ lệ thu hồi của nhà máy, phần giá cao hơn nhờ chứng nhận. Được hỏi "trung bình ngành" thì nói thẳng là chưa có và chỉ cách tự đo, vì người dùng có thể mang con số đi trình bày.
- **Cùng chỉ số, nhiều con số.** Diện tích hữu cơ có ba số, cơ giới hóa có hai. Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`. El Niño, xâm nhập mặn là dự báo, không viết như thiệt hại đã xảy ra.
- **Pháp lý là thông tin tham khảo.** Với EUDR, mã số vùng trồng, an toàn thực phẩm, bảo hiểm, thuế, kèm khuyến nghị xác nhận tại văn bản gốc.
- **Không đưa liều thuốc, công thức bón cụ thể cho ruộng thật.** Chỉ ra lô cần xem và chuyển cho cán bộ kỹ thuật. Phân tích phòng vệ giá cho thấy mức lỗ có thể chịu; quyết định vị thế thuộc ban lãnh đạo.
- **Dữ liệu nông hộ là dữ liệu cá nhân.** File có tên, căn cước, số điện thoại, tọa độ nhà thì không chép lại trong kết quả; dùng mã hộ.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Phân bón giải thích 80% phần lãi mất đi"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm trong vụ, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (trưởng vùng nguyên liệu, thu mua, giám đốc nhà máy, chất lượng, xuất khẩu, tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số, bộ lọc chính là **vụ** chứ không phải tháng.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (cân bằng khối lượng, tổng chi phí, doanh thu bằng sản lượng nhân giá), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Đồng bằng sông Cửu Long", "bảo vệ thực vật", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
