# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `sssg` là lệnh của `scripts/fnb_metrics.py`.

Mục lục: 1 Quán đông mà không có lãi · 2 Doanh thu chuỗi tăng mà cửa hàng cũ yếu · 3 Doanh thu cửa hàng tăng nhưng khách ít đi · 4 Doanh thu một cửa hàng giảm · 5 Giá vốn cao hơn công thức · 6 Vừa hủy nhiều vừa hết món · 7 Khách chờ lâu, phàn nàn tăng · 8 Chi phí nhân công tăng · 9 Đơn giao hàng tăng mà lãi không tăng · 10 Khuyến mại đông mà không lãi · 11 Hội viên nhiều mà ít quay lại · 12 Món bán chạy nhất lại lãi mỏng · 13 Cửa hàng mới khai trương tốt rồi tụt · 14 Mở thêm mà khu vực lãi ít đi · 15 Cửa hàng lỗ, có nên đóng · 16 Năm 2027 nên tăng giá hay giữ giá · 17 Hai phòng ban báo hai con số

## 1. Quán đông mà không có lãi, hoặc doanh thu tăng mà lợi nhuận cửa hàng giảm

1. Lập lãi lỗ cửa hàng (`lai_lo_cua_hang`) cho hai kỳ, so **từng khoản theo phần trăm doanh thu**, không so số tiền.
2. Khoản nào tăng tỷ trọng quyết định nhánh đi tiếp: nguyên liệu → mục 5; nhân công → mục 8; phí kênh → mục 9; tiền thuê → PT 19 (`tien_thue`).
3. Không khoản nào tăng rõ mà vẫn không lãi → doanh thu chưa qua điểm hòa vốn (`hoa_von`, PT 20). Đông vào hai giờ cao điểm chưa có nghĩa là đủ hóa đơn cả ngày.
4. Kiểm tra giảm giá: doanh thu trước giảm giá tăng, doanh thu thuần không tăng → mục 10.

## 2. Doanh thu chuỗi tăng mạnh nhưng cửa hàng cũ yếu

1. Tính tăng trưởng cùng cửa hàng và đóng góp từng nhóm (`sssg`, PT 01). Kiểm tra ngưỡng tháng tuổi trước khi tranh luận con số.
2. So tăng trưởng cùng cửa hàng với mức tăng giá bán của chuỗi; thấp hơn nghĩa là lượng bán đang giảm → mục 3.
3. Cửa hàng cũ yếu tập trung quanh nơi vừa mở mới → mục 14.

## 3. Doanh thu cửa hàng tăng nhưng khách ít đi

1. Tách thành **lượt khách × giá bán × cơ cấu món** (`luot_khach_hoa_don`, PT 02).
2. Lượt khách giảm toàn chuỗi sau ngày đổi giá → độ nhạy với giá (`tang_gia`, PT 06), so với cửa hàng chưa đổi giá.
3. Lượt khách chỉ giảm ở một khu hoặc một khung giờ → PT 04, rồi thời gian chờ (PT 14) và đánh giá (PT 27).
4. Hóa đơn bình quân tăng cùng lúc tỷ trọng giao hàng tăng → tách theo kênh trước khi kết luận khách tại chỗ chi nhiều hơn.

## 4. Doanh thu một cửa hàng giảm

1. Tách theo khung giờ và ngày trong tuần (PT 04). Giảm đều mọi giờ → vị trí, đối thủ, sửa đường; giảm riêng giờ cao điểm → vận hành.
2. Giờ cao điểm giảm: kiểm tra món bị tắt (PT 10) và số người có mặt (PT 12) trước khi kết luận khách ít đi.
3. Nhiều cửa hàng cùng giảm một lúc → Tết, mưa, lịch học; so theo số ngày trước và sau Tết.
4. Tại chỗ giảm, giao hàng tăng đúng bằng ấy → khách đổi kênh (PT 23), chưa phải mất khách.

## 5. Giá vốn thực tế cao hơn giá vốn theo công thức

1. Kiểm lại số kiểm kê và phiếu nhập chưa ghi trước. Đây là nguyên nhân thường gặp của phần chênh bất thường (`gia_von`, PT 08).
2. Phần chênh lớn ở **mọi cửa hàng** cùng lúc → công thức cũ, giá mua mới chưa cập nhật (PT 11). Chỉ ở **vài cửa hàng** → vận hành tại chỗ.
3. Lấy phần chênh trừ hàng hủy có ghi nhận. Phần còn lại lớn → quá định lượng, món tặng không ghi, thất thoát.
4. Phần hủy lớn → xếp hạng nguyên nhân (`pareto`, PT 09).
5. Tỷ lệ giá vốn tăng mà phần chênh không đổi → do giá nguyên liệu, cơ cấu món (PT 11, 05) hoặc do giảm giá làm doanh thu thuần nhỏ lại (PT 07, 22), không phải lỗi cửa hàng.

## 6. Vừa hủy nhiều vừa hết món

1. Đặt hai con số cạnh nhau theo **từng nhóm nguyên liệu và từng cửa hàng** (PT 09, 10). Chuỗi có cả hai nhưng ở cửa hàng khác nhau → chia hàng sai, chưa phải đặt sai tổng lượng.
2. Cùng một món, cùng một cửa hàng có cả hai → giao không đều hoặc chuẩn bị sai giờ. Xem tỷ lệ giao đủ, đúng hạn.
3. Tăng lượng đặt lúc này thường làm hủy nhiều hơn; sửa lịch giao và dự báo theo cửa hàng trước.

## 7. Khách chờ lâu, phàn nàn tăng

1. Xem trung vị và mức 90% theo khung giờ (`thoi_gian_phuc_vu`, PT 14). Cả hai cùng cao → quy trình hoặc bếp; chỉ mức 90% cao → nghẽn từng lúc.
2. Đặt cạnh số người cần và số người xếp theo giờ (`xep_ca`, PT 12). Trùng giờ → thử thêm người ở vài cửa hàng, so với nhóm đối chứng (`doi_chung`).
3. Đủ người mà vẫn chậm → tay nghề, tỷ lệ người mới (PT 15), món phức tạp, đơn giao hàng chen vào (PT 21, 23).
4. Xếp hạng chủ đề phàn nàn (`pareto`, PT 27); tách lỗi tài xế khỏi lỗi cửa hàng.

## 8. Chi phí nhân công trên doanh thu tăng

1. Tỷ lệ tăng vì doanh thu giảm hay vì tiền công tăng: xem riêng tử số và mẫu số.
2. Tiền công tăng: tách **mức lương mỗi giờ** với **số giờ công**. Mức lương → chính sách lương tối thiểu, phụ cấp; số giờ → xếp ca (PT 12).
3. Đọc cùng nguyên liệu bằng chi phí gốc (PT 18): tự sơ chế tại cửa hàng làm nhân công tăng, nguyên liệu giảm.
4. Nghỉ việc cao làm giờ đào tạo tăng ngầm (PT 15).

## 9. Đơn giao hàng tăng mà lãi không tăng

1. Tính lợi nhuận góp mỗi đơn theo kênh (`kenh`, PT 21). Chỉ trừ phần giảm giá cửa hàng chịu.
2. Góp mỗi đơn thấp vì khuyến mại → từng chương trình có thu về trên 1,0 đồng cho mỗi đồng chi không (PT 22). Vì hoa hồng → giá riêng cho kênh, món riêng, đẩy khách sang kênh tự có.
3. Góp mỗi đơn ổn mà tổng lãi không tăng → khách tại quán chuyển sang đặt giao (`thay_the_kenh`, PT 23). So tỷ lệ thay thế với tỷ lệ hòa vốn mà lệnh trả về.

## 10. Khuyến mại đông khách mà không lãi

1. Lấy đơn dự kiến từ cửa hàng không chạy chương trình (`doi_chung`), không lấy tuần ngay trước.
2. Tính lợi nhuận thực (`khuyen_mai`, PT 07) và xem **tỷ lệ mất cho khách sẵn có**. Cao → đổi từ giảm giá đại trà sang nhắm nhóm có nguy cơ rời bỏ (PT 25).
3. Đo thêm 2-4 tuần sau: doanh thu tụt nghĩa là khách mua dồn.

## 11. Hội viên đăng ký nhiều mà ít quay lại

1. Kiểm tra tỷ lệ hóa đơn gắn mã hội viên theo cửa hàng. Thấp → vấn đề là nhân viên không quét mã, chưa phải khách bỏ đi.
2. So các đợt ở **cùng tuổi** và theo **nguồn đăng ký** (`giu_chan`, PT 24). Một nguồn kéo xuống → xem lại nguồn đó bằng `vong_doi` (PT 26).
3. Mọi nguồn cùng giảm mạnh trong tháng đầu → dồn ngân sách vào 30 ngày đầu để có lần mua thứ hai.

## 12. Món bán chạy nhất lại lãi mỏng

1. Xếp món theo lợi nhuận góp bằng **tiền** trong cùng nhóm món (`ma_tran_thuc_don`, PT 05).
2. Xem hóa đơn có món đó: đi kèm món lãi cao thì là món kéo khách, giữ giá.
3. Định tăng giá thì tính mức giảm lượng tối đa chấp nhận được (`tang_gia`, PT 06) rồi thử ở vài cửa hàng ít nhất tám tuần.

## 13. Cửa hàng mới khai trương tốt rồi tụt

1. So theo **tuổi cửa hàng** với các đợt mở trước, bắt đầu từ tháng thứ ba (PT 29).
2. Cả đợt cùng thấp → tiêu chí chọn mặt bằng hoặc tốc độ mở (PT 28). Chỉ một cửa hàng → vận hành, đối thủ, dự báo lượt người qua sai.
3. Tính lại tháng hoàn vốn với mức doanh thu hiện tại (`hoan_von`) và so với thời hạn thuê còn lại.

## 14. Mở thêm cửa hàng mà lợi nhuận khu vực giảm

1. Tính ăn mòn so với nhóm cửa hàng tương tự ở nơi không có cửa hàng mới (`an_mon`, PT 30).
2. Nhìn **lợi nhuận cả khu vực**, không nhìn riêng cửa hàng mới. Cửa hàng mới có lãi vẫn có thể làm khu vực lỗ thêm.
3. Cửa hàng cũ từng quá tải (chờ lâu, mất khách giờ cao điểm) → một phần ăn mòn là chấp nhận được.

## 15. Cửa hàng lỗ, có nên đóng không

1. Dùng số 12 tháng, lợi nhuận tại cửa hàng, **không gồm chi phí văn phòng phân bổ** vì khoản này không mất khi đóng (PT 17, 32). Cửa hàng còn trẻ thì so với đường tăng trưởng ở PT 29.
2. Thử cứu trước: doanh thu cần có để trả tiền thuê (`tien_thue`) có đạt được không. Phải tăng trên khoảng một nửa thì marketing khó làm được; thương lượng tiền thuê hoặc thu nhỏ diện tích.
3. So lỗ còn lại tới hết hạn thuê với chi phí đóng (`dong_cua_hang`), cộng lợi nhuận từ khách chuyển sang cửa hàng gần đó.

## 16. Năm 2027 nên tăng giá hay giữ giá

1. Tra lại thuế suất giá trị gia tăng và lương tối thiểu đang áp dụng (`vietnam-context.md`, bảng mục đổi nhanh).
2. Chạy `kich_ban_chi_phi` với số của cửa hàng: mất bao nhiêu nếu giữ giá, tăng giá bao nhiêu thì bù được, mất bao nhiêu phần trăm khách thì phần bù về không.
3. So ngưỡng mất khách đó với độ nhạy đã đo ở PT 06. Tăng giá món ít nhạy, giữ giá món dễ thay thế.
4. Tìm phần bù trong chi phí trước: phần chênh giá vốn (PT 08), giờ dư (PT 12), khuyến mại không hiệu quả (PT 22).

## 17. Hai phòng ban báo hai con số cho cùng một chỉ số

1. Đối chiếu ba điểm ở `conventions.md` mục 1: thuế và giảm giá, hoa hồng ứng dụng, tập cửa hàng cũ.
2. Kiểm tra nguồn: máy bán hàng ghi theo giờ bán, ứng dụng giao hàng đối soát theo kỳ thanh toán, kế toán ghi theo ngày hạch toán; cửa hàng mở qua nửa đêm có thể rơi sang ngày sau.
3. Chốt một định nghĩa có người chịu trách nhiệm, ghi vào từ điển chỉ số trước khi dựng tiếp báo cáo.
