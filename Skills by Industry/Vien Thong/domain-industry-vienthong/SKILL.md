---
name: domain-industry-vienthong
description: 'Kiến thức domain ngành Viễn thông Việt Nam (Domain-Industry_Vienthong) - 46 phân tích dữ liệu nhà mạng, 6 nhóm: công nghệ và hạ tầng, marketing và bán hàng, khách hàng và trải nghiệm, vận hành và chuỗi cung ứng, pháp lý và tuân thủ, chiến lược và tài chính; kèm cây chỉ số, công thức, chẩn đoán theo triệu chứng, bối cảnh 2025-2027 và công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về nhà mạng di động, băng rộng cố định, trung tâm dữ liệu, kể cả khi không nhắc tên skill - vùng phủ, 5G, tốc độ Ookla, Opensignal, phổ tần, đấu giá tần số, chi đầu tư mạng, tắc nghẽn giờ cao điểm, chia sẻ hạ tầng, cáp quang biển, ARPU, rời mạng, chuyển mạng giữ số, SAC, LTV, NPS, giá trên GB, gói kết hợp, Mobile Money, MVNO, chuyển vùng quốc tế, kỹ thuật hiện trường, dữ liệu cá nhân, an ninh mạng, năng lượng mạng lưới; câu như "thuê bao tăng mà doanh thu dịch vụ không tăng". Không dùng để cấu hình thiết bị mạng hay dựng ebook PDF.'
---

# Domain-Industry_Vienthong

Giúp Data Analyst và Business User trong nhà mạng đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động cụ thể ở mạng lưới, sản phẩm, kênh bán hay chăm sóc khách hàng. Nền tảng là 46 phân tích (PT 01-46) chia 6 nhóm, dựa trên khung của Umbrex, được Mastering Data Analytics (MDA) biên soạn lại cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("thuê bao tăng mà doanh thu không tăng") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `F.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, hệ thống, so sánh, chọn biểu đồ, lộ trình, thuật ngữ | `references/conventions.md` |
| Thị trường, nhà mạng, phổ tần, quy định, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/telco_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Công nghệ và hạ tầng | 01-15 | Vùng phủ, phổ tần, 5G, chi đầu tư, tốc độ và độ trễ, cáp quang, lưu lượng, CDN, chia sẻ hạ tầng, trạm nhỏ, vệ tinh, đám mây và biên, MEC, cáp quang biển, phân lát mạng |
| B. Marketing và bán hàng | 16-23 | Gói nội dung, nhà mạng di động ảo, giá cước, bán buôn và doanh nghiệp, Mobile Money, phân khúc và ưu đãi, video, dịch vụ giá trị gia tăng |
| C. Khách hàng và trải nghiệm | 24-29 | Rời mạng, ARPU, thuê bao và thị phần, SAC và LTV, NPS, Wi-Fi trong nhà |
| D. Vận hành và chuỗi cung ứng | 30-34 | Kết nối và chuyển vùng quốc tế, chi phí đối tác, khôi phục sau sự cố, kỹ thuật hiện trường, chuỗi cung ứng |
| E. Pháp lý và tuân thủ | 35-40 | Tuân thủ và đấu giá phổ tần, chi phí giấy phép, định giá phổ tần, trung lập mạng, an ninh mạng và dữ liệu cá nhân, lưu trữ dữ liệu |
| F. Chiến lược và tài chính | 41-46 | Sáp nhập, mở rộng quốc tế, chuyển đổi số, hệ sinh thái đối tác, hiệu quả lao động, năng lượng và carbon |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo rời mạng") thành câu hỏi ("vì sao rời mạng trả trước ở đồng bằng sông Cửu Long tăng sau đợt tăng giá gói?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: thuê bao (đăng ký, hoạt động 30 hay 90 ngày, có tính SIM máy móc); doanh thu (hợp nhất, thuần hay dịch vụ viễn thông); vùng phủ hay trải nghiệm (phủ dân số theo mô phỏng, thời gian trên 5G, tốc độ trung vị từ đo chủ động). Sai một trong ba thì mọi kết luận phía sau đều sai, nên kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Số dư thuê bao đầu kỳ cộng mới trừ rời không khớp cuối kỳ, thuê bao một người nhiều SIM, địa bàn chưa quy đổi về 34 tỉnh, thành phố, đo kiểm ở giờ thấp điểm, cuộc gọi trùng giữa hệ thống tính cước và hệ thống đối soát. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng kỳ, kế hoạch, nhóm thuê bao hoặc địa bàn tương đồng, và nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (quy hoạch mạng, vận hành, sản phẩm, kênh bán, chăm sóc khách hàng, pháp chế, tài chính) và thời điểm, kèm chỉ số theo dõi.

## Công cụ tính

```bash
python3 scripts/telco_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/telco_metrics.py roi_mang '{"thue_bao_dau_ky":1000000,"thue_bao_cuoi_ky":1012000,"thue_bao_moi":52000,"thue_bao_roi":40000}'
```

| Lệnh | Dùng cho |
|---|---|
| `roi_mang`, `arpu`, `ltv_sac`, `nps` | Rời mạng tháng và quy năm, kiểm tra số dư; tách doanh thu dịch vụ thành thuê bao và ARPU; giá trị vòng đời so với chi phí thu hút; NPS kèm sai số |
| `gia_luong_co_cau`, `gia_gb`, `doi_chung` | Tách doanh thu theo giá, lượng, cơ cấu gói; giá thực dùng trên GB; hiệu quả ưu đãi so với nhóm đối chứng |
| `phu_song`, `tac_nghen`, `chia_se_ha_tang`, `dau_tu_nang_luong` | Vùng phủ dân số; số tháng tới ngưỡng nâng cấp; tỷ lệ dùng chung và tiết kiệm; chi đầu tư trên doanh thu và kWh trên TB |
| `pho_tan`, `dau_tu` | Chi phí phổ phân bổ mỗi năm, giá trên MHz và MHz-dân số; NPV, IRR |
| `hien_truong`, `pareto`, `tap_trung`, `chi_so_mua_vu` | Sửa đúng lần đầu, đúng hẹn; xếp hạng nguyên nhân khiếu nại, sự cố; phụ thuộc nhà cung cấp; mùa vụ |

Script báo lỗi khi đầu vào vô lý (tỷ lệ rời mạng ngoài 0-100%, lệnh quay lại nhiều hơn tổng lệnh). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích viễn thông

- **Coi vùng phủ là trải nghiệm.** 5G phủ 91,9% dân số nhưng trong quý II/2026 người dùng 5G của ba nhà mạng lớn chỉ ở trên sóng 5G khoảng 10-14% thời gian. Hai chỉ số đo hai thứ khác nhau, không đặt chung một trục.
- **Đọc một tháng Ookla như xu hướng.** Tốc độ trung vị dao động theo tháng vì dựa trên lần đo chủ động của người dùng; đọc xu hướng và đặt cạnh đo kiểm nội bộ.
- **Dùng doanh thu hợp nhất để tính ARPU.** Doanh thu hợp nhất, thuần và dịch vụ viễn thông của cùng một doanh nghiệp chênh nhau hàng nghìn tỷ đồng.
- **Tính rời mạng trên thuê bao đăng ký.** Trả trước có nhiều SIM không hoạt động; dùng thuê bao hoạt động và tách trả trước với trả sau.
- **So địa bàn trước và sau 2025 mà chưa quy đổi.** Tổ chức lại thành 34 tỉnh, thành phố làm đổi mọi chuỗi số theo địa bàn.
- **Đánh giá ưu đãi giữ chân bằng tỷ lệ ở lại của nhóm nhận ưu đãi.** Cần nhóm đối chứng, vì nhóm được chọn vốn có xác suất ở lại khác.
- **Lấy mốc rời mạng trả sau của nhà mạng Mỹ áp cho trả trước Việt Nam.**
- **Dùng dữ liệu thuê bao cho mô hình mà chưa có mục đích và sự đồng ý.** Từ 1/1/2026, Luật Bảo vệ dữ liệu cá nhân đòi cơ sở pháp lý trước khi phân tích.

## Trung thực với con số

- **"Nhà mạng Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: tỷ lệ rời mạng, ARPU theo nhà mạng, NPS, doanh thu chuyển vùng, sửa đúng lần đầu, cường độ năng lượng (chỉ Viettel công bố một phần). Được hỏi "trung bình ngành" thì nói thẳng là chưa có, chỉ cách tự đo và chỉ số thay thế có nguồn ở `vietnam-context.md`.
- **Cùng chỉ số, nhiều con số.** Doanh thu viễn thông năm 2025 khoảng 380.000 tỷ đồng theo Cục Thống kê và 176.560 tỷ đồng theo Bộ Khoa học và Công nghệ, do khác phạm vi; thị phần theo Mordor Intelligence là ước tính thứ cấp. Nêu nguồn và phạm vi, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`.
- **Pháp lý là thông tin tham khảo.** Với dữ liệu cá nhân, an ninh mạng, viễn thông, phổ tần, Mobile Money, kèm khuyến nghị xác nhận tại văn bản gốc.
- **Dữ liệu thuê bao là dữ liệu cá nhân.** File có số điện thoại, căn cước, vị trí thì không chép lại trong kết quả; dùng mã thuê bao đã ẩn danh.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Rời mạng tăng ở nhóm trả trước dùng dưới 3 GB sau tăng giá"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (quy hoạch mạng, vận hành, sản phẩm và giá, kênh bán, chăm sóc khách hàng, khách hàng doanh nghiệp, tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số, bộ lọc chính là địa bàn theo địa giới mới, loại thuê bao (trả trước, trả sau, cố định) và công nghệ.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (thuê bao đầu kỳ cộng mới trừ rời bằng cuối kỳ, ARPU nhân thuê bao bình quân bằng doanh thu dịch vụ), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
