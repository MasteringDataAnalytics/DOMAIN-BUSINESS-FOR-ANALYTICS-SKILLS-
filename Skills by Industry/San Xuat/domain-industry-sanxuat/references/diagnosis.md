# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `oee` là lệnh của `scripts/mfg_metrics.py`.

Mục lục: 1 Dây chuyền không đạt sản lượng · 2 OEE thấp hoặc giảm · 3 Sản lượng tăng mà giá thành không giảm · 4 Biên gộp giảm · 5 Tỷ lệ lỗi, phế phẩm tăng · 6 Giao hàng trễ dù còn công suất · 7 Tồn kho và WIP tăng · 8 Hỏng máy nhiều, chi phí bảo trì tăng · 9 Lỗi từ nhà cung cấp · 10 Đầu tư tự động hóa không thấy hiệu quả · 11 Thiếu tiền dù lãi · 12 Chi phí năng lượng, carbon tăng · 13 Hai nhà máy cùng sản phẩm chênh giá thành · 14 Sự cố an toàn tăng · 15 Hai phòng ban báo hai con số

## 1. Dây chuyền không đạt sản lượng kế hoạch

1. Tìm công đoạn chậm nhất (`diem_nghen`, PT 11). Sản lượng thực bám sát năng lực điểm nghẽn → vấn đề là năng lực, không phải vận hành.
2. Sản lượng thấp hơn năng lực điểm nghẽn → tách OEE tại điểm nghẽn (`oee`, PT 02) thành khả dụng, hiệu suất, chất lượng.
3. Điểm nghẽn thiếu vật tư, chờ công đoạn trước → kế hoạch và tồn đệm (PT 12, 14, 17).

## 2. OEE thấp hoặc giảm

1. Kiểm tra định nghĩa thời gian kế hoạch và chu kỳ lý tưởng trước (`conventions.md` mục 1); hiệu suất trên 100% là dữ liệu sai.
2. **Khả dụng thấp** → dừng máy: xếp hạng nguyên nhân (`pareto`, PT 27); đổi khuôn chiếm lớn thì PT 26, hỏng máy thì PT 09, 28.
3. **Hiệu suất thấp** → dừng ngắn không ghi, chạy chậm; so sổ ca với dữ liệu máy.
4. **Chất lượng thấp** → PT 07, 39 và mục 5.

## 3. Sản lượng tăng mà giá thành không giảm

1. Tách giá thành thành vật tư, nhân công, năng lượng, chi phí chung (PT 32); chi phí cố định trên đơn vị phải giảm khi sản lượng tăng.
2. Vật tư tăng → tách phần do lượng tiêu hao và phần do đơn giá (`chenh_lech_dinh_muc`, PT 18, 21).
3. Nhân công tăng → làm thêm giờ, lương tối thiểu mới, năng suất; nhân công tăng nhanh hơn sản lượng là dấu hiệu chạy quá năng lực.
4. Cỡ lô nhỏ đi do nhiều mã hơn → chi phí thiết lập trên đơn vị tăng (`co_lo`, PT 38).

## 4. Biên lợi nhuận gộp giảm

1. Tách doanh thu và lợi nhuận gộp thành giá, lượng, cơ cấu (`gia_luong_co_cau`) theo sản phẩm.
2. Giá nguyên liệu đầu vào thay đổi → đối chiếu giá mua với giá bán; biên gộp có thể đổi mà nhà máy không thay đổi gì (PT 32).
3. Cơ cấu sang sản phẩm biên thấp, thuế quan hoặc tỷ giá ở thị trường xuất khẩu → tách theo thị trường và lưu thuế theo phiên bản thời gian.

## 5. Tỷ lệ lỗi hoặc phế phẩm tăng

1. Tính FPY từng công đoạn và tỷ lệ đạt xuyên suốt (`fpy`, PT 39); tìm công đoạn tụt nhiều nhất.
2. Xếp hạng loại lỗi (`pareto`, PT 07); đặt cạnh ca, máy, lô vật tư, nhà cung cấp.
3. Lỗi tập trung theo lô vật tư → PT 20; theo máy → bảo trì (PT 09); theo ca → đào tạo, quy trình chuẩn (PT 13).

## 6. Giao hàng trễ dù nhà máy còn công suất

1. Đo lead time theo từng bước, tìm thời gian chờ chiếm phần lớn (PT 04, 29).
2. WIP cao, vòng quay WIP thấp → luồng bị tắc ở một công đoạn (PT 14, 11).
3. Dự báo sai, đổi kế hoạch liên tục → sai số và độ lệch dự báo (`du_bao`, PT 12); cân nhắc MTS hay MTO theo hệ số biến động (PT 40).

## 7. Tồn kho và WIP tăng nhanh hơn doanh thu

1. Tách nguyên vật liệu, WIP, thành phẩm; tính số ngày tồn từng loại (`vong_quay_tien`, PT 06, 14, 16).
2. Thành phẩm tăng → dự báo lệch dương (`du_bao`), MTS cho mã biến động cao (PT 40).
3. Nguyên vật liệu tăng → mua dự trữ đối phó thuế quan, cỡ lô mua tối thiểu, VMI (PT 21, 22).

## 8. Hỏng máy nhiều, chi phí bảo trì tăng

1. Tính MTBF, MTTR theo máy (`mtbf_mttr`, PT 09); MTTR cao thường do chờ phụ tùng (PT 28).
2. Tỷ lệ chi phí bảo trì trên giá trị thay mới tăng đều theo tuổi máy → cân nhắc thay mới (PT 33).
3. Hỏng sau bảo trì → chất lượng bảo trì; hỏng ngẫu nhiên → bảo trì theo tình trạng, dự đoán (PT 28).

## 9. Lỗi đầu vào từ nhà cung cấp

1. Tính PPM theo nhà cung cấp và mặt hàng (PT 20), xu hướng ba đến sáu tháng.
2. So tổng chi phí sở hữu gồm chi phí lỗi (`tco`, PT 21); nhà cung cấp rẻ nhất theo giá có thể đắt nhất theo tổng chi phí.
3. Phụ thuộc một nguồn (`tap_trung`, PT 19) thì cần kế hoạch nguồn thứ hai trước khi siết chất lượng.

## 10. Đầu tư tự động hóa không thấy hiệu quả

1. So với nhóm đối chứng hoặc cùng kỳ đã điều chỉnh sản lượng (`doi_chung`, PT 24).
2. Robot đặt ở công đoạn không phải điểm nghẽn → sản lượng không tăng (`diem_nghen`, PT 11, 25).
3. Tính lại NPV với tiết kiệm thực đo được (`dau_tu`, PT 31).

## 11. Thiếu tiền dù báo lãi

1. Tính DSO, DIO, DPO và chu kỳ tiền mặt (`vong_quay_tien`, PT 35); tìm khoản tăng nhiều nhất.
2. Tách lợi nhuận bất thường (thanh lý, đánh giá lại) khỏi lợi nhuận hoạt động trước khi tính ROIC (`roic`, PT 34).
3. CapEx lớn đang trong giai đoạn vào guồng (PT 31, 08).

## 12. Chi phí năng lượng hoặc carbon tăng

1. Tách giá điện và lượng điện: giá đổi từ 10/5/2025 và từ 1/11/2026, nên chia năm thành các giai đoạn giá (PT 30).
2. Tính cường độ năng lượng và phát thải trên sản phẩm (`nang_luong`); cường độ tăng khi sản lượng thấp hơn công suất là do phần tiêu thụ cố định.
3. Cơ sở thuộc diện hạn ngạch hoặc xuất khẩu sang EU → chênh lệch hạn ngạch và chi phí CBAM (PT 41, 43).

## 13. Hai nhà máy cùng sản phẩm chênh giá thành

1. Chuẩn hóa định nghĩa trước (cùng cách tính OEE, giá thành, phân bổ chi phí chung) (PT 13).
2. So từng khoản: vật tư, nhân công (lương tối thiểu vùng I và vùng IV chênh khoảng 41%), năng lượng, vận chuyển tới khách (PT 46).
3. Giá thành giao tới khách mới là căn cứ phân bổ sản lượng giữa các nhà máy.

## 14. Sự cố an toàn tăng

1. Tính TRIR và ngày nghỉ việc trên 200.000 giờ công (`trir`, PT 47); số tăng có thể do báo cáo đầy đủ hơn.
2. Xếp hạng loại sự cố, khu vực, ca (`pareto`); tìm điểm chung với làm thêm giờ và lao động mới.
3. Không so TRIR với số quốc tế khi dữ liệu Việt Nam có tỷ lệ báo cáo thấp.

## 15. Hai phòng ban báo hai con số cho cùng một chỉ số

1. Đối chiếu định nghĩa ở `conventions.md` mục 1: mẫu số công suất, thời gian kế hoạch, sản phẩm đạt, giá thành thực tế hay định mức.
2. Kiểm tra nguồn: MES theo ngày sản xuất, ERP theo ngày nhập kho, kế toán theo ngày ghi sổ; lệch ở cuối kỳ và hàng sửa lại.
3. Chốt một định nghĩa có người chịu trách nhiệm, ghi vào từ điển chỉ số trước khi dựng tiếp báo cáo.
