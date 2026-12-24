# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `si_so` là lệnh của `scripts/education_metrics.py`.

Mục lục: 1 Sĩ số giảm · 2 Nhiều gia đình quan tâm mà ít nhập học · 3 Chi phí tuyển sinh tăng · 4 Học sinh giỏi rời đi sau lớp 9 · 5 Điểm thi giảm so với năm trước · 6 Học bạ đẹp, điểm thi thấp · 7 Một môn yếu kéo dài · 8 Chuyên cần bình quân cao mà vẫn có em tụt · 9 Hỗ trợ, ôn thi nhiều mà không tiến bộ · 10 Tỷ lệ đỗ cao mà phụ huynh không hài lòng · 11 Số vụ bắt nạt bằng 0 hoặc tăng đột ngột · 12 Học sinh lớp 12 kiệt sức · 13 Giáo viên nghỉ nhiều · 14 Chi phí mỗi học sinh tăng · 15 Có lãi mà thiếu tiền · 16 Giảm học phí mà không giữ được người · 17 Muốn ghép lớp, đóng nhóm môn · 18 Sinh viên trúng tuyển không nhập học · 19 Sinh viên bỏ học, ra trường trễ · 20 Trung tâm doanh số tăng mà cạn tiền · 21 Học viên không đăng ký tiếp · 22 Ứng dụng nhiều lượt cài, ít người trả tiền · 23 Đào tạo xong không ai dùng · 24 Các phòng ban báo số khác nhau

## 1. Sĩ số giảm

1. Tách mức giảm thành **ở lại, chuyển cấp nội bộ, tuyển mới** (`si_so`). Phản xạ tăng quảng cáo chỉ đúng khi phần lớn nằm ở tuyển mới.
2. Phần ở lại lớn nhất → tái ghi danh theo khối (`giu_chan`, PT 02). Dồn vào một khối là vấn đề của khối đó; rải đều các khối là học phí, dịch vụ hoặc đối thủ mới.
3. Phần chuyển cấp lớn nhất → mục 4. Phần tuyển mới lớn nhất → mục 2.
4. Trước khi kết luận, so với số trẻ cùng độ tuổi trong vùng (PT 04). Sĩ số giảm ít hơn số trẻ trong vùng là đang tăng thị phần.

## 2. Nhiều gia đình quan tâm hơn mà nhập học không tăng

1. Khử trùng theo số điện thoại và ngày sinh trước. Tỷ lệ bước đầu thấp thường do một gia đình được đếm ở ba kênh.
2. Tính phễu theo từng bước và **theo nguồn** (`pheu`, PT 01). Tỷ lệ giảm ở mọi nguồn → tốc độ phản hồi, tư vấn. Chỉ giảm ở nguồn mới → chất lượng nguồn.
3. Mất ở bước tham quan → trải nghiệm tại trường. Mất sau khi giữ chỗ → gia đình giữ nhiều trường, nhất là quanh ngày công bố điểm chuẩn lớp 10 công lập.
4. So theo **số tuần còn lại tới ngày khai giảng**. So theo tháng lịch dễ báo động sai khi mùa tuyển sinh dịch chuyển.

## 3. Chi phí để có một học sinh tăng

1. Tính CAC bình quân và **CAC biên** từng kênh (`cac`, PT 05). Biên vượt trần trong khi bình quân còn dưới trần → kênh đã bão hòa, dừng rót thêm.
2. CAC mọi kênh cùng tăng → tỷ lệ chuyển đổi phễu giảm (mục 2), không phải giá quảng cáo.
3. Kiểm tra cách gán nguồn: gia đình thấy biển bảng nhưng điền "tìm trên mạng". Không cắt kênh nhận biết chỉ vì bảng gán nguồn.
4. Đặt cạnh LTV cùng cấp học (`ltv_truong`, PT 06). Cùng một mức CAC, học sinh vào lớp 10 chịu được ít hơn học sinh vào mầm non vì chỉ còn ba năm học.

## 4. Học sinh giỏi rời đi sau lớp 9

1. So điểm đầu cấp và điểm lớp 9 của nhóm ở lại với nhóm rời đi (PT 03). Nhóm rời đi giỏi hơn mới đúng là vấn đề này; giỏi bằng nhau thì xem học phí, khoảng cách.
2. Phân nhóm rời đi theo nơi đến. Vào trường chuyên, công lập tốp đầu → cạnh tranh bằng lộ trình lớp 10-12. Sang trường tư khác → hỏi trực tiếp vì sao.
3. Nối với **điểm đầu vào lớp 10** (PT 15) và kết quả thi ba năm sau (PT 17): đây là cách định giá thiệt hại đầy đủ, vì mất một em giỏi không chỉ mất học phí.

## 5. Điểm thi giảm so với năm trước

1. Trừ mặt bằng toàn quốc cùng năm trước (`doi_sanh_thi`, PT 17). Điểm giảm mà vị trí so với toàn quốc tăng là trường đang tiến bộ trong một năm đề khó.
2. Vị trí thật sự giảm → tách **đầu vào** và **phần tăng trong ba năm** (cây nhóm C, PT 15, 10). Phần lớn nằm ở đầu vào thì thêm giờ ôn lớp 12 không giải quyết được.
3. Phần tăng giảm → tách theo môn, rồi theo lớp (PT 11). Một môn → mục 7. Một lớp → giáo viên, chuyên cần.
4. Kiểm tra số thí sinh mỗi môn: từ khi được chọn môn, nhóm dự thi thay đổi làm điểm bình quân đổi theo dù chất lượng dạy giữ nguyên (PT 16).

## 6. Điểm học bạ đẹp nhưng điểm thi thấp

1. Tính độ lệch học bạ theo **môn và theo giáo viên** (`doi_sanh_thi`, PT 17). Lệch đều cả trường là chuẩn chấm; lệch ở vài người là đánh giá cá nhân.
2. So điểm giáo viên với bài chung cùng nội dung (PT 09). Vẫn lệch → đề kiểm tra trên lớp quá dễ hoặc ôn sát đề.
3. Hậu quả cần nói rõ với người dùng: cảnh báo sớm dựa trên học bạ sẽ bỏ sót chính những em này (PT 13).

## 7. Một môn yếu kéo dài

1. Đặt cạnh nhau bốn con số của môn đó: giá trị gia tăng (PT 10), tỷ lệ giáo viên nghỉ (PT 35), tỷ lệ phụ thuộc học thêm (PT 23), hiệu quả mỗi 10 giờ ôn (PT 24).
2. Nghỉ việc cao → ổn định đội ngũ trước. Đội ngũ ổn mà học thêm nhiều → chất lượng dạy trên lớp. Giờ ôn nhiều mà không tăng điểm → cách ôn và học liệu.
3. Các dấu hiệu đi cùng nhau là **giả thuyết**, chưa phải nguyên nhân. Nói rõ điều đó và đề xuất cách kiểm tra (đổi một yếu tố, so với lớp chưa đổi).

## 8. Chuyên cần bình quân cao mà vẫn nhiều em tụt lại

1. Tính tỷ lệ **vắng kéo dài** bên cạnh bình quân (`chuyen_can`, PT 12). Bình quân 96% vẫn che được một nhóm vắng trên 10%.
2. Tách vắng có phép và không phép, theo thứ trong tuần, theo tiết. Dồn trước kỳ thi ở lớp 12 thường là đi luyện thi; dồn vào một môn là vấn đề của môn đó.
3. Đưa danh sách mã học sinh cho chủ nhiệm trong tuần, đừng chờ báo cáo cuối kỳ (PT 13).

## 9. Hỗ trợ, ôn thi nhiều mà không thấy tiến bộ

1. Trừ mức tăng của **nhóm đối chứng** (`hieu_qua_rong`, PT 14). Phần lớn mức tăng thường xảy ra cả khi không hỗ trợ.
2. Hiệu quả ròng gần 0 → xem em nào được chọn. Chọn nhầm em chỉ sụt một lần thì tự hồi phục cũng trông như hiệu quả.
3. Có hiệu quả nhưng đắt → so chi phí mỗi 0,1 độ lệch chuẩn giữa kèm riêng và nhóm nhỏ.
4. Tổng giờ học đã quá cao → thêm giờ không đi cùng thêm điểm (PT 23), chuyển sang mục 12.

## 10. Tỷ lệ đỗ đại học rất cao mà phụ huynh vẫn không hài lòng

1. Báo lại bằng **nhóm trường và nguyện vọng một** (PT 25). Phụ huynh so sánh hai con số này, không so tỷ lệ đỗ chung.
2. Nguyện vọng một thấp → so nhóm được tư vấn với nhóm chưa (PT 28), và số em dư nhiều điểm so với ngành trúng tuyển.
3. Đầu ra tốt mà NPS thấp → đọc câu trả lời mở (PT 33). Lý do hay gặp là không biết con đang tiến bộ ra sao, một việc sửa được bằng báo cáo định kỳ.

## 11. Số vụ bắt nạt bằng 0, hoặc tăng đột ngột

1. So với khảo sát ẩn danh (`khoang_cach_bao_cao`, PT 31). Không có báo cáo nào trong một trường hàng nghìn em thường là kênh báo cáo hỏng.
2. Tăng sau khi mở kênh mới → tín hiệu tốt, theo dõi **tỷ lệ tái diễn** thay cho tổng số vụ.
3. Tăng khi kênh không đổi → tách theo địa điểm, thời điểm, khối.
4. Có em đang gặp nguy hiểm thì chuyển ngay cho người phụ trách, việc phân tích để sau.

## 12. Học sinh lớp 12 căng thẳng, mệt mỏi

1. Cộng đủ bốn loại giờ học kể cả học thêm và tự học (PT 23), đặt cạnh giờ ngủ.
2. Vẽ tổng giờ học với kết quả thi thử. Đường nằm ngang ở vùng giờ cao → giảm giờ gần như không mất điểm.
3. So thời gian chờ gặp chuyên viên tư vấn với số em vượt ngưỡng (PT 30). Thiếu người giúp thì bổ sung người trước, làm thêm khảo sát sau.

## 13. Giáo viên nghỉ nhiều

1. Tách **biến động đáng tiếc** khỏi tổng số nghỉ (PT 35). Tỷ lệ chung cao mà nhóm giỏi ở lại là câu chuyện khác hẳn.
2. Dồn vào một tổ → tải dạy, tổ trưởng, thu nhập ngoài thị trường của môn đó. Dồn vào người dưới hai năm → cách tuyển và kèm người mới.
3. Xem tổng tải gồm cả giờ ngoài dạy (`tai_giao_vien`, PT 34). Bình quân định mức đẹp vẫn che được nhóm quá tải.

## 14. Chi phí giáo viên mỗi học sinh tăng

1. Đi theo cây nhóm F: **đơn giá tiết × số tiết mở ÷ sĩ số lớp**. Chỉ nhánh đầu mới liên quan tới lương.
2. Số tiết tăng → số nhóm môn lựa chọn nhỏ (PT 16, 07). Sĩ số giảm → quay về mục 1.
3. Đơn giá tăng → tỷ trọng giáo viên thỉnh giảng, dạy vượt giờ do thiếu người (PT 34, 35).

## 15. Có lãi trên sổ mà thiếu tiền

1. Vẽ dòng tiền theo tháng và cộng **chuỗi tháng âm liên tiếp** (`dong_tien`, PT 42), không chỉ ba tháng hè.
2. Thiếu đúng vào mùa hè năm nào cũng vậy → đặc điểm mô hình, xử lý bằng kế hoạch vốn. Thiếu ở tháng thu học phí → công nợ.
3. Công nợ trên 60 ngày → vừa là tiền, vừa là dấu hiệu gia đình sắp rời trường (PT 02).
4. Vừa mở cơ sở mới → tách dòng tiền cơ sở mới khỏi cơ sở cũ (`dau_tu`, PT 43).

## 16. Giảm học phí nhiều mà không giữ thêm được học sinh

1. Tách giảm trừ theo loại (`thuc_thu`, PT 39) rồi so tỷ lệ tái ghi danh của từng nhóm với nhóm **không được giảm**.
2. Bằng nhau → khoản đó chỉ làm mất doanh thu. Thỏa thuận riêng thường nằm ở đây.
3. Cao hơn → vẫn cần trừ yếu tố chọn lọc: em được học bổng vốn đã học tốt và gắn bó.

## 17. Có nên ghép lớp, đóng nhóm môn nhỏ

1. So sĩ số với sĩ số hòa vốn **đầy đủ** và với hòa vốn chỉ tính chi phí trực tiếp (`hoa_von_lop`, PT 41). Lớp dưới mức đầy đủ nhưng trên mức trực tiếp vẫn đang góp trả chi phí chung.
2. Tính số em rời trường làm mất hết phần tiết kiệm (`ghep_lop`). Con số này thường nhỏ đến bất ngờ.
3. Nhóm môn nhỏ do cách mở tổ hợp → sửa từ khâu chọn môn lớp 10 (PT 16) rẻ hơn ghép giữa chừng.

## 18. Thí sinh trúng tuyển không nhập học

1. Hỏi lại mẫu số: nhập học trên **trúng tuyển** hay trên **chỉ tiêu** (`nhap_hoc`, PT 45).
2. Tách theo phương thức và ngành. Dồn vào một phương thức → thí sinh giữ nhiều lựa chọn; dồn vào một ngành → học phí, việc làm của ngành.
3. Trước khi bỏ một phương thức, xem kết quả năm nhất và tỷ lệ thôi học của sinh viên đến từ đó (PT 46).

## 19. Sinh viên bỏ học, ra trường trễ

1. Xếp cả khóa nhập học vào bốn ô: đúng hạn, trễ, còn học, thôi học, tổng phải bằng số nhập học (`tot_nghiep_dai_hoc`, PT 48).
2. Mất chủ yếu ở năm nhất → tuần học cuối cùng còn đăng nhập hệ thống (PT 46). Mất rải đều → tài chính, định hướng ngành.
3. Còn học nhiều → tách nhóm **đủ tín chỉ nhưng thiếu chuẩn ngoại ngữ**, đây là nhóm giúp được nhanh nhất.
4. Còn thiếu tín chỉ → học phần cản trở, xếp theo số tín chỉ bị chậm chứ không theo tỷ lệ trượt (`dfw`, PT 47).

## 20. Trung tâm có doanh số tăng mà cạn tiền

1. Tính học phí đã thu cho phần **chưa dạy** và tỷ lệ bao phủ (`bao_phu`, PT 57). Doanh số bán gói dài làm báo cáo đẹp trong khi nghĩa vụ dạy tăng theo.
2. Tỷ lệ bao phủ giảm liên tục → tiền khóa sau đang trả cho khóa trước. Nói thẳng rủi ro này với người ra quyết định, trước mọi đề xuất tăng quảng cáo.
3. Bao phủ ổn mà vẫn thiếu tiền → chi phí cơ sở mới, hoàn phí.

## 21. Học viên không đăng ký khóa tiếp theo

1. Loại học viên không còn khóa để học khỏi mẫu số (PT 55).
2. Tách lý do **đã đạt mục tiêu** và **thất vọng**. Nhóm đầu nên xin giới thiệu, nhóm sau cần sửa sản phẩm.
3. Đối chiếu tái đăng ký với mức tăng điểm từng lớp (`muc_tang_diem`, PT 56). Đi cùng nhau thì giảm giá không giải quyết được.

## 22. Ứng dụng nhiều lượt cài, ít người trả tiền

1. Chạy phễu cài đặt → đăng ký → dùng thử → trả phí (`pheu`, PT 59) theo từng nguồn.
2. Giữ chân ngày 1 thấp (`giu_chan_ngay`, PT 58) → bài học đầu tiên, làm trước khi tối ưu trang bán hàng.
3. LTV trên CAC vừa đủ → thử kịch bản rời bỏ cao hơn (`ltv_thue_bao`) trước khi tăng ngân sách.
4. Khác biệt giữa hai nhóm người dùng chưa chứng minh tính năng có tác dụng; cần thử nghiệm A/B.

## 23. Đào tạo nhân viên xong không ai dùng

1. Đo bốn mốc: hài lòng, đạt bài kiểm tra, **còn áp dụng sau 90 ngày**, chỉ số công việc (PT 54). Phần hụt giữa mốc hai và ba là vấn đề sau lớp học.
2. Hỏi người học thiếu gì để dùng: dữ liệu, thời gian, hay việc thật cần dùng tới.
3. Với giáo viên, so khóa bên ngoài với kèm riêng và dự giờ (PT 36).

## 24. Tuyển sinh, đào tạo, kế toán báo ba con số học sinh khác nhau

1. Đối chiếu theo thứ tự hay lệch nhất: **ngày chốt số**, em bảo lưu, em đã nộp giữ chỗ nhưng chưa học, em chuyển cơ sở, em học thử.
2. Lấy một khối, dò từng mã học sinh. Một mẫu nhỏ khớp hoàn toàn đáng tin hơn so tổng cả trường.
3. Chốt định nghĩa ở `conventions.md` mục 1 rồi mới tính lại.
