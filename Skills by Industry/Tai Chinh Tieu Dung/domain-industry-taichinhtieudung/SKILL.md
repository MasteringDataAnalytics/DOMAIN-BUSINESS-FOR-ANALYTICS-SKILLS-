---
name: domain-industry-taichinhtieudung
description: 'Kiến thức domain ngành Tài chính tiêu dùng, Fintech và Ví điện tử Việt Nam (Domain-Industry_Taichinhtieudung) - 30 phân tích dữ liệu, 6 nhóm: thu hút và kích hoạt, sử dụng và giữ chân, thanh toán, cho vay và tín dụng, định giá và sinh lời, gian lận và vận hành; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về ví điện tử, trung gian thanh toán, công ty tài chính, cho vay số, mua trước trả sau, kể cả khi không nhắc tên skill - eKYC, CAC, LTV/CAC, MAU, cohort, ví ngủ đông, TPV, take rate, hoàn tiền, merchant, QR, phê duyệt, KS, Gini, roll rate, vintage, thu hồi nợ, NIM, chi phí tín dụng, gian lận, đối soát; câu như "vì sao giao dịch tăng mà doanh thu đứng yên". Ngân hàng có chi nhánh, CASA thì dùng skill ngân hàng bán lẻ. Không dùng để duyệt vay một người thật, tư vấn vay hay đầu tư, dựng ebook PDF.'
---

# Domain-Industry_Taichinhtieudung

Giúp Data Analyst và Business User trong ví điện tử, trung gian thanh toán, công ty tài chính và cho vay số đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động phù hợp quy định. Nền tảng là 30 phân tích (PT 01-30) chia 6 nhóm, đi theo đường đi của một khách hàng, một giao dịch và một khoản vay, do Mastering Data Analytics (MDA) biên soạn cho Việt Nam với số liệu có nguồn đến 23/12/2026.

## Ranh giới

Kết quả phân tích ở ngành này chạm thẳng vào tiền và dữ liệu cá nhân của người khác, nên có vài việc skill không làm:

- **Không quyết định cho một người thật**: không chấm điểm, duyệt, từ chối, đặt lãi suất cho một hồ sơ cụ thể. Phân tích dừng ở nhóm khách, chính sách và cách kiểm tra mô hình.
- **Không tư vấn cá nhân**: không nói nên vay ở đâu, dùng ví nào, có nên mua cổ phiếu hay trái phiếu của công ty trong ngành. Giải thích cách đọc chỉ số thì được.
- **Không giúp lách quy định**: định danh, hạn mức, phòng chống rửa tiền, trần lãi và phí, nhắc nợ. Khi yêu cầu đi theo hướng đó, giúp phần đo mức tuân thủ và chỉ tới bộ phận pháp chế.
- **Nhắc nợ phải đúng luật và tôn trọng khách.** Đề xuất thu hồi luôn đi kèm số khiếu nại (PT 19, 30).

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("dư nợ tăng mà nợ xấu trông vẫn đẹp") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `F.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, hệ thống, so sánh, chọn biểu đồ, lộ trình, thuật ngữ | `references/conventions.md` |
| Thị trường, doanh nghiệp tiêu biểu, quy định, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/consumer_fintech_metrics.py` |

| Nhóm | PT | Hỏi về | Dùng chính ở |
|---|---|---|---|
| A. Thu hút khách hàng và kích hoạt | 01-04 | Phễu mở ví, chi phí thu hút, giao dịch đầu tiên, phân khúc | Ví, cho vay |
| B. Sử dụng, giữ chân và giá trị khách hàng | 05-09 | Tần suất, giữ chân, ví ngủ đông, bán chéo, giá trị vòng đời | Ví |
| C. Doanh thu và hiệu quả thanh toán | 10-14 | Giá trị thanh toán, tỷ lệ thu phí, biên mỗi giao dịch, khuyến mại, đơn vị chấp nhận | Ví, trung gian thanh toán |
| D. Cho vay và chất lượng tín dụng | 15-20 | Phê duyệt, chấm điểm, trượt nhóm nợ, đợt giải ngân, thu hồi, dự phòng | Cho vay |
| E. Định giá, vốn và khả năng sinh lời | 21-24 | Biên sau rủi ro, định giá, thanh khoản, lãi lỗ sản phẩm | Cho vay |
| F. Gian lận, tuân thủ và vận hành | 25-30 | Gian lận, định danh, giao dịch lỗi, đối soát, chi phí phục vụ, khiếu nại | Cả hai |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo giao dịch") thành câu hỏi ("vì sao doanh thu thanh toán đứng yên dù giá trị giao dịch tăng 6,7%?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Bốn chỗ hay lệch nhất: khách hoạt động tính theo giao dịch hay lượt mở ứng dụng; chi phí thu hút có gồm khuyến mại và chia cho khách kích hoạt hay ví mở; nợ xấu tính theo ngày quá hạn hay nhóm nợ của CIC, trước hay sau xóa nợ; tỷ lệ thu phí gộp hay thuần. Kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Một người nhiều ví, giao dịch từ tiền thưởng, nạp tiền rồi thanh toán bị đếm hai lần, nợ cơ cấu lại hiện là đúng hạn, nợ đã xóa biến mất khỏi mẫu số, nhóm khách và đợt giải ngân chưa đủ tuổi. Báo số dòng bị loại và lý do.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng độ tuổi với nhóm khách hoặc đợt giải ngân trước, kế hoạch, hoặc nhóm đối chứng. Nói rõ đang dùng mốc nào, và mốc hiệu lực của quy định mới có nằm giữa hai kỳ không.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (sản phẩm, tăng trưởng, rủi ro, thu hồi nợ, nguồn vốn, vận hành, tuân thủ) và thời điểm, kèm chỉ số theo dõi.

## Công cụ tính

```bash
python3 scripts/consumer_fintech_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/consumer_fintech_metrics.py bien_sau_rui_ro '{"truoc":{"loi_suat":32.0,"chi_phi_von":8.5,"chi_phi_tin_dung":12.0,"chi_phi_hoat_dong":7.5},"sau":{"loi_suat":31.8,"chi_phi_von":9.1,"chi_phi_tin_dung":12.8,"chi_phi_hoat_dong":7.3}}'
```

| Lệnh | Dùng cho |
|---|---|
| `pheu`, `hoan_von`, `ltv_cac` | Phễu mở ví hoặc phễu vay; chi phí thu hút và tháng hoàn vốn; giá trị vòng đời trên chi phí thu hút |
| `gan_ket`, `giu_chan`, `khach_hoat_dong` | Người dùng trong ngày từ MAU và mức gắn kết; so nhóm khách cùng độ tuổi; khách mới bù khách ngủ đông |
| `tach_nhan_to`, `ty_le_thu_phi` | Tách giá trị thanh toán thành khách, tần suất, giá trị bình quân; tách tỷ lệ thu phí thành giá và cơ cấu |
| `bien_giao_dich`, `khuyen_mai`, `doi_chung` | Biên và điểm hòa vốn mỗi giao dịch; chi phí cho một giao dịch tăng thêm; hiệu quả so với nhóm đối chứng |
| `cham_diem`, `truot_nhom`, `dot_giai_ngan` | KS, AUC, Gini theo nhóm điểm; tỷ lệ trượt tới nợ xấu; so tổn thất các đợt giải ngân cùng tháng tuổi |
| `thu_hoi`, `du_phong` | Tỷ lệ kiểm soát và chi phí thu hồi; bao phủ, chi phí tín dụng quy năm, tổn thất dự kiến |
| `bien_sau_rui_ro`, `dinh_gia`, `thanh_khoan`, `loi_nhuan_san_pham` | Các lớp chi phí trên dư nợ; lợi suất tối thiểu; chi phí vốn, tháng thiếu tiền khi căng; sản phẩm nào nuôi sản phẩm nào |
| `gian_lan`, `pareto`, `doi_soat`, `chi_phi_phuc_vu`, `chi_phi_moi_giao_dich` | Tổn thất và chất lượng cảnh báo; xếp hạng nguyên nhân lỗi, khiếu nại; lệch đối soát; chi phí phục vụ, CIR |

Script báo lỗi khi đầu vào vô lý (bước sau của phễu đông hơn bước trước, tỷ lệ xấu lũy kế giảm theo tuổi). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra. Sửa script xong thì chạy `tu_kiem`.

## Những lỗi làm hỏng một bài phân tích ví điện tử và cho vay tiêu dùng

- **Khoe số ví đã mở.** Tháng 9/2025 cả nước có 49,57 triệu ví kích hoạt nhưng chỉ 30,35 triệu ví hoạt động.[4] Số cần nhìn là khách còn giao dịch, theo từng nhóm vào cùng kỳ.
- **Tính chi phí thu hút mà quên khuyến mại**, hoặc chia cho lượt cài đặt. Con số trông thấp hơn thực tế nhiều lần và mọi quyết định ngân sách sau đó đều lệch.
- **Đọc giá trị giao dịch tăng như doanh thu tăng.** Phần tăng thêm có thể là chuyển tiền miễn phí. Tách cơ cấu trước khi khen.
- **Đo khuyến mại bằng cách so trước với sau.** Không có nhóm đối chứng thì xu hướng chung và ngày lễ bị tính thành công của chương trình.
- **Yên tâm vì tỷ lệ nợ xấu thấp khi dư nợ đang tăng nhanh.** Khoản vay mới chưa kịp quá hạn nên làm loãng tỷ lệ. Phải xem đợt giải ngân ở cùng tháng tuổi (PT 18).
- **Đọc nợ nhóm 2 giảm là tin tốt.** Nợ có thể đang trượt tiếp sang nhóm xấu hơn. Ma trận dịch chuyển mới trả lời được (PT 17).
- **Khen biên lãi thuần cao.** Chi phí tín dụng có thể lấy hơn một nửa. Chỉ số cần nhìn là phần còn lại sau rủi ro và vận hành, cùng một mẫu số.
- **Chống gian lận chỉ bằng số tiền chặn được.** Thiếu tỷ lệ cảnh báo đúng thì không biết bao nhiêu khách thật đang bị chặn nhầm.
- **Nối chuỗi số liệu qua mốc đổi quy định**: hạn mức ví từ tháng 11/2025,[4] ngưỡng vay giá trị nhỏ từ 15/8/2026.[26] Giá trị bình quân nhảy bậc do hạn mức, không do hành vi.
- **Kết luận nguyên nhân từ tương quan**, như "liên kết ngân hàng làm khách ở lại". Khách có nhu cầu vốn đã tự liên kết; cần thử nghiệm.

## Trung thực với con số

- **"Công ty Tài chính số Minh Họa" là giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn. LTV/CAC 3 lần, hoàn vốn 12 tháng, mạng lưới hoạt động 60% là ngưỡng nội bộ minh họa.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: chi phí thu hút, tỷ lệ hoàn tất mở ví, tỷ lệ giữ chân, tỷ lệ thu phí từng ví, tỷ lệ phê duyệt, tổn thất theo đợt giải ngân, tỷ lệ gian lận, tỷ lệ giao dịch thành công. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, chỉ cách tự đo và chỉ số thay thế ở cuối `vietnam-context.md`.
- **Cùng chỉ số, nhiều con số.** Nợ xấu công ty tài chính năm 2025 là 8,6% theo FiinRatings[2] và 7,2% theo FiinGroup;[8] người trưởng thành có tài khoản là 70,6%[33] hay 88,96%.[9] Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026, phần lớn lấy qua báo chí.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`. Dự báo 2027 và 2030 viết là dự báo.
- **Pháp lý là thông tin tham khảo.** Với cho vay điện tử, trung gian thanh toán, xử lý nợ, phòng chống rửa tiền, dữ liệu cá nhân, kèm khuyến nghị xác nhận tại văn bản gốc. Các văn bản đánh dấu (*) trong `vietnam-context.md` mới đọc qua báo chí.
- **Lịch sử giao dịch là dữ liệu cá nhân nhạy cảm.**[32] Không chép tên, số điện thoại, số tài khoản, căn cước vào kết quả; dùng mã khách đã che. Cảnh báo gian lận là dấu hiệu cần điều tra, không phải kết luận về một người.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Dư nợ tăng chỉ giải thích 72 trong 234 tỷ đồng chi phí tín dụng tăng thêm"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi, và chỉ số có thể xấu đi vì hành động đó (chặn gian lận chặt hơn thì xem số khách bị chặn nhầm).
5. **Giả định và giới hạn**: dữ liệu còn thiếu, điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (trưởng sản phẩm, trưởng tăng trưởng, giám đốc rủi ro, trưởng thu hồi nợ, nguồn vốn, vận hành, tuân thủ), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số. Giao dịch lỗi và gian lận cần nhịp trong ngày; nợ quá hạn theo ngày hoặc tuần; giữ chân, đợt giải ngân, lãi lỗ sản phẩm theo tháng. Tháng chưa đủ dữ liệu phải được đánh dấu.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (khách × tần suất × giá trị bình quân bằng giá trị thanh toán; lợi suất trừ ba lớp chi phí bằng biên lợi nhuận; khách đầu kỳ cộng mới cộng quay lại trừ ngủ đông bằng cuối kỳ), ghi rõ "số giả định", dùng tên công ty hư cấu, đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Ngân hàng Nhà nước", "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
