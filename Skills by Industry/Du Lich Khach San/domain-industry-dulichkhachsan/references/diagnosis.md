# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `tach_revpar` là lệnh của `scripts/hotel_metrics.py`.

Mục lục: 1 Phòng đầy mà lợi nhuận không tăng · 2 RevPAR giảm · 3 Doanh thu phòng giữ nguyên mà tiền giữ lại giảm · 4 Kín phòng nhưng giá không nhích · 5 Nhịp đặt phòng chậm · 6 Khách xem nhiều, đặt ít · 7 Hủy phòng tăng · 8 Có nên nhận đoàn này · 9 Điểm đánh giá giảm · 10 Khách chờ nhận phòng lâu · 11 Doanh thu ẩm thực tăng mà lãi giảm · 12 Một nhà hàng lỗ · 13 GOP giảm dù doanh thu tăng · 14 Dịch vụ bổ sung không lên · 15 Sự kiện đông mà lãi mỏng · 16 Spa hoặc xe đưa đón lỗ · 17 Tour bán được mà không có lãi · 18 Khách tới điểm đến tăng mà khách sạn không hưởng · 19 Chương trình chạy xong không biết có hiệu quả không · 20 Hai phòng ban báo hai con số

## 1. Phòng đầy, doanh thu tăng nhưng lợi nhuận không tăng

1. Tách RevPAR thành công suất và giá (`tach_revpar`). **Tăng chủ yếu nhờ công suất** → mỗi phòng thêm kéo theo dọn phòng, giặt là, bữa sáng, nên lợi nhuận tăng ít hơn doanh thu (PT 02).
2. Tính RevPAR sau chi phí kênh (`revpar_rong`). Giảm trong khi RevPAR giữ → mục 3.
3. RevPAR ròng vẫn tăng → lấy tổng tiền ròng tăng thêm chia cho số đêm phòng tăng thêm, so với chi phí biến đổi mỗi đêm phòng (dọn phòng, giặt là, bữa sáng, vật tư). **Thấp hơn hoặc xấp xỉ** → đang mua công suất bằng giá, càng đầy càng không thêm lãi. **Cao hơn rõ** mà GOP vẫn không tăng → chi phí bộ phận, sang mục 13.
4. GOP tăng mà chủ sở hữu không thấy tiền → phí quản lý, phí thương hiệu, khoản sau GOP (PT 26, cây nhóm F).

## 2. RevPAR giảm so với cùng kỳ

1. Loại lệch lịch trước: số thứ Bảy trong tháng, Tết rơi vào tháng 1 hay tháng 2, phòng đóng để sửa. Nhiều ca "giảm" biến mất ở bước này.
2. Tách công suất với giá (`tach_revpar`) và so nhóm cạnh tranh (`so_nhom_canh_tranh`).
3. **RGI giữ quanh mức cũ** → cả thị trường giảm: xem số ghế bay, nguồn khách (PT 34), nguồn cung mới.
4. **RGI giảm, ARI trên 100, MPI dưới 100** → giá cao hơn nhóm mà mất khách: PT 01, 06. **ARI giảm, MPI giữ** → đang giảm giá không cần thiết: PT 01, 03.
5. RGI giảm mà cả thị trường ổn, nhóm khách từ 4 người teo lại → căn hộ, homestay (PT 25).

## 3. Doanh thu phòng giữ nguyên mà tiền giữ lại giảm

1. `revpar_rong` cho hai kỳ, đọc riêng phần do **tỷ trọng kênh** và phần do **mức hoa hồng**.
2. Do tỷ trọng → khách chuyển sang OTA. Kiểm tra website có đắt hơn OTA không, bỏ dở ở bước nào (PT 07, `pheu`).
3. Do mức hoa hồng → chương trình ưu đãi hiển thị, giảm giá thành viên của kênh cộng dồn. Lấy hóa đơn thực trả của kênh, không lấy mức trong hợp đồng (PT 03).
4. Kênh ổn → gói trọn gói đang bù giá cho vé bay, bữa ăn (PT 12, `goi`).

## 4. Đêm kín phòng nhưng giá không cao hơn đêm vắng

1. `cong_suat_gia`, đọc hai dòng `kin_ma_gia_*`.
2. Phòng kín từ sớm (trên 14 ngày trước) → giá mở bán thấp; kín sát ngày → nhu cầu đến muộn, giá có thể đã hợp lý (PT 06).
3. Trùng sự kiện, nhóm cạnh tranh tăng giá mạnh hơn → lịch sự kiện chưa vào quy trình giá (PT 13, `su_kien_gia`).
4. Kín vì đoàn giữ phòng giá thấp → PT 04, mục 8.

## 5. Số phòng đã đặt cho các tháng tới chậm hơn năm trước

1. Có ảnh chụp số phòng đã đặt cùng mốc năm trước không? Không có thì không kết luận được, bắt đầu lưu từ hôm nay.
2. `nhip_dat` để tìm **mốc bắt đầu tụt**. Tụt từ rất sớm (trên 60 ngày) → thị trường xa, đoàn. Tụt quanh mốc khách mua vé bay → số ghế, giá vé (PT 34). Tụt trong 14 ngày cuối → giá so với nhóm cạnh tranh, khách nội địa.
3. Lượng đặt mới bình thường nhưng tồn đặt giảm → do hủy, mục 7.
4. Tách đoàn khỏi khách lẻ trước khi hành động.

## 6. Website nhiều người xem, ít người đặt

1. `pheu`: bước nào đi tiếp thấp nhất.
2. Rơi ở **tìm phòng sang chọn phòng** → giá cao hơn OTA, hết hạng phòng, ảnh phòng. Đo tỷ lệ tìm không có phòng (PT 07).
3. Rơi ở **điền thông tin sang đặt** → phí hiện muộn, phương thức thanh toán, biểu mẫu dài trên điện thoại.
4. Mọi bước giống trước mà chuyển đổi chung giảm → cơ cấu nguồn truy cập đổi, thường do chiến dịch kéo khách chưa có ý định đặt (PT 24).

## 7. Tỷ lệ hủy tăng

1. Tách theo kênh và theo thời gian đặt trước (PT 03, 06). **Một kênh tăng** → chính sách hủy miễn phí hoặc chương trình khuyến mại của kênh đó. **Đặt xa tăng ở mọi kênh** → khách giữ chỗ nhiều nơi.
2. Khách hủy rồi đặt lại giá thấp hơn → giá đang giảm dần sát ngày, khách học được điều đó.
3. Hủy theo cụm cùng ngày, cùng thị trường → hủy chuyến bay, thời tiết (PT 34).

## 8. Có nên nhận đoàn này

1. `doan`: cần số phòng khách lẻ **thật sự** phải từ chối, lấy từ dự báo đêm đó, không lấy bằng số phòng đoàn.
2. Giá trị ròng dương nhưng mỏng → xem `phong_le_tu_choi_hoa_von_moi_dem`; dự báo lệch vài phòng là đổi kết luận thì đàm phán ngày hoặc giá.
3. Tính theo **tổng chi tiêu**, gồm tiệc, phòng họp, đồ uống (PT 04, 15, 30). Đoàn giá phòng thấp nhất chưa chắc là đoàn tệ nhất.
4. Kiểm tra lịch sử đoàn dùng bao nhiêu phần trăm số phòng đã giữ.

## 9. Điểm đánh giá giảm

1. Đủ số bài chưa? Ít bài thì dùng bình quân trượt ba tháng; đừng gộp các nền tảng khác thang đo.
2. Cơ cấu khách hoặc giá có đổi không? **Có** → kỳ vọng đổi trong khi chất lượng giữ nguyên (PT 15, 01).
3. **Không** → `pareto` chủ đề phàn nàn, tìm ngày bắt đầu tăng và việc gì thay đổi đúng lúc đó: quy trình lễ tân, nhà thầu giặt là, công nghệ phòng (PT 14, 16, 17).
4. Thử sửa ở một ca hoặc một tầng trước, đo bằng `doi_chung`.

## 10. Khách chờ nhận phòng lâu

1. So giờ khách trả, giờ bắt đầu dọn, giờ phòng sẵn sàng. Chậm ở **trước khi dọn** → thông tin trả phòng tới buồng phòng muộn, trả phòng muộn miễn phí quá nhiều (PT 18). Chậm ở **lúc dọn** → phút mỗi phòng, số ca (`buong_phong`, PT 17).
2. Phòng đã sạch mà khách vẫn chờ → khâu kiểm phòng hoặc thủ tục tại quầy.
3. Chỉ dồn vào ngày đoàn đến → thứ tự ưu tiên dọn, không phải thiếu người.

## 11. Doanh thu ẩm thực tăng mà lợi nhuận giảm

1. Tách mức giảm thành nguyên liệu và nhân công, tính bằng tiền (cây nhóm D).
2. `chi_phi_thuc_pham` có `theo_dinh_luong`. **Vượt định lượng** → bày thừa, hao hụt, thất thoát, suất nhân viên chưa trừ. **Không vượt** → giá nguyên liệu tăng hoặc khách chuyển sang món góp thấp (`thuc_don`, PT 19).
3. Nhân công tăng → so giờ công với số khách theo khung giờ (PT 20, 22).
4. Bữa sáng trong giá phòng ghi nội bộ thế nào? Đổi mức phân bổ là đổi lãi lỗ nhà hàng mà không có gì xảy ra ngoài thực tế.

## 12. Một nhà hàng, điểm bán bị lỗ

1. `diem_ban`. **Chi tiêu mỗi khách cao, lấp đầy ghế thấp** → thiếu khách: mở cho khách ngoài, đưa vào gói; không giảm giá.
2. **Đông khách, nguyên liệu vượt mục tiêu** → định lượng, bày thừa (PT 19).
3. Lỗ ở vài khung giờ → `an_tai_phong` theo khung, xem giờ mở cửa.
4. Có mục tiêu hình ảnh hoặc kéo khách ở lại → tính phần lan tỏa cần chứng minh (`hoan_von`, PT 23).

## 13. Doanh thu tăng nhưng GOP hoặc GOPPAR giảm

1. `goppar` để tách phần do doanh thu và phần do biên.
2. So từng bộ phận với kỳ trước và với chuẩn, **quy ra tiền** (`so_chuan`, PT 27).
3. Chi phí tăng theo số phòng bán → năng suất (PT 17). Tăng không theo số phòng → năng lượng, hành chính, bảo trì.
4. Kiểm tra ánh xạ tài khoản có đổi giữa hai kỳ không, và phí quản lý có bị ghi nhầm lên trên GOP không.

## 14. Doanh thu bổ sung mỗi đêm phòng không lên

1. Tách tỷ lệ khách mua và giá trị mỗi lần mua. Tỷ lệ tăng mà giá trị giảm → đang bán bằng khuyến mại (PT 08).
2. Tỷ lệ thấp → khách không biết hay thấy đắt hơn bên ngoài? Hai nguyên nhân cần hai hành động khác nhau, hỏi lúc trả phòng.
3. Doanh thu giữ mà lợi nhuận bổ sung giảm → tiện nghi, quà tặng (PT 09, 10). Khoản đang cho miễn phí → `tra_muon`.

## 15. Hội nghị, sự kiện đông nhưng lãi mỏng

1. `su_kien` với **đủ** phòng miễn phí, nhân viên thời vụ, thuê thiết bị.
2. Biên thấp ở mọi sự kiện → bảng giá, định lượng tiệc. Thấp ở vài khách → mức giảm giá (giảm 10% giá có thể mất gần một phần ba lợi nhuận góp).
3. Phòng họp trống mà vẫn từ chối khách → sai cỡ phòng, xem lấp đầy sức chứa và lý do mất báo giá (PT 29).

## 16. Spa, xe đưa đón lỗ hoặc khai thác thấp

1. Spa: xem theo khung giờ trước khi xem bình quân (`khai_thac`, PT 31). **Kín cuối tuần, trống ngày thường** → giá theo khung và xếp ca. **Trống mọi khung** → nhu cầu hoặc mô hình (`spa_mo_hinh`, PT 32).
2. Xe: `tuyen_xe`, tính cả chuyến rỗng. Lấp đầy thấp và chi phí mỗi khách cao hơn giá xe công nghệ → chuyển sang gọi theo nhu cầu (PT 33).

## 17. Tour bán được mà không có lãi

1. `tour`. Khách dưới hòa vốn → quyết định gộp, hủy trước hạn mất cọc.
2. Trên hòa vốn mà biên thấp hơn dự tính → ghế máy bay giữ trước, tỷ giá, hoa hồng đại lý ghi ở nơi khác (PT 35).
3. Doanh thu cả công ty tăng, lợi nhuận giữ nguyên → cơ cấu dịch sang tour biên thấp (`gia_luong_co_cau` chạy trên lợi nhuận).
4. Xét giảm giá chỗ cuối bằng `giam_cho_cuoi`, không giảm cho khách đã đặt.

## 18. Khách tới điểm đến tăng mà khách sạn không hưởng

1. Khách tới bằng gì, ở bao nhiêu đêm? Khách trong ngày, khách quá cảnh không tạo đêm phòng (`khach_bay`, PT 34).
2. Tổng đêm phòng của điểm đến tăng mà công suất mình giữ → nguồn cung mới hoặc căn hộ (PT 25).
3. Cơ cấu thị trường khách đổi → quốc tịch mới tăng có đặt qua kênh mình đang bán không (PT 03, 24).
4. Đối chiếu phạm vi thống kê: số địa phương sau sáp nhập từ 01/7/2025 không so được với trước đó.

## 19. Chương trình, công nghệ, chiến dịch chạy xong không biết có hiệu quả không

1. Khách có tự chọn tham gia không? **Có** → chênh lệch thô chưa nói lên gì (PT 10, 16).
2. Có nhóm không áp dụng cùng kỳ không: tầng khác, ca khác, thị trường khác → `doi_chung`.
3. Không có đối chứng → nói rõ mới là tương quan và đề xuất thử nghiệm nhỏ, có ngày kết thúc và ngưỡng dừng.
4. Chiến dịch có mã đặt phòng → số có mã vừa thiếu (khách đặt qua OTA) vừa thừa (khách vốn sẽ đặt). So với điểm hòa vốn bằng `quang_ba` (PT 24).

## 20. Hai phòng ban báo hai con số khác nhau

1. **Công suất lệch**: mẫu số có trừ phòng hỏng, phòng nhân viên, phòng miễn phí không; tính theo đêm hay theo ngày kế toán.
2. **ADR lệch**: trước hay sau thuế GTGT và phí phục vụ; bữa sáng tách chưa; phòng miễn phí có nằm trong mẫu số không.
3. **Doanh thu kênh lệch**: kênh ghi ròng (đã trừ hoa hồng) hay ghi gộp.
4. **Doanh thu tháng lệch**: theo ngày lưu trú, ngày đặt hay ngày xuất hóa đơn.
5. Chốt một định nghĩa theo `conventions.md` mục 1, tính lại cả hai kỳ, ghi vào chú thích báo cáo.
