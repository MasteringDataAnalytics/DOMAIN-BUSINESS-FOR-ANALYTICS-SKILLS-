# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `sssg` là lệnh của `scripts/retail_metrics.py`.

Mục lục: 1 Doanh số tổng tăng mà cửa hàng hiện hữu yếu · 2 Doanh số tăng, lợi nhuận gộp giảm · 3 Doanh số cửa hàng giảm · 4 Khuyến mại tăng doanh số mà không thấy lãi · 5 Hết hàng nhiều dù tồn kho cao · 6 Tồn kho tăng nhanh hơn doanh số · 7 Hao hụt cao · 8 Kênh online tăng mà tổng lợi nhuận không tăng · 9 Cửa hàng mới làm cửa hàng cũ giảm · 10 Cửa hàng lỗ, có nên đóng · 11 Chi phí nhân sự, mặt bằng trên doanh thu tăng · 12 Biên ngành hàng giảm · 13 Khách thành viên mua ít đi · 14 Hai phòng ban báo hai con số

## 1. Doanh số tổng tăng mạnh nhưng cửa hàng hiện hữu yếu

1. Tính SSSG với tập so sánh đúng (`sssg`). Tăng trưởng tổng cao hơn SSSG nhiều nghĩa là tăng trưởng đến từ cửa hàng mới (PT 01, 18).
2. Khử giá: so SSSG với chỉ số giá của nhóm hàng. SSSG thấp hơn mức tăng giá là lượng bán đang giảm.
3. Tách SSSG theo vùng, định dạng, ngành hàng để tìm nơi kéo xuống, rồi sang mục 3.

## 2. Doanh số tăng nhưng lợi nhuận gộp giảm

1. Tách thay đổi lợi nhuận gộp thành **giá, lượng, cơ cấu** (`gia_luong_co_cau`) theo ngành hàng.
2. Phần cơ cấu âm → ngành hàng biên thấp tăng tỷ trọng (PT 26, 31), thường là điện máy, hàng thiết yếu khuyến mại.
3. Phần giá âm → giảm giá, khuyến mại sâu hơn (PT 20, 21) hoặc xả hàng nhiều hơn (PT 30). Đối chiếu với lịch khuyến mại.
4. Giá và cơ cấu không đổi mà biên vẫn giảm → giá vốn tăng hoặc mất chiết khấu nhà cung cấp (PT 27, 35), hoặc hao hụt tăng (PT 34).

## 3. Doanh số một cửa hàng hoặc một vùng giảm

1. Tách doanh thu thành **lượt khách × tỷ lệ chuyển đổi × giá trị đơn** (`luot_khach_chuyen_doi`).
2. **Lượt khách giảm** → địa điểm, đối thủ mới, công trình, marketing địa phương (PT 02, 04); kiểm tra bộ đếm trước.
3. **Chuyển đổi giảm, lượt khách giữ** → hết hàng (PT 11), giá (PT 20), nhân sự giờ cao điểm (PT 16), xếp hàng thanh toán.
4. **Giá trị đơn giảm** → bán chéo yếu (PT 08), cơ cấu sang hàng rẻ, khuyến mại mua kèm hết hạn.
5. Một nửa số cửa hàng cùng giảm cùng lúc → mùa vụ, thời tiết, lịch Tết; so cùng số ngày trước Tết (`chi_so_mua_vu`).

## 4. Khuyến mại tăng doanh số mà không thấy lãi

1. Lấy doanh số nền từ nhóm cửa hàng đối chứng hoặc cùng kỳ đã khử mùa vụ (`doi_chung`), không lấy tuần ngay trước.
2. Trừ phần mua dồn (doanh số tuần sau giảm) và ăn mòn mã cùng nhóm, rồi tính lợi nhuận gộp tăng thêm (`khuyen_mai`).
3. Mức giảm giá gần bằng biên gộp thường thì mỗi đơn vị tăng thêm gần như không có lãi; cần độ co giãn rất cao mới bù được (`co_gian_gia`, PT 20, 21).

## 5. Hết hàng nhiều dù tổng tồn kho cao

1. Đo tỷ lệ có hàng theo mã và cửa hàng (`co_hang`), không theo tổng giá trị tồn.
2. Tồn nằm ở kho trung tâm, cửa hàng hết → phân bổ, tần suất giao (PT 10, 35).
3. Tồn nằm ở mã chậm bán, mã bán chạy hết → dự báo và danh mục (PT 29); tồn cao không bảo vệ được mã bán chạy.
4. Nhà cung cấp giao thiếu, trễ → tỷ lệ giao đúng hạn, đủ hàng (PT 35).

## 6. Tồn kho tăng nhanh hơn doanh số

1. Tính vòng quay và số ngày tồn theo ngành hàng (`ton_kho`); tìm ngành có số ngày tồn tăng nhiều nhất.
2. Tách hàng mùa vụ nhập sớm cho Tết, khai trương cửa hàng mới (tồn ban đầu) với tồn chậm bán thật.
3. Mã tồn trên số ngày mục tiêu → kế hoạch xả hàng (PT 30, `xa_hang`) và rà danh mục (PT 29). Đo GMROI (PT 33) để biết vốn tồn có đáng không.

## 7. Hao hụt cao

1. Tính hao hụt bằng tồn kỳ vọng trừ tồn kiểm kê theo giá vốn (`hao_hut`); kiểm tra kỳ kiểm kê và phiếu nhập chưa ghi trước.
2. Tách theo nguyên nhân có biên bản: hàng hỏng, hết hạn, mất cắp, sai sót giấy tờ (`pareto`, PT 34).
3. Tập trung ở vài cửa hàng → quy trình, ca làm, camera; tập trung ở vài ngành hàng tươi → đặt hàng và luân chuyển hạn dùng.

## 8. Kênh online tăng mà lợi nhuận tổng không tăng

1. Tách phần doanh số online là khách cửa hàng chuyển kênh với khách mới (PT 06).
2. Tính chi phí hoàn tất mỗi đơn gồm nhặt hàng, đóng gói, giao, giao thất bại và hàng hoàn (PT 12, 03).
3. Đơn giá trị thấp dưới ngưỡng hòa vốn giao hàng → đặt giá trị đơn tối thiểu, khuyến khích nhận tại cửa hàng (PT 14).

## 9. Mở điểm mới làm cửa hàng cũ giảm

1. Tính ăn mòn sau khi trừ xu hướng chung của chuỗi (`an_mon`, PT 18).
2. Dùng dữ liệu thành viên để đo tỷ lệ trùng khách giữa điểm mới và cửa hàng cũ.
3. Doanh thu tăng thêm ròng của cả hai điểm mới là căn cứ, không phải doanh thu của điểm mới.

## 10. Cửa hàng lỗ, có nên đóng không

1. Tính lợi nhuận cửa hàng sau chi phí trực tiếp, chưa phân bổ chi phí chung (PT 04, 17); cửa hàng lỗ sau phân bổ có thể vẫn đóng góp.
2. So doanh thu với doanh thu hòa vốn (`mat_bang`) và xu hướng 6-12 tháng; cửa hàng mới mở cần thời gian vào guồng.
3. Ước tính phần doanh thu chuyển sang cửa hàng gần đó nếu đóng; chi phí chấm dứt hợp đồng thuê.

## 11. Chi phí mặt bằng hoặc nhân sự trên doanh thu tăng

1. Tỷ lệ tăng vì doanh thu giảm hay vì chi phí tăng: xem riêng tử số và mẫu số (PT 15, 16).
2. Nhân sự: đặt giờ công cạnh lượt khách theo khung giờ; thừa giờ thấp điểm, thiếu giờ cao điểm là vấn đề xếp ca, không phải định biên.
3. Mặt bằng: tính doanh thu hòa vốn và khoảng cách hiện tại (`mat_bang`) trước kỳ đàm phán lại hợp đồng.

## 12. Biên lợi nhuận một ngành hàng giảm

1. Tách giá bán, giá vốn, khuyến mại, xả hàng và hao hụt (PT 26).
2. Nhãn riêng giảm tỷ trọng, nhà cung cấp tăng giá hoặc giảm chiết khấu (PT 27, 35; `tap_trung` để xem mức phụ thuộc).
3. Trưng bày không đúng sơ đồ làm giảm bán hàng biên cao (PT 28, 32).

## 13. Khách thành viên mua ít đi

1. Tách số thành viên hoạt động, tần suất và giá trị đơn theo nhóm tháng tham gia (PT 22, 07; `clv`).
2. So với khách không phải thành viên cùng cửa hàng; cả hai cùng giảm là thị trường, chỉ thành viên giảm là chương trình.
3. Phân khúc theo lần mua gần nhất, tần suất, giá trị (PT 23) để biết nhóm nào đang rời đi.

## 14. Hai phòng ban báo hai con số cho cùng một chỉ số

1. Đối chiếu ba điểm ở `conventions.md` mục 1: doanh thu gộp hay thuần, tập cửa hàng, kỳ so sánh.
2. Kiểm tra nguồn: hệ thống bán hàng (theo ngày giao dịch) và kế toán (theo ngày ghi sổ, sau điều chỉnh) lệch nhau ở cuối kỳ và hàng hoàn trả.
3. Chốt một định nghĩa có người chịu trách nhiệm, ghi vào từ điển chỉ số trước khi dựng tiếp báo cáo.
