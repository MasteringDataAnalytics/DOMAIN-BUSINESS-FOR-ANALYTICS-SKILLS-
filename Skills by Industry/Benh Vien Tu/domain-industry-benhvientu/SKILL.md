---
name: domain-industry-benhvientu
description: 'Kiến thức domain ngành Y tế, Bệnh viện tư Việt Nam (Domain-Industry_Benhvientu) - 36 phân tích dữ liệu, 9 nhóm: tiếp nhận, công suất giường và phòng mổ, doanh thu và nguồn chi trả, bảo hiểm và dòng tiền, chi phí, nhân lực, chất lượng an toàn, trải nghiệm người bệnh, vật tư và mở rộng; kèm công thức, cây chỉ số, chẩn đoán theo triệu chứng, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về bệnh viện, phòng khám, kể cả khi không nhắc tên skill - lượt khám, no-show, công suất giường, ngày điều trị, phòng mổ, BHYT, giám định, từ chối thanh toán, DRG, mã ICD-10, chi phí mỗi ca, EBITDA, hòa vốn, ca trực, tái nhập viện, nhiễm khuẩn, NPS; câu như "giường kín mà vẫn lỗ". Không dùng để chẩn đoán, tư vấn điều trị, chọn bệnh viện cho cá nhân, hỏi quyền lợi thẻ BHYT hay dựng ebook PDF.'
---

# Domain-Industry_Benhvientu

Giúp Data Analyst và Business User trong bệnh viện tư, chuỗi phòng khám, trung tâm xét nghiệm đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động không làm hại người bệnh. Nền tảng là 36 phân tích (PT 01-36) chia 9 nhóm, đi theo hành trình của một người bệnh: đặt hẹn, khám, nằm viện, thanh toán, quay lại, rồi tới việc mở thêm cơ sở. Khung do Mastering Data Analytics (MDA) biên soạn cho Việt Nam, số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("giường kín mà vẫn lỗ") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, bẫy, ví dụ, bối cảnh Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `I.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối, vai trò nào dùng phân tích nào, bộ số giả định cho case study, sổ tay công thức, thuật ngữ | `references/conventions.md` |
| Thị trường, BHYT, kết quả TNH, Tim Tâm Đức, Vinmec, Hoàn Mỹ, so với khu vực, chính sách 2026-2027, lộ trình áp dụng, số liệu vênh và khoảng trống | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/hospital_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Tiếp nhận và nhu cầu khám chữa bệnh | 01-04 | Lượt khám theo chuyên khoa, không đến khám, thời gian chờ, chuyển nội trú |
| B. Công suất và dòng người bệnh | 05-08 | Giường, ngày điều trị, phòng mổ, máy chẩn đoán |
| C. Doanh thu và nguồn chi trả | 09-12 | Cơ cấu nguồn trả, doanh thu mỗi ca, theo chuyên khoa, giá và phần tự trả |
| D. Bảo hiểm, hồ sơ và dòng tiền | 13-16 | Từ chối thanh toán, mã hóa bệnh án, công nợ, thanh toán theo nhóm chẩn đoán (DRG) |
| E. Chi phí và lợi nhuận | 17-20 | Chi phí mỗi ca, biên EBITDA, lợi nhuận theo khoa, hòa vốn |
| F. Nhân lực bệnh viện | 21-24 | Năng suất bác sĩ, ca trực điều dưỡng, nghỉ việc, chi phí nhân sự |
| G. Chất lượng và an toàn người bệnh | 25-28 | Tái nhập viện, nhiễm khuẩn, sự cố, tuân thủ phác đồ |
| H. Trải nghiệm và tăng trưởng người bệnh | 29-32 | Hài lòng, quay lại, kênh số, khám sức khỏe doanh nghiệp |
| I. Thuốc, vật tư và mở rộng mạng lưới | 33-36 | Tồn kho, vật tư theo bác sĩ, cơ sở mới, đầu tư thiết bị |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo công suất giường") thành câu hỏi ("vì sao cơ sở 2 đông hơn quý trước mà vẫn lỗ?"), và biết ai sẽ ra quyết định từ câu trả lời.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md`. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: cách đếm lượt khám (một người khám ba khoa là một hay ba lượt, có gồm khám sức khỏe không); mẫu số giường (kế hoạch hay mở thực tế); thời điểm ghi doanh thu (ngày chỉ định hay ngày ra viện). Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Hồ sơ trùng người bệnh, mốc giờ ghi tay, vật tư chưa gắn mã người bệnh, mã bệnh "không xác định". Báo số dòng bị loại và lý do.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **Tách trước khi so.** Theo cơ sở, chuyên khoa, nhóm bệnh và bên trả tiền. Trung bình toàn hệ thống thường không mô tả đúng cơ sở nào. So trong cùng nhóm bệnh và mức độ nặng.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc có người phụ trách và thời hạn. Hành động chạm tới chỉ định, ngày nằm, phác đồ thì bác sĩ và điều dưỡng quyết định; phân tích chỉ mở đầu cuộc trao đổi.

## Công cụ tính

```bash
python3 scripts/hospital_metrics.py list       # mọi lệnh kèm ví dụ đầu vào
python3 scripts/hospital_metrics.py hoa_von '{"doanh_thu":18,"ty_le_so_du_dam_phi_pct":60,"chi_phi_co_dinh":13.2,"khau_hao_va_lai_vay":3.3,"cong_suat_pct":55}'
```

| Lệnh | Dùng cho |
|---|---|
| `luot_kham`, `khong_den`, `hanh_trinh`, `pheu`, `tach_hai_nhan_to` | Đóng góp tăng giảm theo chuyên khoa; khung giờ trống do không đến; điểm nghẽn hành trình khám; phễu nhập viện, đặt hẹn; tách thay đổi do lượng và do tỷ lệ |
| `cong_suat_giuong`, `ngay_dieu_tri`, `phong_mo`, `may_chan_doan` | Công suất theo hai mẫu số; giường-ngày giải phóng được; giờ mất của phòng mổ; hiệu suất máy theo ca quy đổi |
| `gia_luong_co_cau`, `tap_trung`, `pareto` | Tách doanh thu thành số ca, cơ cấu ca bệnh và doanh thu mỗi ca; phụ thuộc bên trả; nguyên nhân lớn nhất |
| `tu_choi_bhyt`, `ngay_thu_tien`, `drg` | Từ chối thanh toán; số ngày thu tiền và tiền giải phóng; mô phỏng trả theo nhóm chẩn đoán |
| `chi_phi_ca`, `bien_loi_nhuan`, `dong_gop_khoa`, `hoa_von` | Chi phí mỗi ca; EBITDA; lợi nhuận đóng góp; hai điểm hòa vốn theo công suất |
| `dieu_duong`, `nghi_viec` | Số điều dưỡng cần, mức phủ ca; nghỉ việc và chi phí thay người |
| `ty_le_an_toan`, `mat_do_su_co`, `nps` | Tỷ lệ kèm khoảng tin cậy 95%; mật độ trên 1.000 ngày; NPS kèm sai số |
| `cac`, `goi_kham_doanh_nghiep`, `ton_kho`, `vat_tu_bac_si` | Chi phí mỗi người bệnh mới; hợp đồng khám doanh nghiệp; tồn kho; chênh lệch vật tư |
| `lua_co_so`, `dau_tu`, `sai_so_du_bao`, `chi_so_mua_vu` | Cơ sở mới theo lứa; NPV, IRR, hoàn vốn; sai số dự báo; mùa vụ |

Script báo lỗi khi đầu vào vô lý (không đến nhiều hơn số lịch hẹn, tiền từ chối lớn hơn tiền đề nghị). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được.

## Những lỗi làm hỏng một bài phân tích bệnh viện

- **Coi công suất cao là có lãi.** Năm 2025, công suất giường của TNH đi từ 74% lên 95% mà cả năm vẫn lỗ 94,5 tỷ đồng (PT 05, 18, 20).
- **Đọc trung bình hệ thống.** Một cơ sở 82% và một cơ sở 55% cho ra 72%, con số không giúp ai ra quyết định (PT 05).
- **Dùng sai mẫu số.** Tỷ lệ thực hiện chỉ định chia cho số người có chỉ định, không chia cho tổng lượt khám (PT 04); nhiễm khuẩn do thiết bị chia cho ngày dùng thiết bị (PT 26).
- **So các khoa, bác sĩ mà bỏ qua mức độ nặng.** Nơi nhận ca nặng luôn trông kém hiệu quả (PT 06, 25, 28).
- **Kết luận từ vài ca.** Một, hai ca nhiễm khuẩn đủ làm tỷ lệ tháng nhảy vọt; xem khoảng tin cậy (`ty_le_an_toan`).
- **Thấy số sự cố tăng thì kết luận kém an toàn hơn.** Có thể nhân viên báo cáo tốt hơn (PT 27).
- **Gộp tiền túi vào số ngày thu tiền.** Tiền túi thu ngay sẽ che nguồn trả chậm (PT 15).
- **Trình bày mô phỏng DRG như dự báo.** Mức trả chính thức chưa công bố (PT 16).

## Đặt người bệnh lên trước chỉ số

Ở ngành này, một chỉ tiêu đặt sai có thể gây hại cho người thật. Vì vậy:

- Không đề xuất chỉ tiêu làm tăng chỉ định không cần thiết: tỷ lệ nhập viện, số ca chụp, doanh thu mỗi giờ cho từng bác sĩ. Có nhu cầu theo dõi thì đặt cạnh chỉ số chất lượng và để hội đồng chuyên môn quyết.
- Không gợi ý ghi mã bệnh nặng hơn thực tế để được trả nhiều hơn, cho ra viện sớm hay từ chối ca nặng để có lãi. Mục tiêu của mã hóa là đúng thực tế.
- Mỗi chỉ số hiệu quả đi kèm một chỉ số cân bằng: ngày điều trị với tái nhập viện, chi phí vật tư với biến chứng, lượt khám mỗi giờ với hài lòng.
- Skill này không chẩn đoán, không hướng dẫn điều trị. Người dùng hỏi về sức khỏe của chính họ thì khuyên gặp nhân viên y tế; có dấu hiệu nguy cấp thì gọi cấp cứu 115.

## Trung thực với con số

- **Ví dụ trong file PT là tình huống giả định** của "Hệ thống Bệnh viện Minh Họa". Không lấy làm số của người dùng, trung bình ngành hay ngưỡng chuẩn.
- **Phần lớn chỉ số vận hành chưa có số công khai cho bệnh viện tư Việt Nam**: không đến khám, hiệu suất phòng mổ, chi phí mỗi ca, tỷ lệ nghỉ việc, NPS, số ngày thu tiền. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, đưa số thay thế có nguồn ở `vietnam-context.md` nếu có, và chỉ cách tự đo.
- **Cùng chỉ số, nhiều con số.** Tỷ trọng giường tư nhân là 5,25% (8/2025, có đủ tử số và mẫu số) hoặc khoảng 7% (phát biểu năm 2026). Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường, BHYT và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`.
- **Pháp lý là thông tin tham khảo.** Nhiều văn bản trong skill được dẫn qua báo chí, chưa đối chiếu toàn văn; kèm khuyến nghị xác nhận tại văn bản gốc và với pháp chế.
- **Dữ liệu sức khỏe là dữ liệu cá nhân nhạy cảm.** Không chép họ tên, căn cước, số thẻ BHYT, chẩn đoán gắn với người cụ thể vào kết quả; dùng mã người bệnh, mã bác sĩ; gộp hoặc ẩn nhóm quá ít người. Người dùng dán dữ liệu còn tên thật thì nhắc họ ẩn danh trước.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số, mẫu số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Cơ sở 2 cần thêm 12 điểm công suất để hết lỗ"), ghi định nghĩa và phạm vi đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời hạn, chỉ số theo dõi và chỉ số cân bằng.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (`conventions.md` mục 4), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa, mẫu số và hệ thống nguồn; bộ lọc chính là cơ sở, chuyên khoa, bên trả tiền và kỳ. Tách bảng điều hành theo ca, theo ngày (giường, phòng mổ, điều dưỡng) khỏi bảng theo tháng (lợi nhuận, công nợ, chất lượng).

**Bài giảng, case study**: dùng lại bộ số giả định ở `conventions.md` mục 4 hoặc đặt bộ số mới cho khớp nhau (doanh thu theo nguồn trả cộng bằng tổng doanh thu, số ca nhân ngày điều trị bằng tổng ngày điều trị), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, dùng "người bệnh", giải nghĩa chữ viết tắt ở lần đầu (BHYT, DRG, EBITDA, NPS), viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
