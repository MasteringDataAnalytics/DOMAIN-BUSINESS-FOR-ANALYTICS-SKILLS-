# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `gia_luong_co_cau` là lệnh của `scripts/logistics_metrics.py`.

Mục lục: 1 Doanh thu tăng, lợi nhuận giảm · 2 Chi phí mỗi km tăng dù giá dầu giảm · 3 Tổng chi phí vận tải tăng · 4 Khách phàn nàn giao trễ, báo cáo vẫn đẹp · 5 Xe chờ lâu ở kho, cảng · 6 Nhà vận tải rẻ mà chi phí vẫn cao · 7 Giao chặng cuối thất bại, hoàn nhiều · 8 Đơn tồn đọng mùa khuyến mại · 9 Kho đầy hoặc trống · 10 Chi phí kho mỗi pallet tăng · 11 Phụ phí tăng · 12 Xe nằm bãi, thiếu lái · 13 Hàng kẹt ở hải quan · 14 Hàng lạnh bị từ chối · 15 Cảng tăng sản lượng mà lợi nhuận giảm · 16 Tàu chờ cầu lâu · 17 Phần mềm mới không thấy hiệu quả · 18 Muốn chuyển sang đường biển, đường sắt · 19 Một điểm trong mạng lưới bị gián đoạn · 20 Hai phòng ban báo hai con số

## 1. Doanh thu tăng nhưng lợi nhuận giảm

1. Tách doanh thu thành **giá, sản lượng, cơ cấu** theo khách hàng hoặc tuyến (`gia_luong_co_cau`), rồi chạy lại trên biên đóng góp.
2. Phần cơ cấu âm → khách, tuyến, loại hàng biên thấp tăng tỷ trọng (PT 21, 45). Phần giá âm → giảm giá khi gia hạn, hoặc giá sàn thị trường giảm (PT 19, 21).
3. Cả hai gần bằng 0 → chi phí trực tiếp. Tách nhiên liệu trước: tính **tỷ lệ thu hồi nhiên liệu từ khách** (`bien_hop_dong`). Dưới 100% khi giá dầu tăng là do điều khoản hợp đồng, không phải do vận hành.
4. Nhiên liệu đã thu hồi đủ → km rỗng (PT 10), thuê ngoài (PT 02), phụ phí không đòi được (PT 39).

## 2. Chi phí mỗi km tăng dù giá dầu giảm

1. Kiểm tra mẫu số: mỗi km chạy hay **mỗi km có hàng**. Km rỗng tăng làm chi phí mỗi km có hàng tăng trong khi chi phí mỗi km chạy đứng yên (`km_rong`).
2. Km rỗng tăng → xem theo chiều. Lệch một chiều cố định là bài toán tìm hàng chiều về (PT 06, 10); rải đều các chiều là bài toán nối chuyến (PT 40).
3. Km rỗng giữ nguyên → phí đường, lương và phụ cấp lái xe, bảo dưỡng. Cước nhà xe có thể không giảm theo khi dầu giảm, nên kiểm tra công thức điều chỉnh hai chiều (PT 02, 21).

## 3. Tổng chi phí vận tải tăng mà sản lượng không đổi

1. Tách ba nhánh có ba chủ khác nhau (cây nhóm H): cước chính, phụ phí ròng, sai lệch hóa đơn.
2. Cước chính tăng → tách tiếp cơ cấu phương thức (`phuong_thuc`, PT 37), km rỗng (PT 40), đơn giá nhà vận tải (PT 02).
3. Phụ phí tăng → mục 11. Sai lệch tăng → đối chiếu ngày hiệu lực bảng giá trước tiên (`hoa_don_cuoc`, PT 38).

## 4. Khách phàn nàn giao trễ nhưng báo cáo vẫn trên 95%

1. Tính đúng hạn hai lần: theo **giờ hẹn đầu tiên** và theo giờ hẹn đã dời (`dung_han`). Hai số cách nhau xa thì vấn đề là định nghĩa và việc dời lịch.
2. Hai số gần nhau → xem khung giờ: khách đòi ±15 phút còn báo cáo tính "trong ngày" (PT 28).
3. Vẫn khớp → tách theo khách và tuyến. Bình quân cao che một khách lớn bị trễ liên tục.
4. Trễ thật → lấy thời gian chờ tại kho gửi, kho nhận ra khỏi phần của nhà vận tải trước khi quy lỗi (PT 02, 11, 17).

## 5. Xe chờ lâu ở kho hoặc cảng

1. Tách thời gian theo bước (`thoi_gian_buoc`): ngoài cổng, qua cổng, chờ, xếp dỡ, ra cổng. So **giờ cao điểm với giờ thường**.
2. Chỉ phần chờ tăng, phần xếp dỡ giữ nguyên → xe đến dồn cục. Đặt lịch, dàn giờ (PT 11, 43); thêm cửa, thêm cẩu gần như vô ích.
3. Phần xếp dỡ tăng → loại hàng, tổ làm việc, thiết bị (PT 11, 12). Tại cảng, mật độ bãi trên 80% kéo theo đảo container (PT 43).
4. Sản lượng đều và mặt bằng khách đủ rộng → cân nhắc để lại rơ moóc (PT 04).

## 6. Nhà vận tải giá thấp nhất nhưng chi phí không giảm

1. Cộng đủ tiền phạt trễ, hư hỏng, chi phí thay xe khi bị bỏ chuyến (`nha_van_tai`). So trên cùng tuyến, cùng loại xe.
2. Tỷ lệ nhận chuyến thấp → giá trong hợp đồng không phải giá đang trả; phần bị từ chối đang mua ngoài với giá gấp (PT 02, 19).
3. Tỷ lệ nhận chuyến cao, chi phí vẫn cao → phụ phí và sai hóa đơn của riêng nhà vận tải đó (PT 38, 39).

## 7. Giao chặng cuối thất bại nhiều, tỷ lệ hoàn cao

1. Tách **không thành công ở lần đầu** với **hoàn về** (`chang_cuoi`). Lần đầu thấp mà hoàn thấp là vấn đề liên lạc và hẹn giờ; cả hai cùng xấu là vấn đề đơn hàng, địa chỉ hoặc người bán.
2. Xếp lý do thất bại theo Pareto (`pareto`). Lý do ghi trên ứng dụng phải đối chiếu tọa độ lúc bấm.
3. Dồn vào vài người bán hoặc mã hàng → làm việc với người bán (PT 25). Dồn vào vài khu vực → tuyến phát, tần suất giao (PT 03).

## 8. Đơn tồn đọng sau đợt khuyến mại

1. Mô phỏng tồn đọng theo ngày (`ton_dong`) với năng lực của **khâu chậm nhất**, không cộng năng lực các khâu.
2. Thử dời cùng số giờ công lên sớm một ngày. Đỉnh giảm mạnh → lỗi ở kế hoạch nhân sự, không ở tổng năng lực (PT 26).
3. Tồn đọng không hết sau 3-4 ngày → năng lực nền thấp hơn đơn ngày thường; đó là vấn đề cấu trúc.
4. Xử lý kịp mà vẫn hủy đơn → tồn kho giữa các kênh lệch nhau.

## 9. Kho quá đầy hoặc quá trống

1. Tính theo năng lực **khai thác được**, xem cả bình quân lẫn ngày cao nhất (`cong_suat`). Bình quân cả mạng lưới gần như luôn trông ổn.
2. Một kho kín, một kho trống → bài toán vị trí và cân lại hàng (PT 01). Tất cả cùng kín → thêm năng lực hoặc gộp khách lệch mùa (`gop_dinh`, PT 27).
3. Kín về vị trí nhưng dòng hàng chậm → hàng nằm lâu, luồng trung chuyển bị dùng như kho (PT 13).

## 10. Chi phí kho mỗi pallet tăng

1. Tách tử số và mẫu số: tổng chi phí tăng hay số pallet giảm. Cả hai cùng xấu thường có chung một nguyên nhân ở cửa kho (PT 11).
2. Tăng ca dồn vào một ca → xem giờ xe đến của ca trước đó. Tăng đều các ca → năng suất lấy hàng (PT 12) hoặc cơ cấu đơn nhỏ lẻ hơn (PT 26).
3. Vật tư, pallet tăng → thất thoát pallet (PT 15), làm lại ở khâu đóng gói (PT 14).

## 11. Phụ phí, lưu container, lưu bãi tăng

1. Gắn từng khoản với container và **bên chịu trách nhiệm**. Khoản không gắn được là phần mất chắc chắn.
2. Tính số ngày vượt miễn phí của lưu bãi và lưu container **riêng** (`phu_phi`). Lưu bãi dài → chứng từ, hải quan (PT 29) hoặc thiếu xe lấy hàng. Lưu container dài → khách rút hàng chậm, trả vỏ chậm.
3. Phí tăng mà số ngày không tăng → đơn giá hoặc loại phí mới của hãng tàu; đối chiếu hợp đồng (PT 38, 09).
4. Tỷ lệ thu lại thấp ở khoản nào → thiếu bằng chứng cho khoản đó, thường là chờ giờ xe (PT 39).

## 12. Xe nằm bãi, không đủ chuyến

1. Đếm **xe có tổ lái sẵn sàng**, không đếm xe đứng tên. Phần thiếu do thiếu lái hay do thiếu hàng.
2. Thiếu lái → tỷ lệ nghỉ theo thâm niên (`nghi_viec`). Cao ở nhóm dưới 6 tháng là cách giao tuyến và kèm cặp; cao đều là thu nhập, thời gian xa nhà (PT 36).
3. Đủ lái mà ít chuyến → giờ chờ ăn vào giờ lái cho phép (PT 11, 43). Giảm một giờ chờ mỗi chuyến có thể thay cho tuyển thêm người.

## 13. Hàng kẹt ở hải quan, luồng vàng và đỏ tăng

1. So trong **cùng nhóm hàng, cùng loại hình**. Tỷ lệ chung tăng có thể chỉ vì nhận thêm hàng phải kiểm tra chuyên ngành.
2. Cùng nhóm hàng vẫn tăng → tỷ lệ tờ khai phải sửa, theo người khai và theo khách (PT 29).
3. Tách thời gian chờ của cơ quan hải quan với thời gian doanh nghiệp bổ sung hồ sơ. Chỉ phần sau là tự cải thiện được.
4. Quy ra tiền: số lô × xác suất vướng × thiệt hại mỗi lần (cây nhóm F).

## 14. Hàng lạnh bị từ chối

1. Đặt đường nhiệt độ cạnh nhật ký mở cửa. Nhiệt độ tăng đúng lúc dỡ hàng → thứ tự xếp và thời gian mở cửa; tăng khi xe chạy → máy lạnh (PT 30).
2. Nhiệt độ trên giấy đạt mà hàng vẫn hỏng → vị trí cảm biến, hoặc hàng đã ấm từ trước khi lên xe.
3. Đoạn mất dữ liệu tính là chưa đạt khi trả lời khách.

## 15. Cảng tăng sản lượng mà lợi nhuận giảm

1. Tách doanh thu mỗi TEU thành **cơ cấu** và **giá** (`co_cau_teu`). Xem trước tiên tỷ trọng trung chuyển và nội địa, vì hai loại này có giá thấp hơn hẳn (PT 45).
2. Kiểm tra tỷ trọng container 40 feet: giá theo container nhưng sản lượng theo TEU, nên tỷ trọng này tăng làm doanh thu mỗi TEU giảm.
3. Cầu bến còn trống thì hàng giá thấp vẫn đáng nhận; đã vượt ngưỡng thì so **lợi nhuận mỗi giờ cầu bến** (PT 41, 45).
4. Tách lãi từ liên doanh, chuyển nhượng, bán tàu trước khi kết luận về khai thác.

## 16. Tàu chờ cầu lâu

1. Tính tỷ lệ chiếm dụng theo **mét cầu × giờ** (`cau_ben`). Cao → thiếu cầu hoặc tàu nằm lâu.
2. Tách thời gian ở cảng (`nang_suat_cau`): giờ không làm hàng lớn → chờ đầu, chờ cuối, giấy tờ, thường rẻ hơn tăng năng suất cẩu (PT 42).
3. Chiếm dụng bình quân thấp mà vẫn chờ → tàu trễ lịch dồn cục, xem phân bố giờ tàu tới (PT 41).
4. Cẩu bờ nhanh mà tàu vẫn lâu → bãi và cổng là khâu chậm nhất (PT 43).

## 17. Phần mềm quản lý vận tải hoặc công nghệ mới không thấy hiệu quả

1. Đo **tỷ lệ chuyến lập kế hoạch trên hệ thống** trước. Dưới 70% thì lợi ích chưa thể xuất hiện, dù phần mềm tốt (PT 20).
2. Tỷ lệ dùng cao → so nhóm tuyến đã triển khai với nhóm chưa (`doi_chung`), chi phí mỗi km có hàng, cùng giá dầu.
3. Còn trong hai quý đầu → so với đường hoàn vốn dự kiến (`hoan_von`), đừng kết luận sớm.
4. Lợi ích là giờ công → có giảm tăng ca hoặc nhận thêm việc không; nếu không thì chưa thành tiền.

## 18. Có nên chuyển hàng sang đường biển, đường sắt, sà lan

1. Lọc theo **số ngày dư trước hạn giao** trước khi so giá. Hàng không có dư thời gian thì loại khỏi bài toán.
2. So tổng chi phí **cửa tới cửa** cộng chi phí vốn hàng trên đường và tồn kho đệm (`phuong_thuc`, PT 37, 05).
3. Tính độ ổn định: phân vị 90 chia trung vị (`do_on_dinh`). Rẻ mà thất thường thì phải cộng chi phí lỡ tàu, lỡ hẹn.
4. Với container xuất, chia theo số giờ dư trước giờ cắt máng rồi gán phương án cho từng nhóm (PT 05).

## 19. Bão, tắc cảng, tàu bỏ chuyến, cháy kho

1. Tính khoảng cách chống chịu = thời gian khôi phục − thời gian khách chịu được (`chong_chiu`). Dương mới cần phương án dự phòng ngay.
2. Xếp theo tổn thất kỳ vọng **và** theo mức mất nếu xảy ra; rủi ro được nhắc nhiều nhất chưa chắc đáng lo nhất (PT 34).
3. Sau sự cố, tách phần hụt do gián đoạn với phần hụt vốn có (thiếu lái, thiếu hàng) trước khi quy hết cho bão.

## 20. Điều vận, kho, kế toán báo ba con số khác nhau

1. Đối chiếu theo thứ tự hay lệch nhất: giờ hẹn dùng để tính, thời điểm ghi nhận (ngày chạy, ngày giao, ngày hóa đơn), container hay TEU, chuyến thuê ngoài có tính không, phụ phí nằm ở đâu.
2. Lấy một tuyến, một tuần, dò từng chuyến theo mã. Một mẫu nhỏ khớp hoàn toàn đáng tin hơn so tổng cả tháng.
3. Chốt định nghĩa ở `conventions.md` mục 1 rồi mới tính lại.
