# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `du_bo` là lệnh của `scripts/electronics_metrics.py`.

Mục lục: 1 Doanh thu tăng, lợi nhuận giảm · 2 Đơn hàng có vẻ yếu đi · 3 Tồn kho tăng · 4 Kho đầy mà dây chuyền vẫn thiếu hàng · 5 Giao trễ nhiều hơn · 6 Sản lượng hoặc OEE giảm · 7 Đã mua thêm máy mà sản lượng không tăng · 8 Tỷ lệ đạt cuối cao mà chi phí sửa vẫn lớn · 9 Lỗi tới khách hàng tăng · 10 Máy kiểm tra báo lỗi quá nhiều hoặc quá ít · 11 Tỷ lệ đạt chip thấp · 12 Chi phí mỗi chip tăng · 13 Sản phẩm mới lên chậm · 14 Giá linh kiện tăng · 15 Có nên bỏ khách biên thấp · 16 Thuế Hoa Kỳ thay đổi · 17 Có lãi mà thiếu tiền · 18 Nghỉ việc, làm thêm giờ tăng · 19 Điện mỗi sản phẩm tăng · 20 Hai phòng ban báo hai con số

## 1. Doanh thu tăng nhưng lợi nhuận giảm

1. Tách thay đổi doanh thu thành lượng, giá, cơ cấu, mã mới (`gia_luong_co_cau`, PT 01).
2. **Giá là nguồn tăng chính** → bỏ phụ phí linh kiện ra. Phần còn lại gần bằng 0 nghĩa là tiền chỉ đi qua doanh nghiệp (PT 32).
3. **Lượng giảm** trong khi doanh thu tăng → sang mục 2, nhu cầu có thể đang yếu.
4. Lượng và giá đều ổn → chi phí chuyển đổi mỗi sản phẩm: thiếu việc làm khấu hao tăng (`gia_thanh`, PT 33, 15), hay chất lượng kém tăng (PT 21).
5. Biên từng khách không đổi mà bình quân giảm → cơ cấu khách (`bien_khach`, PT 34).

## 2. Đơn hàng có vẻ yếu đi

1. Tính tỷ lệ đơn hàng trên doanh thu trượt ba tháng, theo **số lượng** lẫn giá trị (`don_hang_doanh_thu`, PT 02). Giá tăng che mất lượng giảm.
2. Giảm ở mọi khách → chu kỳ ngành; đối chiếu dự báo thị trường ở `vietnam-context.md`. Giảm ở một khách → đơn có thể đang chuyển sang nhà cung cấp khác (PT 03).
3. Trước đó thiếu hàng kéo dài → xem đơn đặt trùng: hủy và dời lịch tăng nhanh khi nguồn cung dễ thở.
4. Dưới 1,0 nhiều kỳ liên tiếp → giảm tốc mua linh kiện có thời gian giao dài trước, tuyển người sau (PT 06, 08).

## 3. Tồn kho tăng

1. Tách ba tầng (`ngay_ton_kho`, PT 07). Tầng nào tạo ra phần lớn mức tăng thì đi vào tầng đó.
2. Tách giá khỏi lượng: giá linh kiện tăng làm giá trị tồn tăng dù số lượng không đổi.
3. **Nguyên vật liệu** → so ba khả năng: khách báo cao (`du_bao`, PT 06), bộ thiếu mã (mục 4), mua dư hoặc mua trước vì lo giá (`ton_du`, PT 09).
4. **Hàng đang làm** → kiểm bằng định luật Little (`hang_dang_lam`, PT 14); lệch với số đếm nghĩa là có lô ngoài hệ thống.
5. **Thành phẩm** → khách dời lịch lấy hàng hay làm trước kế hoạch (PT 10).

## 4. Kho đầy mà dây chuyền vẫn thiếu hàng

1. Tính mức đủ bộ theo thứ tự ưu tiên đơn (`du_bo`, PT 08). Kết quả thường là một, hai mã chặn cả bộ.
2. Mã chặn có linh kiện thay thế đã được duyệt nhưng chưa vào định mức → sửa định mức, không phải mua thêm.
3. Hệ thống báo có mà xưởng không tìm thấy → sai số tồn kho hoặc hao hụt máy gắn chưa cộng. Kiểm kê đúng mã đó.
4. Đổi thứ tự đơn rồi chạy lại: nếu số bộ tăng, đổi kế hoạch rẻ hơn giục hàng.
5. Mã chỉ có một hãng được duyệt → PT 28 (`nguon_linh_kien`) để quyết định duyệt nguồn mới hay tăng tồn dự phòng.

## 5. Tỷ lệ giao đúng hạn giảm

1. Tính cả hai: theo ngày khách yêu cầu và theo **cam kết đầu tiên** (`giao_dung_han`, PT 10).
2. Cam kết cao, yêu cầu thấp → lời hứa chậm hơn nhu cầu: thời gian đáp ứng (PT 14) và công suất (PT 15).
3. Cả hai cùng thấp → tách lý do trễ từng dòng: thiếu bộ (PT 08), dự báo lệch (PT 06), lô bị giữ chất lượng (PT 20), rồi mới tới vận chuyển.
4. Số hai phòng ban khác nhau → kiểm có ai dùng ngày cam kết đã sửa không.

## 6. Sản lượng hoặc OEE giảm

1. Kiểm thời gian chuẩn và số giờ loại khỏi kế hoạch có đổi không. Hai thứ này làm OEE đổi mà dây chuyền không đổi.
2. Tách ba thành phần (`oee`, PT 11). **Sẵn sàng** giảm → tách tiếp hỏng máy (PT 16) với đổi mã (PT 13). **Tốc độ** giảm → dừng ngắn và trạm nghẽn (PT 12). **Chất lượng** giảm → mục 8.
3. Đổi mã nhiều lần hơn chứ mỗi lần không lâu hơn → kế hoạch bị xé nhỏ, thường vì thiếu bộ. Sửa ở PT 08, không phải ở xưởng.
4. Hỏng máy: nhiều lần, mỗi lần ngắn → bảo dưỡng định kỳ; ít lần, mỗi lần dài → chờ phụ tùng, chờ người (`do_tin_cay`).

## 7. Đã mua thêm máy mà sản lượng không tăng

1. Tính sản lượng giờ thực đo của từng trạm (`diem_nghen`, PT 12). Máy mới không nằm ở trạm thấp nhất thì đúng là không tăng.
2. Máy đã ở trạm nghẽn → nghẽn đã chuyển sang trạm kế tiếp, lệnh trên cho biết trạm nào và còn dư bao nhiêu.
3. Mọi trạm đều dư so với nhu cầu → thiếu đơn hàng hoặc thiếu bộ, không thiếu máy (PT 02, 08, 15).
4. Rà lại đề xuất đầu tư: dòng tiền tăng thêm có tính trên sản lượng của trạm nghẽn không (`dau_tu`, PT 36).

## 8. Tỷ lệ đạt cuối cao mà chi phí sửa vẫn lớn

1. Tính tỷ lệ đạt lần đầu từng trạm và suốt chuỗi (`ty_le_dat`, PT 17). Khoảng cách với số cuối là phần bị sửa chữa che đi.
2. Đếm số lần đo của mỗi số sê-ri. Đo lại rồi đạt nhiều → lỗi tiếp xúc của thiết bị đo, chưa chắc lỗi của bo.
3. Lỗi thật → Pareto theo loại lỗi và vị trí (`dpmo`, PT 18). Dồn vào một vị trí → thiết kế hoặc khuôn in; rải đều → thông số quy trình (`cpk`, PT 19).
4. Quy ra tiền (`chi_phi_chat_luong`, PT 21) để so với dự án cải tiến khác.

## 9. Lỗi tới khách hàng tăng

1. Gán lỗi về tháng sản xuất và xem khoảng tin cậy (`dppm`, PT 20). Khoảng còn chứa mức cũ thì có thể chỉ là dao động do ít mẫu.
2. Tìm theo số sê-ri xem lỗi dồn vào máy, ca, lô, nhóm thâm niên nào (`ty_so_rui_ro`). Gấp nhiều lần phần còn lại → điều tra chỗ đó trước.
3. Tách hai câu hỏi: vì sao **tạo ra** lỗi (PT 18, 19, 37) và vì sao **không bắt được** (`luoi_kiem_tra`, PT 22). Chạy bo mẫu có lỗi biết trước để trả lời câu thứ hai trong một ca.
4. Hai nguyên nhân cùng thời điểm (người mới, đổi chương trình máy) → so người mới với người cũ trên **cùng máy, cùng mã hàng** trước khi quy trách nhiệm.
5. Trả về nhưng không tìm thấy lỗi → theo dõi riêng, thống nhất phép đo với khách.

## 10. Máy kiểm tra báo lỗi quá nhiều hoặc quá ít

1. Đặt báo giả cạnh lỗi lọt và độ phủ (`luoi_kiem_tra`, PT 22).
2. Báo giả cao, lọt thấp → ngưỡng quá chặt hoặc thư viện linh kiện sai; người xác nhận mệt sẽ biến báo giả thành lỗi lọt.
3. Báo giả thấp, lọt cao → máy đang bỏ qua vị trí. So độ phủ trước và sau lần sửa chương trình gần nhất.
4. Sau mỗi lần chỉnh ngưỡng, đo lại cả hai số.

## 11. Tỷ lệ đạt chip thấp

1. Tách hai chỗ: trên wafer (PT 23) hay sau đóng gói (PT 24).
2. Trên wafer: so với mức dự tính theo diện tích (`wafer`). Gần dự tính → lỗi ngẫu nhiên, việc dài hạn. Thấp hơn rõ → lỗi hệ thống: xem bản đồ wafer có dồn ở mép hay một góc.
3. Sau đóng gói: đo lại mà đạt nhiều → tiếp xúc đế cắm. Một loại hỏng tăng vọt → khâu tương ứng, ví dụ hở mạch trỏ về nối dây.
4. Lô vượt giới hạn thống kê thì giữ, kể cả khi vẫn qua ngưỡng chung (`lo_chip`).
5. Vừa đổi giới hạn hoặc chương trình kiểm thử → chuỗi so sánh bị đứt, so lại cùng phiên bản.

## 12. Chi phí mỗi chip đạt tăng

1. Tách phần do tỷ lệ đạt và phần do chi phí đầu vào (`chip_dat`, nhóm E). Tỷ lệ đạt chiếm phần lớn → mục 11.
2. Chi phí đầu vào → kiểm thử lâu hơn, máy trống nhiều hơn hay kiểm lại nhiều hơn (`kiem_thu`, PT 25).
3. Trước khi cắt bước kiểm thử: bước đó đã bắt lỗi riêng lần nào chưa, và lỗi lọt sẽ thành bao nhiêu DPPM (PT 20).

## 13. Sản phẩm mới lên chậm

1. So đường thực tế với kế hoạch và với ba dự án trước (`tang_ty_le_dat`, PT 26). Chậm so với kế hoạch nhưng bằng dự án trước → kế hoạch lạc quan.
2. Có đoạn chững nhiều tuần → còn một nguyên nhân lớn chưa xử lý; xếp vấn đề theo số điểm tỷ lệ đạt bị mất.
3. Chậm từ khâu thiết kế → khâu nào chiếm phần lớn mức chậm (`tien_do`, PT 27), do đổi yêu cầu hay do năng lực.

## 14. Giá linh kiện tăng, chênh lệch giá mua bất lợi

1. Tách phần do thị trường và phần do mua hàng (`gia_mua`, PT 32). Mua tăng ít hơn thị trường là kết quả tốt.
2. Phần do mua hàng dương → tách mua gấp, vì nguyên nhân là kế hoạch (PT 06, 08).
3. So chỉ số giá bán với chỉ số chi phí (`khoang_cach_gia`, PT 04). Hai đường tách nhau → hợp đồng thiếu điều khoản điều chỉnh giá.
4. Giá đang quay đầu → tồn mua ở giá cao sẽ thành lỗ; xem PT 09 trước khi mua thêm.

## 15. Có nên bỏ khách hàng biên thấp

1. Trừ chi phí phục vụ riêng (giao gấp, kiểm thêm, đổi kế hoạch) để ra lợi nhuận đóng góp (`bien_khach`, PT 34).
2. **Còn trống việc**: đóng góp dương thì giữ, vì bỏ khách không làm mất chi phí cố định. Tính mức công suất sau khi bỏ so với hòa vốn (`cong_suat`, PT 15).
3. **Kín việc**: xếp theo lợi nhuận mỗi giờ trạm nghẽn; thứ hạng có thể ngược với biên phần trăm.
4. Khách tự cấp linh kiện có biên phần trăm cao giả tạo; so bằng tiền trên giờ máy.
5. Bước đầu thường là thu phí đổi kế hoạch và đàm phán lại giá, chưa phải cắt.

## 16. Thuế Hoa Kỳ thay đổi, khách đòi chia sẻ thuế

1. Tra đúng mã phân loại hàng hóa, tình trạng miễn trừ và mức **đang có hiệu lực** tại ngày hỏi (`vietnam-context.md` mục 2.3, rồi tra lại trên web).
2. Hàng được miễn → không tính vào kịch bản; theo dõi danh mục miễn trừ.
3. Hàng chịu thuế → chạy mức hiện hành và các mức đề xuất (`thue_quan`, PT 31), nêu mức thuế hòa vốn của từng mã.
4. Tỷ lệ chia sẻ là biến đàm phán được; đưa khách bảng biên theo hai, ba tỷ lệ.
5. Muốn dùng ưu đãi của hiệp định thì kiểm hàm lượng khu vực (`xuat_xu`, PT 30); Hoa Kỳ dùng tiêu chí khác.

## 17. Có lãi mà vẫn thiếu tiền

1. Tách mức tăng chu kỳ tiền mặt thành tồn kho, phải thu, phải trả và quy ra vốn phải vay (`chu_ky_tien`, PT 35).
2. **Tồn kho** → mục 3. **Phải thu** → khách nào trả trễ, có dồn doanh thu cuối quý không. **Phải trả giảm** → nhà cung cấp đang siết vì khan hàng.
3. Cả ba cùng xấu → không giao cho một phòng ban được; cần một người chịu trách nhiệm chung.

## 18. Nghỉ việc nhiều, làm thêm giờ tăng

1. Tách theo thâm niên và theo chuyền (`nghi_viec`, PT 37). Dồn ở nhóm dưới ba tháng → tiếp nhận, học việc; dồn ở một chuyền → cách quản lý chuyền đó.
2. Làm thêm nhiều mà năng suất thấp (`nang_suat`, PT 38) → xem nhật ký dừng chuyền: giờ thêm có đang bù cho giờ chờ linh kiện không (PT 08).
3. Tháng cao điểm trùng Tết thì so với cùng kỳ năm trước, không so với tháng liền trước.
4. Kiểm giới hạn giờ ở cấp từng người, không dùng bình quân.

## 19. Điện hoặc nước mỗi sản phẩm tăng

1. Tách điện nền và điện theo sản lượng (`dien_nen`, PT 39).
2. Phần theo sản lượng không đổi → sản lượng giảm làm phần nền chia cho ít sản phẩm hơn. Việc cần làm là gom dây chuyền, giảm chế độ phòng sạch của khu trống, không phải kêu gọi tiết kiệm.
3. Phần nền tăng thật → thời tiết trước, rồi rò khí nén đo vào ngày nghỉ.
4. Cần báo cáo phát thải → phần điện mua ngoài thường là lớn nhất (`phat_thai`, PT 40); ghi rõ hệ số và năm.

## 20. Hai phòng ban báo hai con số cho cùng một chỉ số

1. Đối chiếu ba điểm ở `conventions.md` mục 1: tỷ lệ đạt lần đầu hay sau sửa, mẫu số công suất, ngày cam kết nào.
2. Tiếp theo xem phạm vi: cảnh báo thô hay lỗi đã xác nhận, tháng sản xuất hay tháng nhận khiếu nại, hàng khách gửi có nằm trong tồn kho không.
3. Chốt một định nghĩa có người chịu trách nhiệm, ghi vào từ điển chỉ số trước khi dựng tiếp báo cáo.
