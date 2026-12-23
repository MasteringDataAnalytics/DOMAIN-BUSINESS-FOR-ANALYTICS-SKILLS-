# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `thi_phan` là lệnh của `scripts/securities_metrics.py`. Mọi hướng xử lý dành cho doanh nghiệp, không phải khuyến nghị mua bán.

Mục lục: 1 Doanh thu môi giới giảm nhanh hơn thị trường · 2 Tài khoản tăng mà giao dịch, doanh thu không tăng · 3 Thị phần giảm · 4 Khách hoặc tài sản rời đi · 5 Chi nhiều cho khách mới mà không thấy lãi · 6 Dư nợ margin tăng mà lợi nhuận không tăng · 7 Lo giải chấp khi thị trường giảm · 8 Tỷ lệ vốn khả dụng giảm · 9 AUM thay đổi mà không rõ vì sao · 10 Quỹ bị rút ròng kéo dài · 11 Quỹ thua chỉ số tham chiếu · 12 ETF lệch khỏi chỉ số · 13 Lợi nhuận hoặc ROE giảm dù doanh thu giữ nguyên · 14 Chi phí tăng nhanh hơn thu nhập · 15 Tự doanh lỗ vượt giới hạn · 16 Quá nhiều cảnh báo giao dịch bất thường · 17 Khách kêu không đặt được lệnh, NAV công bố trễ hoặc sai · 18 Hai phòng ban báo hai con số

## 1. Doanh thu môi giới giảm nhanh hơn thị trường

1. Tách thay đổi thành **thị trường, thị phần, mức phí** (`doanh_thu_moi_gioi`). Phần thị trường nằm ngoài tầm kiểm soát; hai phần còn lại là việc của công ty.
2. **Thị phần âm** → sang mục 3 (PT 06).
3. **Mức phí âm** → giảm biểu phí, ưu đãi có thời hạn, hay cơ cấu nghiêng về khách lớn phí thấp (PT 07). Tính tỷ suất phí riêng từng phân khúc: phí từng phân khúc không đổi mà phí chung giảm là do cơ cấu.
4. Phí giảm mà thị phần vẫn giảm → chương trình ưu đãi không giữ được khách; đối chiếu ngày áp dụng với đường thị phần.

## 2. Tài khoản tăng mà giao dịch hoặc doanh thu không tăng

1. Chia ba nhóm loại trừ nhau: hoạt động, giữ tài sản, ngủ (`trang_thai_tai_khoan`, PT 02). Doanh thu đi theo số khách hoạt động.
2. Số hoạt động đi ngang, mở mới nhiều → xem phễu kích hoạt (`pheu`, PT 01): rơi ở eKYC, ở bước nộp tiền hay ở lệnh đầu tiên.
3. Tách theo kênh và chiến dịch: tài khoản mở để nhận quà có tỷ lệ kích hoạt thấp hẳn.
4. Khách hoạt động vẫn tăng mà doanh thu giảm → tài sản mỗi khách hoặc vòng quay giảm (`vong_quay`, PT 05, 08).

## 3. Thị phần giảm

1. Kiểm tra mẫu số trước: hai chiều, cùng sàn, cùng phạm vi thỏa thuận, đã loại tự doanh (`thi_phan`). Một giao dịch thỏa thuận lớn ở kỳ trước đủ tạo ra mức "giảm" giả.
2. Tách theo **khách mới, khách cũ giao dịch ít đi, khách rời đi** (PT 06). Thị phần đã loại ảnh hưởng thị trường chung, nên khách cũ giao dịch ít đi nghĩa là giảm nhiều hơn khách của công ty khác.
3. Khách cũ giao dịch ít đi → phân khúc nào giảm vòng quay mạnh nhất (PT 08), có trùng sự cố hệ thống (PT 29), thay đổi hạn mức margin (PT 10) hay môi giới nghỉ việc (PT 05) không.
4. Khách rời đi → mục 4.

## 4. Khách hoặc tài sản rời đi

1. Đo hai lớp: số khách ngừng hoạt động và tài sản ròng dịch chuyển (PT 04). Ít khách rời mà tài sản mất nhiều là chuyện của vài khách lớn.
2. Tài sản còn mà không giao dịch → khách đang chờ, không phải rời bỏ; sang mục 2.
3. Vẽ đường duy trì theo nhóm kích hoạt cùng quý (`duy_tri`). Rơi ở quý đầu là vấn đề đón khách mới; rơi đều là vấn đề phí, lãi vay, ứng dụng, tư vấn.
4. So nhóm có và không có người chăm sóc **trong cùng mức tài sản**, nếu không chênh lệch chỉ phản ánh khách lớn được chăm sóc nhiều hơn.

## 5. Chi nhiều cho khách mới mà không thấy lãi

1. Tính CAC trên **khách kích hoạt**, không trên tài khoản mở mới (`clv_cac`, PT 03). Đổi mẫu số thường làm thứ tự kênh đảo lại.
2. CLV thấp do đóng góp thấp hay do giữ chân thấp: thử thay từng biến để xem biến nào kéo tỷ lệ xuống.
3. CLV tính bằng dữ liệu năm sôi động → tính lại bằng bình quân năm tốt và năm xấu trước khi tăng ngân sách.

## 6. Dư nợ margin tăng mà lợi nhuận không tăng

1. Tách lợi suất cho vay, chi phí vốn, dự phòng (`bien_lai_margin`, PT 11).
2. **Lợi suất giảm** → dư nợ ưu đãi lãi thấp tăng tỷ trọng; tính riêng phần dư nợ ưu đãi.
3. **Chi phí vốn tăng** → vay ngắn hạn được tính lại lãi nhanh hơn lãi cho vay. Chạy độ nhạy một điểm phần trăm.
4. **Dự phòng tăng** → sang tập trung theo mã (`tap_trung`, PT 12).
5. Biên lãi giữ nguyên mà ROE vẫn giảm → vốn mới tăng nhanh hơn lợi nhuận (mục 13).

## 7. Lo giải chấp khi thị trường giảm

1. Đọc ba thước đo cùng lúc: dư nợ trên vốn chủ (`du_dia_margin`), dư nợ theo số phiên thanh khoản (`margin_tren_thanh_khoan`), tỷ trọng theo mã (`tap_trung`). Một thước đo đẹp không bù được hai thước đo xấu (PT 10, 12).
2. Chạy kịch bản 5, 10, 15, 20% theo từng tài khoản, có beta (`goi_ky_quy`, PT 13). Tìm mốc mà tỷ lệ dư nợ bị gọi tăng nhanh nhất; kế hoạch phải kích hoạt **trước** mốc đó.
3. So lượng cần bán với số phiên bán được từng mã (`so_phien_ban`), kèm kịch bản thanh khoản giảm một nửa. Tỷ trọng cao và bán chậm thì ưu tiên trước.
4. Khách của công ty hỏi về tài khoản riêng của họ: giải thích cách tính tỷ lệ ký quỹ và ngưỡng, không gợi ý bán mã nào.

## 8. Tỷ lệ vốn khả dụng giảm

1. Tử số hay mẫu số: vốn khả dụng giảm (lỗ, tài sản kém thanh khoản bị loại, chia cổ tức) hay giá trị rủi ro tăng (`an_toan_von`, PT 14).
2. Rủi ro tăng → thị trường (tự doanh, PT 27), thanh toán (cho vay, đối tác) hay hoạt động. Mảng nào chiếm nhiều nhất thì giảm mảng đó tác động nhanh nhất.
3. Chuỗi số đi qua 15/12/2025 → tính lại quý cũ theo hệ số mới trước khi gọi là giảm.

## 9. AUM thay đổi mà không rõ vì sao

1. Tách **dòng tiền ròng** và **biến động thị trường** theo từng quỹ (`phan_ra_aum`, PT 15). AUM tăng cùng tăng trưởng hữu cơ âm là khách đang rời đi trong lúc giá che lại.
2. Tách AUM quỹ và AUM ủy thác; một hợp đồng ủy thác lớn đủ làm lệch cả bức tranh.
3. Loại chuyển đổi giữa các quỹ trong cùng công ty; lợi tức chia bằng tiền ghi dòng riêng.
4. Dòng tiền âm → mục 10. Biến động thị trường âm hơn chỉ số → mục 11.

## 10. Quỹ bị rút ròng kéo dài

1. Tiền vào giảm hay tiền ra tăng: hai chuyện khác nhau (PT 16, 17).
2. Tách theo loại quỹ, kênh, thời gian nắm giữ. Rút dồn ở nhà đầu tư nắm dưới 12 tháng mua qua một đợt khuyến mại là vấn đề chất lượng dòng tiền vào, không phải hiệu suất.
3. Loại vài giao dịch lớn rồi xem lại; dòng tiền một tổ chức có thể chi phối cả quỹ.
4. So với hiệu suất quỹ và lãi suất tiền gửi trễ một tới ba tháng. Cùng một nhóm khách chuyển từ quỹ cổ phiếu sang quỹ trái phiếu thì công ty chưa mất khách.
5. Song song, kiểm tra quỹ còn đủ tài sản dễ bán (`thanh_khoan_quy`, PT 17). Dưới 1 lần thì đây là việc khẩn, làm trước phần tìm nguyên nhân.
6. Dòng tiền định kỳ: đo tỷ lệ duy trì và tách kế hoạch lỗi thanh toán khỏi khách tự dừng (`duy_tri`, PT 18).

## 11. Quỹ thua chỉ số tham chiếu

1. Kiểm tra phép so trước: lợi nhuận theo thời gian (`twr`), chỉ số có cổ tức, cùng ngày đầu và cuối, sau phí (PT 19). Nhiều trường hợp "thua" thu hẹp đáng kể ở bước này.
2. Phân rã thành phân bổ ngành, chọn cổ phiếu, tiền mặt, phí (`phan_ra_hieu_suat`, PT 20).
3. Phân bổ âm vì chỉ số dồn vào vài mã rất lớn mà quỹ bị giới hạn tỷ trọng → phần thua mang tính cấu trúc, cần giải thích cho nhà đầu tư.
4. Xem ba và năm năm, cùng biến động và mức sụt giảm (`rui_ro_quy`, PT 21). Một năm nói rất ít về năng lực.
5. Kết luận dừng ở "phần thua đến từ quyết định nào"; không suy ra nên mua hay bán quỹ.

## 12. ETF lệch khỏi chỉ số

1. Tách **chênh lệch** (mất bao nhiêu) và **sai số** (bám đều hay thất thường) (`bam_chi_so`, PT 22).
2. Chênh lệch âm đều, xấp xỉ mức phí → bình thường. Âm nhiều hơn phí → tiền mặt, danh mục thay thế, chi phí giao dịch khi cơ cấu.
3. Sai số cao → ngày nào lệch nhiều nhất: ngày cơ cấu chỉ số, ngày chốt quyền, ngày có lô phát hành hay mua lại lớn.
4. Giá trên sàn xa NAV → thanh khoản tạo lập, không phải lỗi quản lý danh mục.

## 13. Lợi nhuận hoặc ROE giảm dù doanh thu giữ nguyên

1. Tách ROE thành biên, vòng quay tài sản, đòn bẩy (`roe_dupont`, PT 26). Xem cả ROE nếu đòn bẩy giữ như cũ: đòn bẩy tăng thường che mức giảm thật.
2. **Biên giảm** → cơ cấu doanh thu nghiêng sang nguồn tốn vốn (PT 23), lãi vay tăng (PT 11), chi phí tăng (mục 14).
3. **Vòng quay giảm** → tài sản tăng mà doanh thu không theo; vốn mới huy động đang chờ hay đang cho vay với biên lãi thấp.
4. Lãi tự doanh chưa thực hiện chiếm phần lớn lợi nhuận → tách ra và xem bản còn lại.

## 14. Chi phí tăng nhanh hơn thu nhập

1. Thống nhất mẫu số: thu nhập thuần sau lãi vay và chi phí trực tiếp (`cir`, PT 25).
2. Chia cố định và biến đổi. Biến đổi tăng theo doanh số là bình thường; cố định tăng khi thu nhập giảm mới là vấn đề.
3. Công ty quản lý quỹ: xem thêm doanh thu trên AUM và hoa hồng trả đại lý (`phi_quy`, PT 24); tỷ trọng ủy thác tăng làm phí bình quân giảm dù biểu phí không đổi.

## 15. Tự doanh lỗ vượt giới hạn

1. Đếm số lần vượt so với kỳ vọng của mô hình (`var_lich_su`, PT 27). Với VaR 99%, khoảng 2-3 lần trong 250 phiên là bình thường.
2. Vượt một lần do một mã → giới hạn theo mã bị buông lỏng. Vượt nhiều lần rải rác → mô hình cần hiệu chỉnh.
3. Kiểm tra dữ liệu giá: trái phiếu ít giao dịch và biên độ giá làm VaR thấp giả tạo.

## 16. Quá nhiều cảnh báo giao dịch bất thường

1. Tính phễu cảnh báo, sau lọc, điều tra, báo cáo (`pheu`, PT 28). Rơi nhiều ở bước lọc tự động là quy tắc quá rộng.
2. Xếp hạng quy tắc theo số cảnh báo sai (`pareto`), chỉnh từng quy tắc rồi **chạy lại trên dữ liệu cũ** để chắc các vụ thật vẫn được phát hiện.
3. Theo dõi tỷ lệ bỏ sót song song; siết ngưỡng làm đẹp tỷ lệ đúng nhưng có thể tăng bỏ sót.

## 17. Khách kêu không đặt được lệnh, NAV công bố trễ hoặc sai

1. Lệnh: tính độ sẵn sàng theo phút trong phiên và xếp hạng nguyên nhân (`do_san_sang`, PT 29). Tách lỗi phía sở giao dịch; hệ thống chậm quá ngưỡng cũng tính là gián đoạn.
2. Dồn ở đầu phiên → năng lực xử lý; trùng ngày cập nhật phiên bản → quy trình triển khai.
3. NAV: đo thời gian từng bước, phân loại lỗi theo giá, sự kiện doanh nghiệp, phí, giao dịch ghi thiếu (`pareto`, PT 30). Quỹ trái phiếu yếu ở nhiều chỉ số cùng lúc thường do giá nhập tay.

## 18. Hai phòng ban báo hai con số cho cùng một chỉ số

1. Đối chiếu ở `conventions.md` mục 1: 30 hay 90 ngày, một chiều hay hai chiều, có ứng trước tiền bán không, AUM hay NAV, số cuối kỳ hay bình quân.
2. Kiểm tra nguồn: lõi chứng khoán ghi theo ngày giao dịch, kế toán ghi theo ngày hạch toán; số lệch nhau ở cuối kỳ là bình thường nếu giải thích được.
3. Chốt một định nghĩa có người chịu trách nhiệm, ghi vào từ điển chỉ số trước khi dựng tiếp báo cáo.
