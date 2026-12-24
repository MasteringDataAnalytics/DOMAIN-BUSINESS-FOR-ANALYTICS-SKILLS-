---
name: domain-industry-giaoduc
description: 'Kiến thức domain ngành Giáo dục Việt Nam (Domain-Industry_Giaoduc) - 60 phân tích dữ liệu, 10 nhóm: tuyển sinh, chất lượng học thuật, lớp 10-12, hướng nghiệp, trải nghiệm học sinh, giáo viên và vận hành, tài chính, đại học, nghề và trung tâm, EdTech; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về trường học, đại học, trung tâm, ứng dụng học, kể cả khi không nhắc tên skill - phễu tuyển sinh, tái ghi danh, chuyển cấp, sĩ số, hòa vốn lớp, chuyên cần, cảnh báo sớm, học bạ, điểm thi tốt nghiệp, tổ hợp, nguyện vọng, NPS phụ huynh, định mức giáo viên, học phí, công nợ, thôi học, DFW, tín chỉ, hoàn phí, tái đăng ký, IELTS, giữ chân, LTV/CAC; câu như "vì sao sĩ số giảm dù quảng cáo nhiều hơn". Không dùng để giải bài tập, soạn giáo án, tư vấn chọn trường cho một em cụ thể, tư vấn pháp lý hay dựng ebook PDF.'
---

# Domain-Industry_Giaoduc

Giúp Data Analyst và Business User trong trường học, đại học, trường nghề, trung tâm và công ty EdTech đi từ một câu hỏi quản lý tới con số đúng định nghĩa, cách đọc đúng và hành động kịp lịch năm học. Nền tảng là 60 phân tích (PT 01-60) chia 10 nhóm, được Mastering Data Analytics (MDA) biên soạn cho Việt Nam với số liệu có nguồn đến 12/2026. PT 01-44 dựa trên khung của Umbrex cho hệ thống trường phổ thông; PT 45-60 do MDA bổ sung.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("điểm thi giảm", "có lãi mà thiếu tiền") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích; chọn nhóm theo loại đơn vị | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm, ví dụ truy vết, chỉ số nên theo dõi trước | `references/groups/A.md` đến `J.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, dữ liệu trẻ em, mã học sinh, hệ thống, chọn biểu đồ, lộ trình, thuật ngữ | `references/conventions.md` |
| Quy mô ngành, điểm thi, PISA, EdTech, chính sách, thiếu giáo viên, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` và mức đã kiểm tra | `references/sources.md` |
| Tính toán | `scripts/education_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Tuyển sinh và tăng trưởng học sinh | 01-07 | Phễu, tái ghi danh, chuyển cấp, vùng tuyển sinh, chi phí tuyển sinh, giá trị vòng đời, sĩ số |
| B. Chất lượng học thuật | 08-14 | Mầm non, nền tảng đọc và toán, giá trị gia tăng, chênh lệch lớp, chuyên cần, cảnh báo sớm, hỗ trợ |
| C. Kết quả học thuật lớp 10-12 | 15-24 | Đầu vào lớp 10, chọn môn, thi tốt nghiệp, tổ hợp, học sinh giỏi, chứng chỉ, chuyển trường, tải học, ôn thi |
| D. Hướng nghiệp và đầu ra sau lớp 12 | 25-29 | Trúng tuyển, phương thức xét tuyển, du học, tư vấn, cựu học sinh |
| E. Sức khỏe, hành vi và trải nghiệm | 30-33 | Căng thẳng, an toàn học đường, hoạt động ngoài giờ, hài lòng |
| F. Giáo viên và vận hành | 34-38 | Tải dạy, nghỉ việc, bồi dưỡng, phòng học, bếp ăn và xe đưa đón |
| G. Tài chính và tuân thủ | 39-44 | Học phí thực thu, lãi mỗi học sinh, hòa vốn lớp, công nợ, cơ sở mới, rủi ro pháp lý |
| H. Đại học và sau đại học | 45-52 | Nhập học, giữ chân năm nhất, học phần cản trở, tốt nghiệp đúng hạn, tín chỉ, việc làm, nghiên cứu |
| I. Nghề, đào tạo doanh nghiệp và trung tâm | 53-57 | Việc làm đúng nghề, áp dụng vào việc, tái đăng ký, mức tăng điểm, học phí thu trước |
| J. EdTech và học trực tuyến | 58-60 | Giữ chân, trả phí, hiệu quả học tập |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo tuyển sinh") thành câu hỏi ("vì sao học sinh giỏi lớp 9 không ở lại lớp 10?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi, thường là loại đơn vị và cấp học.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa mẫu số và ngày chốt số.** Ba chỗ hay lệch nhất: ai được tính là "đang học"; nhập học trên trúng tuyển hay trên chỉ tiêu; tốt nghiệp chia cho số nhập học hay số còn lại. Kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Trùng mã học sinh, thang điểm lẫn nhau, người bỏ dở biến mất khỏi mẫu, nhóm quá nhỏ. Báo số dòng bị loại và lý do.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc đúng**: khóa trước, kế hoạch, hoặc nhóm tương đồng. Với điểm thi, luôn trừ mặt bằng toàn quốc cùng năm trước khi nói tăng hay giảm.
7. **Diễn giải rồi hành động**, chọn 2-4 việc có người phụ trách (hiệu trưởng, tuyển sinh, tổ trưởng chuyên môn, giáo vụ, kế toán, trưởng khoa, quản lý sản phẩm) và mốc khớp lịch năm học: trước chốt môn lớp 10, sau học kỳ I, trước mùa ghi danh.

## Công cụ tính

```bash
python3 scripts/education_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/education_metrics.py doi_sanh_thi '{"mon":{"Vật lí":{"truong":5.7,"toan_quoc":5.56,"truong_nam_truoc":6.7,"toan_quoc_nam_truoc":6.99}}}'
```

| Lệnh | Dùng cho |
|---|---|
| `pheu`, `giu_chan`, `si_so` | Phễu mọi chuỗi bước; tỷ lệ ở lại theo khối; tách thay đổi sĩ số theo nguồn |
| `cac`, `ltv_truong`, `ltv_thue_bao` | Chi phí tuyển sinh bình quân và biên; giá trị vòng đời ở trường; LTV thuê bao và kịch bản rời bỏ |
| `hoa_von_lop`, `ghep_lop`, `thuc_thu`, `dong_tien`, `bao_phu`, `dau_tu` | Sĩ số hòa vốn; được mất khi ghép lớp; giảm trừ; vốn mùa thấp; học phí thu trước; cơ sở mới |
| `doi_sanh_thi`, `gia_tri_gia_tang`, `chenh_lech_lop`, `hieu_qua_rong` | Vị trí so với toàn quốc, độ lệch học bạ; giá trị gia tăng; khác biệt giữa lớp; hiệu quả so với đối chứng |
| `chuyen_can`, `canh_bao`, `tot_nghiep`, `to_hop`, `phuong_thuc` | Vắng kéo dài; độ nhạy cảnh báo; biên an toàn; điểm bỏ lỡ; tỷ lệ thành công phương thức |
| `nps`, `khoang_cach_bao_cao`, `tai_giao_vien` | NPS kèm sai số; khoảng cách báo cáo bắt nạt; người quá tải và dưới định mức |
| `nhap_hoc`, `dfw`, `tot_nghiep_dai_hoc`, `viec_lam` | Bốn chỉ số đại học hay bị nhầm mẫu số |
| `muc_tang_diem`, `giu_chan_ngay`, `pareto` | Mức tăng mỗi 100 giờ; giữ chân ứng dụng; xếp hạng nguyên nhân |

Script báo lỗi khi đầu vào vô lý (nhập học vượt trúng tuyển, các nhóm sinh viên không cộng đủ khóa). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích giáo dục

- **So điểm thi tuyệt đối giữa hai năm.** Điểm Vật lí cả nước giảm 1,43 điểm từ 2025 sang 2026; trường giảm 1,0 điểm thực ra đang tốt lên.
- **Tăng quảng cáo khi sĩ số giảm.** Phần lớn mức giảm thường nằm ở học sinh trường đã có sẵn.
- **Kết luận nguyên nhân từ hai nhóm tự hình thành.** Em tham gia hoạt động, tự tìm tư vấn, học đều trên ứng dụng vốn đã có động lực hơn. Viết "đi cùng", đề xuất cách kiểm chứng.
- **Khen mức tăng sau hỗ trợ mà không trừ nhóm đối chứng.**
- **Tin bình quân.** Chuyên cần 96%, định mức 96% và công suất phòng 70% đều có thể che hai đầu rất xấu.
- **Lấy số vụ báo cáo làm thước đo an toàn.** Ít báo cáo có thể vì học sinh không dám nói.
- **Đóng lớp dưới hòa vốn đầy đủ.** Lớp đó có thể vẫn đang góp trả chi phí chung, và vài em rời trường là mất hết phần tiết kiệm.
- **Coi tiền thu trước là doanh thu.** Tiền của buổi chưa dạy là nghĩa vụ.
- **Khoe tỷ lệ có việc mà giấu tỷ lệ trả lời; khoe thời gian sử dụng thay cho mức tiến bộ.**
- **Ghép ba con số EdTech thành một xu hướng.** Chúng đo ba phạm vi khác nhau.

## Học sinh trước, phân tích sau

- Dữ liệu ở đây phần lớn là của trẻ em. Làm việc trên mã, không chép lại họ tên, số điện thoại, địa chỉ, thông tin sức khỏe trong kết quả; không báo cáo nhóm nhỏ tới mức đoán ra được một em (`conventions.md` mục 3).
- Điểm rủi ro chỉ để người lớn tới hỏi thăm và giúp đỡ. Từ chối dùng nó để loại học sinh, và nói rõ vì sao.
- Giá trị gia tăng một năm chứa nhiều sai số, không dùng để xếp hạng hay sa thải giáo viên.
- Người dùng nhắc tới một em đang gặp nguy hiểm hoặc có dấu hiệu tự hại thì ưu tiên liên hệ ngay người có trách nhiệm và chuyên môn, gác việc phân tích lại.

## Trung thực với con số

- **"Trường Minh Họa", "Đại học Minh Họa", "Trung tâm Anh ngữ Minh Họa" và các đơn vị Minh Họa khác là giả định.** Không lấy số ví dụ làm số của người dùng, trung bình ngành hay ngưỡng chuẩn.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: tái ghi danh, chi phí tuyển sinh, chuyên cần, giá trị gia tăng, NPS, nghỉ việc của giáo viên trường tư, tái đăng ký của trung tâm. Được hỏi "trung bình ngành" thì nói thẳng là chưa có và chỉ cách tự đo.
- **Cùng chỉ số, nhiều con số.** Học sinh phổ thông 18,5 hoặc 19,08 triệu; giáo viên thiếu 104.516, 97.897 hoặc 43.267 tùy thời điểm và cách tính. Nêu nguồn và phạm vi, không lấy bình quân.
- **Mức kiểm tra nguồn khác nhau.** Nguồn ghi "chưa mở lại bài gốc" hoặc "chỉ thấy đoạn trích" cần tra lại trước khi dùng cho nội dung công khai. Riêng số của EID lấy từ trang tổng hợp.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web các mục đổi nhanh ở đầu `vietnam-context.md`, nhất là quy chế tuyển sinh và thi trên máy tính.
- **Pháp lý là thông tin tham khảo**, đọc qua bài tóm tắt. Với dạy thêm, dữ liệu trẻ em, tuyển sinh, học phí, kèm khuyến nghị xác nhận tại văn bản gốc.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Tám phần mười mức giảm sĩ số nằm ở học sinh đã có sẵn"), ghi mẫu số và ngày chốt số.
3. **Nguyên nhân khả dĩ**: đi xuống cây chỉ số, nêu giả thuyết đã loại và mức chắc chắn của giả thuyết còn lại.
4. **Hành động**: 2-4 việc, người phụ trách, mốc năm học, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (hiệu trưởng, tuyển sinh, tổ trưởng chuyên môn, kế toán trưởng, trưởng khoa, chủ trung tâm, quản lý sản phẩm), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số. Bộ lọc chính là cơ sở, cấp học, khối, khóa nhập học, môn; tuyển sinh và chuyên cần xem theo tuần, học thuật theo học kỳ, tài chính theo tháng. Dữ liệu nhạy cảm tách trang riêng, giới hạn người xem.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (các nguồn sĩ số cộng đúng tổng, bốn nhóm sinh viên bằng số nhập học của khóa), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
