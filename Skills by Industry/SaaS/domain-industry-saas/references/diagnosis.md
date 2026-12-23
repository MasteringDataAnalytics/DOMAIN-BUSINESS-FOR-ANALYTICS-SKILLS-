# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau. Tên trong ngoặc như `mrr_bridge` là lệnh của `scripts/saas_metrics.py`.

Mục lục: 1 Khách tăng mà MRR không tăng · 2 MRR nhảy lên xuống bất thường · 3 Churn tăng · 4 NRR giảm · 5 CAC tăng, hoàn vốn dài · 6 Lead nhiều mà ít khách · 7 Dùng thử nhiều mà ít trả phí · 8 Chu kỳ bán dài ra · 9 Biên gộp giảm · 10 Dự báo doanh thu lệch · 11 Gia hạn thấp ở một nhóm · 12 NPS và ticket hỗ trợ xấu đi · 13 Người dùng đăng ký nhưng không dùng · 14 Doanh thu phụ thuộc vài khách lớn · 15 Hai phòng ban báo hai con số

## 1. Số khách tăng nhưng MRR không tăng

1. Dựng cầu MRR (`mrr_bridge`): phần mới có lớn không, hay bị thu hẹp và rời bỏ ăn hết.
2. MRR mới thấp dù nhiều khách → ARPA khách mới giảm: gói rẻ, chiết khấu, khách nhỏ (`gia_luong_co_cau` theo gói, PT 04, 10).
3. Rời bỏ, thu hẹp lớn → sang mục 3, 4.

## 2. MRR nhảy lên xuống bất thường theo tháng

1. Kiểm MRR có đang tính theo tiền thu không. Hợp đồng trả trước năm phải chia đều theo kỳ dịch vụ (`doanh_thu_chua_thuc_hien`, PT 02, 05).
2. Đỉnh trùng tháng gia hạn hàng loạt hoặc chiến dịch cuối năm → `chi_so_mua_vu`.

## 3. Churn tăng

1. Kiểm mẫu số: chỉ khách đầu kỳ, không tính khách mới. Đổi sang cùng kỳ (tháng hoặc năm) trước khi so (`churn`).
2. Khách trả trước năm chỉ rời được ở kỳ gia hạn: đo trên nhóm đến hạn gia hạn (PT 21), không trên toàn bộ khách.
3. Tách theo nhóm bắt đầu (`cohort`): **nhóm mới** rời nhanh → onboarding, đúng khách mục tiêu (PT 30, 31, 20); **nhóm cũ** rời → giá, sản phẩm, cạnh tranh (PT 23, 32).
4. Xếp lý do rời (`pareto`): tách rời bỏ không chủ động (thanh toán thất bại, quên gia hạn) khỏi rời bỏ chủ động.

## 4. NRR giảm

1. Tính NRR, GRR cho nhóm đầu kỳ (`nrr_grr`). GRR giữ mà NRR giảm → mở rộng chậm (PT 06); GRR giảm → rời bỏ, thu hẹp.
2. So theo phân khúc giá trị hợp đồng (PT 22): NRR chung giảm có thể chỉ vì tỷ trọng khách nhỏ tăng.

## 5. CAC tăng, thời gian hoàn vốn dài ra

1. Tính hoàn vốn trên lợi nhuận gộp (`cac_payback`), theo kênh (PT 14, 17).
2. Chi tăng mà khách không tăng → hiệu quả kênh (`magic_number`, PT 16); khách tăng mà ARPA giảm → hoàn vốn dài dù CAC không đổi.
3. Kênh đối tác: chia hoa hồng có được tính vào CAC không (PT 19).

## 6. Lead nhiều mà ít thành khách

1. Phễu theo nguồn lead (`pheu`, PT 13): rơi ở bước đủ điều kiện → nguồn lead sai; rơi ở bước demo, báo giá → sản phẩm, giá, đội bán hàng.
2. Định nghĩa lead đủ điều kiện có đổi giữa các kỳ không.

## 7. Dùng thử, gói miễn phí nhiều mà ít trả phí

1. Tỷ lệ chuyển đổi theo nhóm đăng ký cùng tuần, có hay không cần thẻ khi dùng thử (PT 12, 18).
2. Người đạt mốc kích hoạt có chuyển đổi cao hơn rõ không. Không → mốc kích hoạt chưa đúng; có → tăng tỷ lệ đạt mốc (PT 30, 31, 35).

## 8. Chu kỳ bán hàng dài ra

1. Đo thời gian từng giai đoạn của cơ hội (PT 15). Dài ở giai đoạn pháp lý, mua sắm → khách lớn hơn; dài ở giai đoạn đánh giá → đối thủ, giá.

## 9. Biên lợi nhuận gộp giảm

1. Tách giá vốn: hạ tầng đám mây, chi phí AI theo lượng dùng, hỗ trợ, triển khai (PT 01).
2. Giá vốn tăng nhanh hơn doanh thu ở gói không giới hạn → định giá theo lượng dùng (PT 32).

## 10. Dự báo doanh thu lệch nhiều

1. Đo sai số và độ lệch (`sai_so_du_bao`, PT 09). Lệch một chiều (luôn dự báo cao) → khâu ước xác suất cơ hội; lệch hai chiều → thời điểm ký.
2. Tách RPO, cRPO khỏi phần cần bán mới (`doanh_thu_chua_thuc_hien`, PT 07).

## 11. Gia hạn thấp ở một nhóm khách

1. Tỷ lệ gia hạn theo nhóm đến hạn (PT 21), đặt cạnh mức sử dụng 90 ngày trước kỳ gia hạn (PT 33, 34) và chiết khấu năm đầu (`chiet_khau`, PT 10).

## 12. NPS giảm, ticket hỗ trợ tăng

1. Tách ticket theo chủ đề (`pareto`) và theo phiên bản phát hành; giải quyết ngay lần đầu (PT 25, 28).
2. NPS theo vai trò người trả lời: người dùng cuối và người ký hợp đồng thường khác nhau (PT 26).

## 13. Người dùng đăng ký nhưng không dùng

1. Phễu onboarding (`pheu`, PT 31) và thời gian tới giá trị đầu tiên (PT 30). Rơi ở bước tích hợp dữ liệu → PT 29.

## 14. Doanh thu phụ thuộc vài khách lớn

1. Tỷ trọng khách lớn nhất, top 10 và HHI (`tap_trung`, PT 08), đặt cạnh lịch gia hạn của các khách đó.

## 15. Hai phòng ban báo hai con số

Kiểm theo thứ tự: MRR theo kỳ dịch vụ hay tiền thu; có tính gói miễn phí, khách dùng thử, tài khoản nội bộ không; đơn vị khách (công ty hay tài khoản); kỳ chốt; churn theo khách hay doanh thu; VAT, chiết khấu có bị trừ không. Ghi định nghĩa đã chốt vào từ điển chỉ số (`conventions.md` mục 1).
