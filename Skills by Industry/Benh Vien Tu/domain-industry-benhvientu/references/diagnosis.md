# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau. Tên trong ngoặc như `hoa_von` là lệnh của `scripts/hospital_metrics.py`.

Mục lục: 1 Giường kín mà vẫn lỗ · 2 Doanh thu tăng mà tiền về chậm · 3 Lượt khám tăng mà ca nội trú giảm · 4 Doanh thu mỗi ca tăng, chưa rõ vì sao · 5 Người bệnh chờ lâu · 6 Thiếu giường · 7 Phòng mổ kín lịch mà ít ca · 8 Đề xuất mua thêm máy · 9 Từ chối thanh toán BHYT tăng · 10 Lo lỗ khi trả theo nhóm chẩn đoán · 11 Chi phí nhân sự vượt kế hoạch · 12 Điều dưỡng nghỉ nhiều, ca đêm thiếu · 13 Tái nhập viện hoặc nhiễm khuẩn tăng · 14 Báo cáo sự cố tăng đột ngột · 15 Người bệnh không quay lại, điểm hài lòng thấp · 16 Quảng cáo tốn mà ít người bệnh mới · 17 Tồn kho cao mà vẫn hết hàng · 18 Cơ sở mới chậm hơn phương án đầu tư · 19 Hai phòng ban báo hai con số

## 1. Giường gần kín mà bệnh viện vẫn lỗ

1. Tách theo cơ sở trước khi làm gì khác (`cong_suat_giuong`, PT 05). Trung bình hệ thống thường ghép một nơi gần đầy với một nơi còn trống.
2. Tính hai điểm hòa vốn (`hoa_von`, PT 20). Đã qua điểm hòa vốn EBITDA mà chưa qua điểm trước thuế → gánh nặng là khấu hao và lãi vay (PT 18). Chưa qua cả hai → giá, cơ cấu ca bệnh hoặc chi phí vận hành.
3. Công suất cao vì nhiều ca hay vì nằm lâu: ngày điều trị trung bình tăng trong khi số ca đứng yên → PT 06.
4. Công suất đủ, vẫn lỗ → doanh thu mỗi ca (PT 10) và chi phí mỗi ca (PT 17).

## 2. Doanh thu tăng mà tiền về chậm

1. Số ngày thu tiền theo từng bên trả (`ngay_thu_tien`, PT 15). Doanh thu tăng ở BHYT hoặc bảo hiểm tư nhân, tiền túi đứng yên → cơ cấu nguồn trả đổi (PT 09), chưa hẳn thu kém đi.
2. Tách ngày chậm gửi và ngày chậm trả. Phần chậm gửi lớn → hồ sơ bệnh án hoàn thiện muộn (PT 14). Phần chậm trả lớn → dự toán BHYT, quyết toán quý, điều khoản hợp đồng.
3. Công nợ có khoản đã bị từ chối nhưng chưa ghi giảm → mục 9.

## 3. Lượt khám tăng mà ca nội trú giảm

1. Tách phần do lượt khám và phần do tỷ lệ chuyển (`tach_hai_nhan_to`, PT 04).
2. Chuyên khoa nào tăng (`luot_kham`, PT 01): nhi, khám sức khỏe tăng thì tỷ lệ chuyển giảm là bình thường.
3. Phễu chỉ định nhập viện (`pheu`): rơi ở tư vấn tới đồng ý → chi phí và phần tự trả (PT 12); rơi ở đồng ý tới nhập viện → hết giường, hẹn mổ xa (PT 05, 07).
4. Giữ ranh giới chuyên môn: mục tiêu là người có chỉ định được điều trị thuận tiện, không đặt chỉ tiêu nhập viện.

## 4. Doanh thu mỗi ca tăng, chưa rõ vì sao

1. Tách cơ cấu ca bệnh và doanh thu trong từng nhóm bệnh (`gia_luong_co_cau`, PT 10).
2. Phần trong nhóm bệnh tăng: đặt cạnh lịch điều chỉnh giá. Tăng nhiều hơn mức đổi giá → số dịch vụ mỗi ca tăng, xem cùng bác sĩ theo phác đồ (PT 28).
3. Chi phí vật tư tăng cùng nhịp → doanh thu tăng nhưng lãi mỗi ca không đổi (`chi_phi_ca`, PT 17, 34).

## 5. Người bệnh chờ lâu

1. Đo từng bước bằng trung vị và mức 90% người bệnh không vượt quá (`hanh_trinh`, PT 03); tách người có và không có cận lâm sàng.
2. Nghẽn ở chờ khám → lịch bác sĩ, giờ cao điểm (PT 21, 01). Nghẽn ở chờ kết quả → lấy mẫu, công suất máy, người đọc kết quả (PT 08); thêm bàn khám sẽ không giúp nhiều.
3. So hai cơ sở ở cùng số lượt khám mỗi giờ trước khi kết luận về quy trình.

## 6. Thiếu giường

1. Tính công suất trên giường mở thực tế, theo ngày trong tuần và giờ cao điểm (PT 05).
2. Giường-ngày có thể giải phóng nếu đạt mục tiêu ngày điều trị (`ngay_dieu_tri`, PT 06). Kiểm tra ngày ra viện dồn vào thứ Hai: thiếu người duyệt ra viện cuối tuần.
3. Cơ sở khác trong hệ thống còn trống → điều phối ca phù hợp trước khi kê thêm giường.
4. Rút ngắn ngày nằm luôn đọc cùng tái nhập viện 30 ngày (PT 25).

## 7. Phòng mổ báo kín lịch mà ít ca

1. Chia giờ mở phòng thành có ca mổ, trống lịch, bắt đầu muộn, chuyển ca (`phong_mo`, PT 07).
2. Trống lịch lớn → cách chia khung giờ cho khoa. Bắt đầu muộn lớn → chuẩn bị người bệnh, ê kíp đầu ngày. Chuyển ca lớn → quy trình dọn phòng, so trong cùng loại phẫu thuật.
3. Giờ trực cấp cứu ban đêm bị tính vào mẫu số sẽ làm hiệu suất thấp giả.

## 8. Khoa đề xuất mua thêm máy

1. Hiệu suất theo ca quy đổi của mọi máy cùng loại trong hệ thống (`may_chan_doan`, PT 08).
2. Máy còn trống mà người bệnh vẫn chờ → thiếu người chụp hoặc người đọc, không thiếu máy.
3. Quá tải thật và không điều phối được → NPV, thời gian hoàn vốn chỉ trên dòng tiền tăng thêm (`dau_tu`, PT 36).

## 9. Từ chối thanh toán BHYT tăng

1. Đếm theo tháng phát sinh dịch vụ, theo tiền và theo hồ sơ (`tu_choi_bhyt`, PT 13). Hồ sơ bị từ chối tăng, tiền không tăng → lỗi hành chính nhỏ; tiền tăng, hồ sơ không tăng → vài nhóm dịch vụ, thuốc giá trị lớn.
2. Từ chối tự động hay chủ động: tự động → lỗi dữ liệu, mã, chữ ký (PT 14); chủ động → điều kiện thanh toán, chỉ định chuyên môn.
3. Lỗi dồn vào một khoa hay một danh mục vừa đổi quy định → sửa quy tắc kiểm tra trước khi gửi.

## 10. Lo lỗ khi trả theo nhóm chẩn đoán

1. Mô phỏng từng nhóm với mức trả giả định và kịch bản thấp hơn 5%, 10% (`drg`, PT 16). Nói rõ mức trả chính thức chưa công bố.
2. Nhóm lỗ có tỷ lệ ghi bệnh kèm thấp → sửa mã hóa đúng thực tế trước (PT 14). Nhóm lỗ có ngày nằm dài hoặc vật tư chênh giữa bác sĩ → PT 06, 34.
3. Không đề xuất cho ra viện sớm hay tránh nhận ca nặng để có lãi.

## 11. Chi phí nhân sự vượt kế hoạch

1. Đọc cùng lúc ba con số: phần trăm doanh thu, chi phí mỗi giờ công, giờ công mỗi ca (PT 24, `bien_loi_nhuan`). Phần trăm cao mà hai số sau bình thường → doanh thu chưa đủ để chia, thường ở cơ sở mới.
2. Chi phí mỗi giờ công tăng → làm thêm giờ, thù lao theo ca. Giờ công mỗi ca tăng → xếp ca (PT 22).
3. Kiểm thù lao bác sĩ cộng tác có đang nằm ở dịch vụ mua ngoài không.

## 12. Điều dưỡng nghỉ nhiều, ca đêm thiếu người

1. Tỷ lệ nghỉ theo nhóm thâm niên (`nghi_viec`, PT 23). Dồn vào người mới → đào tạo, kèm cặp; dồn vào người lâu năm → lương, lộ trình, quản lý.
2. Mức phủ từng ca theo cấp chăm sóc (`dieu_duong`, PT 22). Trung bình tháng đủ người vẫn có thể che nhiều đêm thiếu.
3. Đặt cạnh giờ làm thêm và sự cố (PT 27): thiếu người, làm thêm nhiều, nghỉ việc tăng thường đi cùng nhau.

## 13. Tái nhập viện hoặc nhiễm khuẩn tăng

1. Kiểm số ca nhỏ trước (`ty_le_an_toan`, PT 25, 26). Khoảng tin cậy của hai kỳ còn chồng nhau nhiều → theo dõi thêm, xem trung bình ba tháng.
2. Đúng mẫu số: vết mổ theo ca mổ, thiết bị theo ngày dùng thiết bị (`mat_do_su_co`).
3. Tách theo phòng mổ, khoa, nhóm bệnh. Tăng ở một nơi → nguyên nhân tại chỗ; tăng đều → cách ghi nhận hoặc giám sát vừa thay đổi.
4. Có tín hiệu nguy cơ cho người bệnh thì báo ngay kiểm soát nhiễm khuẩn và trưởng khoa, không chờ phân tích xong.

## 14. Báo cáo sự cố tăng đột ngột

1. Tỷ lệ suýt xảy ra tăng, sự cố có hại không tăng → văn hóa báo cáo tốt lên (`mat_do_su_co`, PT 27).
2. Sự cố có hại tăng → Pareto theo loại (`pareto`), rồi đặt cạnh ca trực và mức phủ (PT 22).

## 15. Người bệnh không quay lại, điểm hài lòng thấp

1. Tỷ lệ quay lại theo chuyên khoa, so với nhu cầu tái khám của chính chuyên khoa đó (PT 30). Khỏi bệnh rồi không quay lại là kết quả tốt.
2. Điểm theo từng điểm chạm (`nps`, PT 29). Chuyên môn cao, thanh toán và chờ thấp → quy trình (PT 03, 12).
3. Kiểm hồ sơ trùng, người bệnh đổi cơ sở trong hệ thống và tỷ lệ phản hồi khảo sát.

## 16. Quảng cáo tốn mà ít người bệnh mới

1. Phễu hỏi, đặt hẹn, đến, người bệnh mới (`pheu`, PT 31). Rơi ở hỏi tới đặt hẹn → tốc độ phản hồi, ngoài giờ; rơi ở đặt hẹn tới đến khám → nhắc hẹn (`khong_den`, PT 02).
2. Chi phí mỗi người bệnh mới theo kênh (`cac`), rồi xem người bệnh của kênh đó sau 6-12 tháng trước khi cắt.
3. Người bệnh cũ bấm quảng cáo để tìm số điện thoại không phải người bệnh mới.

## 17. Tồn kho cao mà vẫn hết hàng

1. Số ngày tồn theo nhóm, tỷ lệ hết hàng (`ton_kho`, PT 33). Trung bình cả kho thường che hai đầu: vật tư giá trị cao tồn lâu, dịch truyền thiếu.
2. Vật tư can thiệp tồn lâu → mỗi bác sĩ giữ một bộ riêng, xem hàng ký gửi. Hết hàng → mức tồn an toàn, tủ trực tại khoa chưa vào báo cáo.

## 18. Cơ sở mới chậm hơn phương án đầu tư

1. Căn theo số quý từ ngày mở cửa, so với lứa trước (`lua_co_so`, PT 35).
2. Loại người bệnh chuyển từ cơ sở cũ để thấy doanh thu tăng thêm thật.
3. Tính lại công suất hòa vốn và dòng tiền năm tới (`hoa_von`, PT 20), trao đổi sớm với ngân hàng nếu lịch trả nợ dựa trên phương án cũ.

## 19. Hai phòng ban báo hai con số

1. Đối chiếu định nghĩa ở `conventions.md` mục 1: lượt khám, mẫu số giường, ngày ghi nhận doanh thu, khoa chỉ định hay khoa thực hiện.
2. Cùng định nghĩa mà vẫn lệch → so số dòng theo mã đợt điều trị giữa viện phí và kế toán, tìm nhóm không khớp.
3. Chốt một bảng định nghĩa có người chịu trách nhiệm, rồi mới sửa báo cáo.
