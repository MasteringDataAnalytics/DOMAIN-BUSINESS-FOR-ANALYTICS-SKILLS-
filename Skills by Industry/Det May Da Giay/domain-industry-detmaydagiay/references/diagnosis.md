# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `dinh_muc` là lệnh của `scripts/garment_metrics.py`.

Mục lục: 1 Đơn chào giá có lãi mà xuất xong gần hòa vốn · 2 Doanh thu tăng, lợi nhuận giảm · 3 Hiệu suất chuyền giảm · 4 Một chuyền luôn thấp hơn chuyền khác · 5 Giao trễ nhiều hơn · 6 Chi phí hàng không tăng · 7 Vải dùng vượt định mức · 8 Quyết toán hải quan lệch · 9 Lỗi tăng hoặc khách trả lô · 10 Khách đòi giảm giá, thuế Mỹ đổi · 11 Có lãi mà thiếu tiền · 12 Công nhân nghỉ nhiều, thiếu người sau Tết · 13 Làm thêm giờ vượt giới hạn · 14 Tháng thấp điểm có nên nhận đơn giá thấp · 15 Hàng đi EU không được ưu đãi thuế · 16 Năng suất giày thấp, bong đế tăng · 17 Hai phòng ban báo hai con số

## 1. Đơn chào giá có lãi mà xuất xong gần hòa vốn

1. Lấy đúng phiên bản bảng giá khách đã xác nhận, tính trên số lượng xuất, rồi tách chênh lệch theo khoản mục (`gia_thanh`, PT 06).
2. **Nguyên phụ liệu** lớn nhất → tách tiếp giá mua với lượng dùng; lượng dùng thì sang mục 7.
3. **Gia công** lớn nhất → phút chuẩn thực tế khác phút chuẩn chào, hay hiệu suất thấp hơn giả định? Hiệu suất thấp thì sang mục 3.
4. **Làm thêm giờ, hàng không** xuất hiện cùng lúc với năng suất thấp → gần như luôn là một chuỗi: vải về trễ, chuyền chờ, rồi chạy gấp. Xem ngày vải về trước (PT 12), đừng xử lý ba khoản như ba vấn đề.
5. Giá thành khớp mà tiền thu về vẫn thiếu → phạt, giảm giá, bồi hoàn ghi sau (PT 10).

## 2. Doanh thu tăng nhưng lợi nhuận giảm

1. Tách doanh thu theo CMT, FOB, ODM (`co_cau_phuong_thuc`, PT 01). Tỷ trọng FOB tăng làm doanh thu phình theo tiền vải trong khi số phút không đổi: đó không phải tăng trưởng.
2. Phút chuẩn tăng thật thì tách thay đổi thành **giá mỗi phút, tổng phút, cơ cấu khách** (`gia_luong_co_cau`, PT 04).
3. Giá mỗi phút giảm ở một khách → đàm phán (PT 04). Giá từng khách giữ nguyên mà bình quân giảm → khách giá thấp đang chiếm thêm chuyền (PT 03, 07).
4. Giá giữ, chi phí mỗi phút tăng → hiệu suất hay lương (`chi_phi_phut`, PT 08).
5. Kiểm tra lãi lỗ tỷ giá trước khi kết luận về xưởng (`ty_gia`, PT 38).

## 3. Hiệu suất chuyền giảm

1. Kiểm tra phút chuẩn có đổi không. Phòng kỹ thuật siết lại phút chuẩn cũng làm hiệu suất giảm mà chuyền không chậm đi.
2. Tính cả hai chỉ số: trên phút có mặt và trên phút có việc (`hieu_suat_chuyen`, PT 17). **Chỉ số thứ nhất giảm, chỉ số thứ hai giữ** → chờ vải, chờ bán thành phẩm, hỏng máy (PT 12, 20), không phải tay nghề.
3. Cả hai cùng giảm → tách chuyền đang chạy mã mới với mã lặp lại. Mã lặp lại vẫn tốt nghĩa là đổi mã dồn dập (`hoc_viec`, PT 19).
4. Mã lặp lại cũng giảm → người mới, vắng mặt (PT 32, 33) hoặc mất cân bằng chuyền (`can_bang_chuyen`, PT 18).

## 4. Một chuyền luôn thấp hơn chuyền khác

1. Chỉ so chuyền cùng nhóm hàng, cùng ngày thứ mấy của mã.
2. Đo từng công đoạn: một công đoạn vượt nhịp hay cả chuyền đều chậm (PT 18). Một công đoạn thì chuyển bớt việc phụ sang công đoạn đang rảnh trước khi thêm người, thêm máy.
3. Xem ma trận kỹ năng: ít người đa năng thì một người vắng là nghẽn cả chuyền (PT 36). Đây là tương quan; muốn khẳng định thì đào tạo thử và so với chuyền đối chứng (`doi_chung`).

## 5. Tỷ lệ giao đúng hạn giảm

1. Tính lại theo **ngày cam kết đầu tiên**. Hai số cách nhau xa nghĩa là đang "cứu" bằng xin dời ngày (PT 27).
2. Tách đúng hạn, đủ số lượng, đủ hồ sơ (`giao_tron_ven`) để biết thành phần nào kéo xuống.
3. Đúng hạn giảm → đi ngược các mốc theo từng khách: trễ ngay từ duyệt mẫu, duyệt màu là phía khách; trễ ở nguyên liệu về là nhà cung cấp (PT 11, 12); hai mốc đó đúng mà vẫn trễ là chuyền hoặc nhận quá năng lực (`nang_luc`, PT 16).
4. Thiếu số lượng ở một vài cỡ, màu → sang chuỗi cắt tới xuất (`cat_xuat`, PT 28).

## 6. Chi phí hàng không, giảm giá do trễ tăng

1. Gom mọi khoản mất sau ký đơn về một chỗ, ghép về đơn chứ không theo tháng (`pareto`, PT 10).
2. Ghi nguyên nhân gốc ở khâu gây trễ, không ghi ở khâu xuất hàng. Tập trung vào một nhà cung cấp hoặc một khách → PT 12. Rải đều nhiều đơn cùng tháng → quá năng lực, PT 16.
3. Lỗi của nhà cung cấp do khách chỉ định thì có cơ sở đòi chia chi phí; cần bằng chứng ngày hẹn và ngày về.

## 7. Vải hoặc da dùng vượt định mức

1. Xác nhận đơn vị và đang so với bộ định mức nào (chào khách, kỹ thuật hay hải quan).
2. Tính định mức thực tế từ xuất kho trừ trả lại, chia sản phẩm cắt đạt (`dinh_muc`, PT 13).
3. Tách khổ hẹp, hao đầu tấm, thay thân lỗi, vải lẻ. **Khổ hẹp hoặc lỗi vải** → đòi nhà cung cấp. **Đầu tấm, vải lẻ** → trải vải, ghép cây. Bốn nguyên nhân thuộc bốn bộ phận, nên một con số gộp không giao việc được cho ai.
4. Định mức thực tế ổn mà tổng vải vẫn vượt → cắt dư nhiều hoặc hàng hỏng phải cắt bù (PT 28).
5. Với da: so giá trên phần dùng được, không so giá mua (`hieu_suat_cat`, PT 14).

## 8. Số liệu quyết toán hải quan lệch với kho

1. Đổi về cùng đơn vị, bảng nối mã nguyên liệu giữa kho và tờ khai phải là một - một.
2. Tính chênh lệch (`quyet_toan`, PT 30). Dương là sổ còn mà kho không có, chiều rủi ro cao.
3. Lấy định mức thực tế ở PT 13. Nếu cao hơn định mức đã khai đúng bằng mức script báo, nguyên nhân là định mức chưa cập nhật, không phải mất hàng.
4. Còn lại mới tìm phế liệu chưa khai, vải mẫu, vải gửi gia công ngoài (PT 22). Báo sớm cho đại lý hải quan và bộ phận pháp lý; không sửa hồ sơ cho khớp.

## 9. Lỗi tăng, khách trả lô hoặc trượt kiểm cuối

1. Tách DHU với tỷ lệ sản phẩm lỗi, xếp Pareto theo loại lỗi và công đoạn (`dhu`, PT 23). Mã mới trong tuần đầu luôn cao; so cùng ngày thứ mấy của mã.
2. DHU trên chuyền thấp mà trượt kiểm cuối → người kiểm bỏ sót hoặc hiểu khác tiêu chuẩn: so tỷ lệ đạt nội bộ với bên thứ ba theo từng khách (PT 25).
3. Khoảng cách kiểm lớn ở đúng một khách → ngồi cùng người kiểm của khách thống nhất mẫu lỗi, trước khi siết chuyền.
4. Lô ở sát ngưỡng thì đạt hay trượt phần lớn do lấy mẫu: xem xác suất đạt (`aql`) trước khi kết luận chất lượng đổi.
5. Quy ra tiền bằng `chi_phi_sua` (PT 24) để có ngân sách cải tiến.

## 10. Khách đòi giảm giá, thuế Mỹ thay đổi

1. Tra đúng mã HS và mức thuế đang có hiệu lực tại ngày hỏi, tách khỏi mức đề xuất (`vietnam-context.md`).
2. Tính giá sau thuế theo ít nhất ba kịch bản và mức giảm FOB tương ứng (`thue_nhap_khau`, PT 09).
3. So với biên của mã hàng. Mức giảm lớn hơn biên thì không thể tự gánh; chuyển sang bàn cách chia, lô áp dụng và điều khoản mở lại giá.
4. Xem tỷ trọng của khách và của thị trường Mỹ (PT 03) để biết sức mặc cả.

## 11. Có lãi mà vẫn thiếu tiền

1. Tách vốn lưu động tăng thêm: tồn kho, phải thu, phải trả (PT 37).
2. **Tồn kho tăng** → mua sớm cho mùa sau sẽ tự trở lại; tồn dư của đơn đã xong thì không (PT 15).
3. **Phải thu tăng** → doanh thu tăng hay khách kéo dài thời hạn? Thời hạn dài hơn là thay đổi lâu dài, phải tính vào giá.
4. Đang chuyển từ CMT sang FOB thì chu kỳ tiền dài hẳn ra (`chu_ky_tien`); đó là hệ quả bình thường của mô hình, cần hạn mức vốn trước chứ không phải sự cố.

## 12. Công nhân nghỉ nhiều, thiếu người sau Tết

1. Tách theo thâm niên. Tập trung ở nhóm dưới ba tháng → tiếp nhận, đào tạo, thu nhập giai đoạn đầu (PT 32); tập trung ở thợ cũ → thu nhập, cách đối xử, nhà máy cạnh tranh gần đó.
2. Tập trung ở vài chuyền → xem người quản lý chuyền trước chính sách chung.
3. Sau Tết: dùng đường quay lại của năm trước để trừ năng lực từng tuần (PT 33), xếp mã dễ hoặc mã lặp vào hai tuần đầu.
4. Lương sản phẩm của thợ trung bình sát mức sàn (`bu_luong`, PT 35) → đơn giá công đoạn lạc hậu, không phải thợ yếu.

## 13. Làm thêm giờ vượt giới hạn

1. Kiểm ở cấp từng người, không dùng bình quân bộ phận (`lam_them`, PT 34).
2. So với mức lấp đầy cùng tháng (PT 16). Trùng nhau → gốc ở nhận đơn, việc của phòng kinh doanh và kế hoạch.
3. Lấp đầy không cao mà vẫn vượt → nghẽn ở một khâu, thường là hoàn thiện, hoặc chờ vải đầu ngày.
4. Sản lượng ghi ngoài giờ chấm công là dấu hiệu hai bộ số. Báo cho người có thẩm quyền; không giúp làm khớp hồ sơ.

## 14. Tháng thấp điểm có nên nhận đơn giá thấp

1. Tính mức lấp đầy hòa vốn (`hoa_von`, PT 39) và mức lấp đầy thực tế của **đúng tháng đó**.
2. Chuyền còn trống: nhận nếu giá cao hơn chi phí biến đổi, dù thấp hơn chi phí đầy đủ. Chuyền đã kín: mỗi phút cho đơn này là một phút mất của đơn tốt hơn.
3. Xét thêm phút học việc nếu là mã mới (`hoc_viec`) và nguy cơ khách lấy giá thấp làm mốc cho mùa sau.

## 15. Hàng đi EU, Nhật Bản, Canada không được ưu đãi thuế

1. Chia kim ngạch thành đã hưởng, đạt quy tắc nhưng thiếu hồ sơ, không đạt quy tắc (`uu_dai`, PT 31).
2. **Thiếu hồ sơ** lớn → việc của chứng từ, lấy lại được ngay. **Không đạt quy tắc** lớn → việc của mua hàng và phòng mẫu, chỉ sửa được từ mùa sau.
3. EVFTA tính từ vải và cho cộng gộp vải Hàn Quốc; CPTPP tính từ sợi. Cùng một loại vải có thể đạt ở hiệp định này mà trượt ở hiệp định kia.

## 16. Năng suất giày thấp, lỗi bong đế tăng

1. PPH: chốt phạm vi người được tính, so theo tỷ lệ với mục tiêu của từng mã, không so PPH thô (`pph`, PT 21).
2. PPH thấp mà thời gian dừng cao → đổi khuôn, chờ đế, chờ mũ: vấn đề kế hoạch. Thời gian dừng thấp → tay nghề hoặc số người ở gò ráp.
3. Bong đế: cắt chéo theo độ ẩm và theo ca (PT 26). So tỷ số khi đổi độ ẩm trong cùng ca với tỷ số khi đổi ca ở cùng độ ẩm; tỷ số lớn hơn là nguyên nhân cần xử lý trước.

## 17. Hai phòng ban báo hai con số cho cùng một chỉ số

1. Đối chiếu ba điểm ở `conventions.md` mục 1: bộ phút chuẩn nào, ngày cam kết nào, bộ định mức nào.
2. Sản lượng: chuyền đếm ra chuyền, kho đếm nhập kho, kế toán đếm hàng đã xuất. Ba số đúng cho ba câu hỏi khác nhau.
3. Chốt một định nghĩa có người chịu trách nhiệm, ghi vào từ điển chỉ số trước khi dựng tiếp báo cáo.
