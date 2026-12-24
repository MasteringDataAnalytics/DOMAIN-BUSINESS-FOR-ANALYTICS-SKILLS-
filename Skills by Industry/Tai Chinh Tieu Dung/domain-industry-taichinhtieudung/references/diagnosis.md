# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `tach_nhan_to` là lệnh của `scripts/consumer_fintech_metrics.py`.

Mục lục: 1 Giao dịch tăng mà doanh thu đứng yên · 2 Người dùng tăng mà lợi nhuận không tăng · 3 Mở ví nhiều mà ít người dùng · 4 Chi phí thu hút tăng · 5 Khách rời đi, ví ngủ đông nhiều · 6 Khuyến mại tốn mà không thấy kết quả · 7 Mỗi giao dịch đang lỗ · 8 Đơn vị chấp nhận không hoạt động · 9 Giải ngân giảm dù hồ sơ nhiều · 10 Dư nợ tăng mà nợ xấu trông vẫn đẹp · 11 Nợ xấu, chi phí tín dụng tăng · 12 Thu hồi nợ kém đi · 13 Biên lãi cao mà không có lãi · 14 Lo thiếu thanh khoản · 15 Gian lận tăng, hoặc chặn nhầm khách · 16 Giao dịch lỗi, khiếu nại tăng · 17 Đối soát lệch, tiền treo · 18 Hai phòng ban báo hai con số

## 1. Giá trị giao dịch tăng mà doanh thu đứng yên

1. Tính tỷ lệ thu phí hai kỳ, tách **cơ cấu** và **giá** (`ty_le_thu_phi`, PT 11). Đây là phép thử quyết định: hai nguyên nhân cần hai việc khác nhau.
2. **Do cơ cấu** → dịch vụ phí thấp, thường là chuyển tiền, chiếm tỷ trọng lớn hơn. Không phải lỗi giá; câu hỏi là nhóm khách đó có dùng dịch vụ có phí không (PT 08).
3. **Do giá** → chiết khấu cho đơn vị chấp nhận lớn, chương trình miễn phí. Xem theo hợp đồng.
4. Tách giá trị thanh toán thành khách, tần suất, giá trị bình quân (`tach_nhan_to`, PT 10). Giá trị bình quân giảm thì doanh thu theo phần trăm giảm theo, còn phí hạ tầng tính theo lượt thì không (PT 12).
5. Kiểm tra hạn mức ví và cách đếm (nạp tiền rồi thanh toán bị tính hai lần) có đổi giữa hai kỳ không.

## 2. Người dùng tăng mà lợi nhuận hoặc biên không tăng

1. Đọc MAU cùng mức gắn kết (`gan_ket`, PT 05). MAU tăng mà người dùng trong ngày giảm nghĩa là khách dùng thưa dần.
2. Tách biên cả tệp thành số khách × tần suất × biên mỗi giao dịch (`tach_nhan_to`, cây nhóm B).
3. **Tần suất giảm** → tách theo nhóm vào cùng kỳ (PT 06): khách cũ dùng ít đi, hay khách mới vốn đã dùng thưa.
4. **Biên mỗi giao dịch giảm** → sang mục 7. **Giá trị tập trung** ở nhóm dùng nhiều sản phẩm → PT 08.

## 3. Mở ví nhiều mà ít người dùng thật

1. Vẽ phễu từ đăng ký tới giao dịch đầu tiên, đếm theo người (`pheu`, PT 01, 03). Rơi trước khi mở ví là chuyện định danh; rơi sau khi mở là chuyện lý do sử dụng.
2. Rơi ở bước định danh: cắt theo loại máy, loại giấy tờ, phiên bản ứng dụng. Tách **bỏ dở** với **bị từ chối**.
3. Rơi sau khi mở: so đường kích hoạt theo ngày của nhóm có và chưa liên kết ngân hàng. Đường đi ngang sớm thì tin nhắn muộn không còn tác dụng.
4. Loại giao dịch từ tiền thưởng và cụm ví dùng chung thiết bị trước khi kết luận kênh nào tốt.

## 4. Chi phí thu hút khách tăng

1. Tách tử số và mẫu số (cây nhóm A): tổng chi tăng, hay số khách kích hoạt giảm.
2. **Mẫu số giảm** trong khi đăng ký vẫn tăng → lỗi nằm ở phễu, sang mục 3. Cắt quảng cáo lúc này không sửa được gì.
3. **Tử số tăng** → so CAC cận biên của phần ngân sách tăng thêm, không so bình quân (PT 02).
4. Trước khi cắt một kênh đắt, xem khách của kênh đó ở lại bao lâu và có vay không (`ltv_cac`, PT 09).

## 5. Khách rời đi, ví ngủ đông nhiều

1. Lập biến động khách hoạt động: mới, quay lại, ngủ đông (`khach_hoat_dong`, PT 07). Phần khách mới chỉ để bù khách mất cho biết mức nghiêm trọng.
2. Loại khách theo mùa (học phí, vé Tết) bằng cách so cùng kỳ năm trước.
3. Bảng giữ chân theo nhóm vào cùng kỳ (`giu_chan`, PT 06). Kém đi ở **các nhóm mới** là chuyện chất lượng thu hút, thường trùng đợt khuyến mại; kém đi ở **mọi nhóm cùng một tháng** là chuyện sản phẩm, sự cố hoặc đối thủ.
4. So rời bỏ của khách có khiếu nại với khách tương tự không khiếu nại (PT 30).

## 6. Khuyến mại tốn tiền mà không rõ kết quả

1. Có nhóm đối chứng chia ngẫu nhiên không. Không có thì chỉ kết luận được "chưa đo được", rồi thiết kế lần sau cho đúng.
2. Tính chi phí cho một giao dịch **tăng thêm**, so với biên trước khuyến mại (`khuyen_mai`, PT 13).
3. Xem tháng thứ hai sau khi kết thúc: khoảng cách biến mất nghĩa là khách gom giao dịch, không hình thành thói quen.
4. Loại trục lợi: tự quét mã của mình, nhiều ví một thiết bị (PT 25).

## 7. Mỗi giao dịch đang lỗ

1. Xếp lớp chi phí trên một giao dịch (`bien_giao_dich`, PT 12). Khuyến mại là khoản tự quyết được, phí hạ tầng là khoản phải đàm phán.
2. Tính giá trị giao dịch hòa vốn rồi xem bao nhiêu phần trăm số giao dịch nằm dưới mốc đó.
3. Lỗ ở giao dịch nhỏ có thể chấp nhận nếu chúng tạo thói quen; cần chứng minh bằng giữ chân và số khách chuyển sang dịch vụ có lãi (PT 24).

## 8. Nhiều đơn vị chấp nhận đã ký nhưng không có giao dịch

1. Tách theo loại hình và địa bàn, dùng ngưỡng 5 giao dịch trong 30 ngày (PT 14).
2. **Chưa từng có giao dịch** → lỗi ở khâu triển khai, đo thời gian từ ký tới giao dịch đầu. **Từng có rồi tắt** → trải nghiệm nhận tiền, phí, hoặc mã QR của ví khác.
3. Doanh số dồn bất thường ở một cửa hàng nhỏ → chuyển cho chống gian lận (PT 25, 26).

## 9. Giải ngân giảm dù hồ sơ vẫn nhiều

1. Phễu vay theo người (`pheu`, PT 15): mất ở **từ chối** hay ở **khách được duyệt mà không nhận**.
2. Từ chối tăng: chính sách đổi hay chất lượng hồ sơ từ kênh đổi. Giữ nguyên chính sách cũ, chấm lại hồ sơ mới để tách hai phần.
3. Khách không nhận: tách theo thời gian chờ và lãi suất chào. Nhóm này đã qua chuẩn rủi ro nên là phần rẻ nhất để lấy lại.
4. Đừng nới ngưỡng duyệt trước khi xem tỷ lệ xấu của nhóm điểm sát ngưỡng (PT 16).

## 10. Dư nợ tăng nhanh mà tỷ lệ nợ xấu trông vẫn đẹp

1. So các đợt giải ngân ở **cùng tháng tuổi** (`dot_giai_ngan`, PT 18). Tỷ lệ chung bị dư nợ mới làm loãng.
2. Tính nợ xấu trên dư nợ của 12 tháng trước làm phép đối chiếu nhanh khi chưa có dữ liệu theo đợt.
3. Cộng lại nợ đã xóa, đã bán và nợ cơ cấu lại trước khi so hai kỳ (PT 17, 20).
4. Đợt mới xấu hơn → tách theo kênh, nhóm điểm, sản phẩm; xem tỷ lệ không trả kỳ đầu, dấu hiệu của gian lận hơn là khó khăn tài chính.

## 11. Nợ xấu hoặc chi phí tín dụng tăng

1. Tách chi phí tín dụng thành dư nợ bình quân và tỷ lệ tổn thất (`tach_nhan_to`, cây nhóm D). Phần do dư nợ là tăng trưởng, phần do tỷ lệ mới là chất lượng.
2. Tỷ lệ tổn thất = tỷ lệ thành nợ xấu × phần không thu hồi được. Vế đầu tăng thì xem trượt nhóm (`truot_nhom`, PT 17) và đợt giải ngân; vế sau tăng thì sang mục 12.
3. Trượt tăng ở bước **đúng hạn sang 1-30 ngày** là chuyện khách mới hoặc nền kinh tế; tăng ở bước **1-30 sang 31-60 ngày** là chuyện nhắc nợ sớm.
4. Nợ nhóm 2 giảm mà nợ xấu tăng → nợ đang trượt tiếp, không phải phục hồi.
5. Mô hình còn xếp đúng thứ tự không (`cham_diem`, PT 16). Xếp đúng mà tổn thất vẫn tăng thì ngưỡng duyệt hoặc cơ cấu khách đã đổi.

## 12. Thu hồi nợ kém đi

1. Đo riêng từng nhóm quá hạn (`thu_hoi`, PT 19). Tỷ lệ chung giảm có thể chỉ vì nhóm quá hạn lâu chiếm nhiều hơn.
2. Tách liên hệ được, cam kết trả, giữ cam kết: rơi ở bước nào thì sửa bước đó.
3. So đối tác thuê ngoài trên danh mục chia ngẫu nhiên.
4. Đặt số khiếu nại về nhắc nợ cạnh kết quả thu. Thu tốt hơn nhờ gây áp lực là rủi ro pháp lý, không phải hiệu quả.

## 13. Biên lãi thuần cao mà không có lãi

1. Xếp các lớp trên cùng mẫu số dư nợ bình quân (`bien_sau_rui_ro`, PT 21). Đọc `chi_phi_tin_dung_hoa_von` để biết còn cách mốc lỗ bao xa.
2. Lớp chi phí tín dụng lớn nhất → tính chênh lệch định giá theo nhóm rủi ro (`dinh_gia`, PT 22). Vài nhóm âm có thể xóa lãi của các nhóm còn lại.
3. Lớp vốn tăng → kỳ hạn, nguồn, mức tập trung (PT 23).
4. Lãi lỗ theo sản phẩm (`loi_nhuan_san_pham`, PT 24): sản phẩm lỗ vì mang khách về khác với sản phẩm lỗ vì rủi ro.

## 14. Lo thiếu thanh khoản

1. Bảng dòng tiền 12 tháng, khe hở lũy kế, kịch bản một phần ba hạn mức liên ngân hàng không được gia hạn (`thanh_khoan`, PT 23).
2. Chỉ tính hạn mức **có cam kết bằng hợp đồng**. Xem tỷ trọng của bên cho vay lớn nhất và lịch đáo hạn trái phiếu có dồn một quý không.
3. Nợ quá hạn tăng làm dòng vào trễ: dùng hành vi trả nợ thực tế, không dùng lịch hợp đồng.

## 15. Gian lận tăng, hoặc chặn nhầm nhiều khách

1. Tính điểm cơ bản trên giá trị giao dịch, tỷ lệ phát hiện, tỷ lệ cảnh báo đúng cùng lúc (`gian_lan`, PT 25).
2. Tách **khách bị lừa tự chuyển tiền**, **tài khoản bị chiếm đoạt**, **trục lợi khuyến mại**. Cách phòng khác nhau hoàn toàn.
3. Tổn thất giảm sau khi thêm luật: có trùng lúc chương trình khuyến mại kết thúc không. Trùng thì chưa quy công cho luật được.
4. Tháng gần nhất luôn thấp hơn thực tế vì khách báo muộn; đừng vội báo tin tốt.

## 16. Giao dịch lỗi hoặc khiếu nại tăng

1. Gộp mã lỗi về dưới mười nhóm, xếp hạng (`pareto`, PT 27). Tách lỗi của mình, của ngân hàng liên kết, của khách và phần chủ ý chặn.
2. Độ sẵn sàng cao mà tỷ lệ thành công thấp → một đối tác đang lỗi; cắt theo ngân hàng và khung giờ.
3. Tách chi phí mỗi giao dịch thành gian lận, xử lý lỗi, phục vụ (`chi_phi_moi_giao_dich`, cây nhóm F). Xử lý lỗi tăng thì sửa nguyên nhân lỗi, đừng tuyển thêm tổng đài.
4. Khiếu nại giảm chưa chắc tốt: kiểm tra khách có rời đi hoặc kênh khiếu nại có khó tìm không (PT 30).

## 17. Đối soát lệch, tiền treo lâu

1. Loại lệch ngày do giờ chốt sổ trước; phần còn lại mới là lệch thật (PT 28).
2. Khớp ở mức từng giao dịch. Tổng khớp vẫn có thể che các khoản lệch ngược chiều.
3. So theo đối tác trên một triệu giao dịch (`doi_soat`). Một đối tác chiếm phần lớn thì chuẩn hóa kết nối với đối tác đó.

## 18. Hai phòng ban báo hai con số

1. Mở `conventions.md` mục 1, đối chiếu từng cột: khách hoạt động, chi phí thu hút, nợ xấu, tỷ lệ thu phí, doanh thu gộp hay thuần.
2. Lấy một ngày, một nhóm nhỏ, đối chiếu tới từng giao dịch hoặc khoản vay. Chênh lệch thường lộ ra ở vài chục dòng đầu.
3. Chốt một định nghĩa, ghi người chịu trách nhiệm và ngày áp dụng; tính lại chuỗi cũ thay vì nối hai chuỗi khác định nghĩa.
