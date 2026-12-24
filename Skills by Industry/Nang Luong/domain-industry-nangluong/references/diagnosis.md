# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `bien_phat_dien` là lệnh của `scripts/energy_metrics.py`. Các ngưỡng là kinh nghiệm phân tích để chọn hướng, không phải chuẩn ngành.

Mục lục: 1 Sản lượng tăng, lợi nhuận phát điện giảm · 2 Lo thiếu điện mùa khô · 3 Dự báo phụ tải hoặc giá liên tục lệch · 4 Nhà máy phát thấp hơn kế hoạch · 5 Chi phí nhiên liệu mỗi kWh tăng · 6 Giá thị trường cao mà doanh thu không tăng · 7 Chi phí mua điện tăng nhanh hơn sản lượng · 8 Tổn thất điện năng tăng · 9 Khách hàng mất điện nhiều · 10 Tiền điện thu chậm · 11 Nhà máy gió, mặt trời phát ít hơn cùng kỳ · 12 Có nên đầu tư pin lưu trữ · 13 Sản lượng mỏ giảm · 14 Chi phí mỗi thùng tăng · 15 Lợi nhuận lọc dầu đổi đột ngột · 16 Xăng dầu lãi lớn mà dòng tiền âm · 17 Cửa hàng xăng dầu lỗ · 18 Hao hụt xăng dầu vượt định mức · 19 Phát thải vượt hạn ngạch · 20 Sự cố an toàn giảm, có tin được không · 21 Hai phòng ban báo hai con số

## 1. Sản lượng tăng nhưng lợi nhuận phát điện giảm

1. Tách thay đổi lợi nhuận gộp thành **sản lượng, giá điện, giá nhiên liệu, suất hao nhiệt** (`bien_phat_dien`, cây nhóm B).
2. Phần giá nhiên liệu lớn nhất → xem điều khoản chuyển giá nhiên liệu trong hợp đồng (PT 10), không quy lỗi cho vận hành.
3. Phần suất hao nhiệt đáng kể → so hai tổ máy dùng cùng loại than, cùng mức tải (PT 08). Chỉ một tổ xấu đi thì nghi thiết bị; cả hai cùng xấu thì nghi nhiên liệu, tải thấp hoặc nước làm mát.
4. Phần giá điện âm → tỷ lệ hợp đồng, giờ phát (PT 10, 12).

## 2. Lo thiếu điện trong mùa khô

1. Tính biên dự phòng **theo vùng, vào giờ cao điểm tối**, bằng công suất khả dụng (`bien_du_phong`). Con số cả nước gần như luôn trông ổn.
2. Tách **thiếu công suất** (vài giờ tối) với **thiếu điện năng** (cả ngày, nhiều tuần) (`du_nguon`). Thiếu công suất → dời phụ tải, pin, sửa chữa xong sớm (PT 04, 22). Thiếu điện năng → tích nước, gom than, nhập khẩu (PT 03, 09).
3. Vùng này thiếu, vùng kia dư → giới hạn truyền tải (PT 17), không phải thiếu nguồn.

## 3. Dự báo phụ tải hoặc giá điện liên tục lệch

1. Xem **độ lệch có dấu** trước MAPE (`sai_so_du_bao`). Lệch cùng một chiều nhiều kỳ là thiếu biến; lệch hai chiều là nhiễu.
2. Tách theo mùa, theo giờ. Lệch dồn vào tháng nóng → biến nhiệt độ trễ (PT 01). Lệch dồn vào đỉnh giá → thiếu mực nước hồ, lịch ngừng máy (PT 11).
3. Đánh giá bằng nhiệt độ **dự báo tại thời điểm lập**. Dùng nhiệt độ thực tế mà sai số giảm mạnh thì lỗi nằm ở dự báo thời tiết, không ở mô hình.
4. Phụ tải giữa trưa thấp hơn dự báo → điện mặt trời tự dùng chưa đo (PT 01, 21).

## 4. Nhà máy phát thấp hơn kế hoạch

1. Chia sản lượng mất thành ba phần: **không sẵn sàng, không được huy động, thiếu nguồn sơ cấp** (`he_so_cong_suat`, PT 06).
2. Không sẵn sàng → Pareto giờ ngừng (`kha_dung`, PT 07). Mã "khác" trên 10% thì sửa cách ghi trước.
3. Không được huy động → vị trí trong thứ tự chi phí, lệnh điều độ, nghẽn lưới (PT 11, 17).
4. Thiếu nước, gió, nắng → do thời tiết, chỉ cải thiện được ở kế hoạch (PT 03). Thiếu khí, than → hợp đồng nhiên liệu (PT 09).

## 5. Chi phí nhiên liệu mỗi kWh tăng

1. Tách thành **giá trên đơn vị nhiệt** và **suất hao nhiệt**. Không so giá mỗi tấn, vì nhiệt trị khác nhau (`nhien_lieu`, `suat_hao_nhiet`).
2. Giá trên đơn vị nhiệt tăng → giá mua, cước, phạt tàu chờ hay nhiệt trị nhận thấp hơn hợp đồng (PT 09).
3. Suất hao nhiệt tăng → hiệu chỉnh theo tải trước. Hết chênh sau hiệu chỉnh thì nguyên nhân là chạy tải thấp, không phải thiết bị (PT 08).
4. Đối chiếu với tồn kho cuối tháng: chênh lớn hơn mức suy giảm đang tìm thì kiểm cân than và lấy mẫu trước.

## 6. Giá thị trường điện cao mà doanh thu không tăng

1. Tính lại doanh thu **theo từng giờ** (`doanh_thu_hop_dong` với đầu vào `gio`). Chênh so với cách nhân bình quân tháng cho biết nhà máy phát lệch giờ giá cao bao nhiêu.
2. Có giờ sản lượng đo đếm thấp hơn sản lượng hợp đồng → đang phải mua bù ở giá cao (PT 07, 10).
3. Phần lớn sản lượng đã có hợp đồng → doanh thu ít đổi là đúng thiết kế; câu hỏi là phần hở có hợp lý không (PT 12).
4. Thủy điện: giá cao thường đi cùng thiếu nước, sản lượng giảm ăn hết phần giá.

## 7. Chi phí mua điện tăng nhanh hơn sản lượng

1. Tách **cơ cấu nguồn** với **giá từng nguồn** (`co_cau_nguon`, PT 05). Thủy điện giảm làm chi phí bình quân tăng dù không nguồn nào tăng giá.
2. Phần còn lại là giá → giá nhiên liệu, tỷ giá, tỷ trọng mua theo thị trường (PT 11, 12).
3. Kiểm tra tổn thất: mua nhiều hơn mà bán không tương ứng (PT 15).

## 8. Tổn thất điện năng tăng

1. Kiểm **lệch ngày ghi chỉ số** giữa đầu nguồn và khách hàng. Tháng này cao, tháng sau thấp bù lại là tổn thất ảo.
2. Có trạm tổn thất âm cạnh trạm tổn thất cao → khách hàng gán sai trạm (`ton_that`, PT 15).
3. Tính tổn thất kỹ thuật theo dòng tải. Tăng cùng phụ tải, dồn vào giờ cao điểm → kỹ thuật, xem mang tải (PT 17). Không đổi theo tải, dồn vào vài trạm → phi kỹ thuật (PT 18).
4. Tỷ trọng khách hàng 110 kV giảm cũng làm tỷ lệ chung tăng: tính lại theo cấp điện áp.

## 9. Khách hàng mất điện nhiều, SAIDI tăng

1. Tách SAIDI thành **số lần × thời gian mỗi lần** (`mat_dien`). Số lần tăng → phòng ngừa (hành lang, thiết bị). Thời gian mỗi lần tăng → khôi phục (phân đoạn, đội sửa chữa).
2. Tách theo nguyên nhân, tổng phải khớp. Cắt theo kế hoạch lớn nhất → gộp công tác (PT 16).
3. Kiểm tra quy tắc loại trừ sự kiện lớn có đổi giữa hai kỳ không.
4. Bình quân tốt mà vẫn nhiều phàn nàn → đếm khách hàng mất điện trên 5 lần mỗi năm.

## 10. Tiền điện thu chậm

1. Quy ra trên mỗi kWh nhận để so với tổn thất và giá bán (`thuc_thu_moi_kwh`). Thường lớn hơn người ta nghĩ.
2. Tách theo nhóm và tuổi nợ (`cong_no`). Khối cơ quan → lịch ngân sách, ít mất vốn. Thương mại, doanh nghiệp giảm mạnh sản lượng → rủi ro mất thật, cần bảo lãnh (PT 19).
3. Nợ dồn vào vài khách hàng → xử lý từng hồ sơ, không gửi nhắc nợ hàng loạt.

## 11. Nhà máy gió, mặt trời phát ít hơn cùng kỳ

1. So **khả phát** trước. Khả phát giảm → thời tiết. Khả phát tăng mà thực phát giảm → cắt giảm hoặc thiết bị.
2. Tách phần trong giờ có lệnh giới hạn và ngoài giờ có lệnh (`cat_giam`, PT 20). Trong giờ có lệnh → lưới, thừa nguồn (PT 17). Ngoài giờ có lệnh → biến tần, tuabin, tấm pin bẩn.
3. Thực phát vượt khả phát → cảm biến sai, sửa trước khi đòi quyền lợi.

## 12. Có nên đầu tư pin lưu trữ không

1. Tính dòng tiền theo từng nguồn thu, rồi giảm nửa từng nguồn (`pin_luu_tru`). Nguồn nào giảm nửa mà thời gian hoàn vốn vượt tuổi thọ cam kết thì nguồn đó cần hợp đồng dài hạn (PT 22).
2. Kiểm tra cộng trùng: cùng một MWh không vừa giữ cho dịch vụ phụ trợ vừa bán giờ cao.
3. Kiểm tra tổn thất sạc xả chỉ trừ một lần, dung lượng giảm dần, chi phí thay module.
4. So với phương án khác giải cùng vấn đề: nâng tải đường dây (PT 17), dời phụ tải (PT 04).

## 13. Sản lượng mỏ giảm

1. Loại ngày ngừng giếng, rồi so với đường suy giảm tự nhiên (`suy_giam`, PT 25). Nằm trên đường → bình thường theo tuổi mỏ. Nằm dưới đường → có vấn đề vận hành.
2. Tổng chất lỏng giữ nguyên mà dầu giảm → nước tăng. Cả hai cùng giảm → áp suất vỉa hoặc thiết bị nâng.
3. Tách giếng mới khỏi giếng cũ. Tổng đứng yên nhờ giếng mới có thể che giếng cũ đang giảm nhanh.

## 14. Chi phí mỗi thùng tăng

1. Tách phần do **sản lượng giảm** và phần **chi phí tăng thật** (`chi_phi_moi_thung`, PT 26). Phần đầu xử lý bằng sản lượng, phần sau bằng hợp đồng và bảo dưỡng.
2. Một quý tăng vọt → bảo dưỡng lớn theo chu kỳ, dùng bình quân 12 tháng.
3. So với giá hòa vốn ở kịch bản giá dầu thấp để biết mỏ còn biên không (PT 27).

## 15. Lợi nhuận lọc dầu tăng hoặc giảm đột ngột

1. Tính biên **có và không có tồn kho** (`bien_loc_dau`, PT 28). Hai đường đi ngược chiều → thay đổi đến từ giá, không từ vận hành.
2. Biên không gồm tồn kho đổi → crack spread hay cơ cấu sản phẩm. Crack spread đổi ở mọi nhà máy cùng lúc; cơ cấu là chuyện riêng (`co_cau_san_pham`, PT 29).
3. Công suất vượt 100% → kiểm tra có gồm gia công ngoài và quy đổi theo loại dầu thô không.

## 16. Doanh nghiệp xăng dầu lãi lớn mà dòng tiền kinh doanh âm

1. Tách thay đổi tồn kho thành **giá** và **lượng**. Vốn tăng thêm do giá = lượng giữ nguyên × mức tăng giá (`ton_kho_gia`, PT 30).
2. Phần giá lớn → bình thường khi giá tăng, nhưng sẽ đảo thành lỗ khi giá giảm. Tính ngay mức mất nếu giá giảm 20%.
3. Phần lượng lớn → so với mức dự trữ bắt buộc; phần vượt là quyết định kinh doanh.
4. Kiểm tra phải thu và nợ ngắn hạn tăng cùng lúc.

## 17. Cửa hàng xăng dầu lỗ

1. So sản lượng với điểm hòa vốn của chính cửa hàng (`cua_hang`, PT 31). Dưới hòa vốn → sản lượng. Trên hòa vốn mà vẫn lỗ → biên mỗi lít hoặc chi phí (`loi_nhuan_moi_lit`, PT 33).
2. Sản lượng thấp → so với tiềm năng theo lưu lượng xe, đối thủ. Dưới tiềm năng là vận hành; bằng tiềm năng là vị trí.
3. Loại cửa hàng mới và cửa hàng phục vụ vùng xa trước khi đề xuất đóng.
4. Tách lãi, lỗ tồn kho khỏi biên trước khi so hai kỳ.

## 18. Hao hụt xăng dầu vượt định mức

1. Quy mọi số về 15°C. Còn vượt mới tính tiếp (`hao_hut`, PT 32).
2. Tách theo khâu, vì định mức riêng từng khâu. Rồi tách theo xe bồn, ca, bồn.
3. Dồn vào vài xe, vài ca → giao nhận, con người. Trải đều → thiết bị đo, kiểm định. Tăng dần đều ở một bồn → rò rỉ, xử lý ngay vì liên quan an toàn.
4. Một khâu thừa hàng, khâu kế thiếu → sai số đo ở điểm bàn giao.

## 19. Phát thải vượt hạn ngạch

1. Tách **sản lượng** và **cường độ** (`phat_thai`, PT 34). Sản lượng tăng → huy động nhiều hơn, bài toán hạn ngạch. Cường độ tăng → suất hao nhiệt, loại than (PT 08).
2. Kiểm tra hệ số phát thải đang dùng có đổi giữa hai kỳ không.
3. Tính theo cơ sở. Cơ sở khác trong tập đoàn còn dư không tự bù.

## 20. Sự cố an toàn giảm, có tin được không

1. Đặt cạnh số tình huống suýt xảy ra (`an_toan`, PT 35). Suýt xảy ra tăng hoặc giữ nguyên → đáng tin. Cùng giảm mạnh → nghi ghi nhận thiếu.
2. Kiểm tra giờ công và sự cố của nhà thầu có đủ không.
3. Số sự cố ít thì một, hai vụ đã làm tỷ lệ đổi mạnh: dùng lũy kế 12 tháng, không kết luận theo tháng.
4. Tỷ lệ thấp không nói gì về cháy nổ, tràn dầu; xem riêng kiểm định quá hạn, thiết bị an toàn bị vô hiệu.

## 21. Hai phòng ban báo hai con số cho cùng một chỉ số

1. So **điểm đo** (đầu cực, điểm giao nhận, công tơ), **kỳ** (ngày ghi chỉ số, ngày kế toán), **phạm vi** (gồm công ty con, gồm nhà thầu, gồm gia công) theo đúng thứ tự này.
2. Chênh lệch gần như cố định qua các tháng → khác định nghĩa. Chênh lệch nhảy qua lại → khác kỳ chốt.
3. Ghi lại phép cầu nối từ số này sang số kia một lần, rồi chốt một định nghĩa cho báo cáo chung (`conventions.md` mục 1).
