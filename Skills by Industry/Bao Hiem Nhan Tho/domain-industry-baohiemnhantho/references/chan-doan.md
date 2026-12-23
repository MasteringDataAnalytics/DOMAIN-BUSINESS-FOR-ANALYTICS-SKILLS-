# Chẩn đoán: từ triệu chứng tới nguyên nhân

Mở file này khi câu hỏi là một hiện tượng ("sao duy trì giảm") hoặc khi rà soát cả doanh nghiệp. Mỗi mục có phép thử tách nguyên nhân: làm phép thử trước, vì cùng một triệu chứng có thể cần hai cách xử lý ngược nhau.

Mục lục: 1 Duy trì giảm · 2 Mất hiệu lực năm đầu cao · 3 Hủy hợp đồng tăng · 4 Hợp đồng mới tăng mà phí giảm · 5 Tổng phí đi ngang · 6 Kênh ngân hàng kém · 7 Lợi nhuận giảm dù phí tăng · 8 Dự phòng thiếu · 9 Tử vong vượt giả định · 10 Tỷ lệ chi trả sản phẩm sức khỏe cao · 11 Tỷ lệ an toàn vốn giảm · 12 Tỷ lệ chi phí tăng · 13 Chi trả chậm, khiếu nại · 14 Chiến dịch giữ chân không hiệu quả · 15 Hai báo cáo ra hai số · Rà soát toàn doanh nghiệp · Câu hỏi phỏng vấn

## 1. Duy trì 13 tháng giảm

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Hai kỳ có cùng định nghĩa (theo phí hay số hợp đồng, có loại hủy 21 ngày không), nhóm phát hành đã đủ 13 tháng chưa? | Khác thì tính lại trước, chưa có gì để giải thích | `dinh-nghia-va-du-lieu.md` |
| Tách cơ cấu: từng kênh giảm, hay kênh vốn duy trì thấp bán nhiều hơn? (lệnh `co_cau`) | Do cơ cấu thì không kênh nào xấu đi; câu hỏi chuyển sang chiến lược kênh | PT 05, 31 |
| Rơi dồn vào kỳ phí thứ hai hay rải đều các tháng? | Kỳ phí thứ hai: tư vấn, khả năng chi trả. Rải đều: thu phí, đóng phí tháng | PT 01, 02 |
| Dồn vào vài đại lý, chi nhánh, hoặc hợp đồng mồ côi? | Chất lượng bán hoặc thiếu người phục vụ, không phải vấn đề sản phẩm | PT 05 |
| Phí trên thu nhập khai báo của nhóm rời đi cao hơn nhóm ở lại? | Bán quá khả năng chi trả | PT 01 |

## 2. Mất hiệu lực năm đầu cao

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Khách chưa từng đóng kỳ thứ hai? | Khách không hiểu hoặc không muốn sản phẩm ngay từ đầu | PT 32 |
| Ngày bán có nằm gần ngày giải ngân khoản vay không? | Nghi ép mua; chuyển tuân thủ xem trước khi bàn chuyện giữ chân | PT 32 |
| Khách trích nợ tự động ở lại nhiều hơn hẳn khách tự đóng, trong cùng nhóm? | Vấn đề có thể là quên và bất tiện, sửa rẻ; thử nghiệm có đối chứng để chắc | PT 39 |

## 3. Hủy hợp đồng tăng

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Nhóm hủy có vừa hết thời gian tính phí hủy không? | Tăng theo lịch, dự báo được, chưa phải bất thường | PT 04 |
| Chênh lệch giữa lãi suất tiền gửi và lãi suất công bố có tăng không? | Khách so sánh lợi suất: xem lại lãi suất công bố | PT 17 |
| Khách hủy có khoản vay lớn trước đó không? | Khó khăn tài chính: đề nghị giảm số tiền bảo hiểm, rút một phần | PT 49 |
| Kịch bản hủy tăng 50% có vượt nguồn thanh khoản không? (lệnh `thanh_khoan`) | Báo ngay đầu tư và quản trị rủi ro | PT 04, 29 |

## 4. Số hợp đồng mới tăng nhưng phí khai thác mới giảm

Chạy `tang_phi` để tách phần do số hợp đồng và phần do phí bình quân. Sau đó xem phí bình quân giảm vì cơ cấu (tử kỳ tăng tỷ trọng, PT 15) hay vì từng sản phẩm bán mức phí thấp hơn. Do cơ cấu thì chưa chắc xấu: so biên và giá trị hợp đồng mới (PT 14), đừng chỉ so phí. Toàn thị trường 9 tháng 2026 cũng có hiện tượng này.

## 5. Tổng phí đi ngang

Tách phí năm đầu, phí tái tục, phí đóng một lần (PT 22). Tổng phí đi ngang nhờ tái tục trong khi phí năm đầu giảm là cảnh báo cho vài năm tới. Phí tái tục giảm là tín hiệu muộn của duy trì kém ở các kỳ phát hành trước (PT 02).

## 6. Kênh ngân hàng kém

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Phễu rơi nhiều nhất ở bước nào? (lệnh `pheu`) | Trước tư vấn: thiếu người, thiếu lịch hẹn. Sau phát hành: chất lượng bán | PT 32 |
| So với duy trì kỳ vọng theo cơ cấu sản phẩm, tuổi, phí của chính kênh đó | Vẫn thấp hơn: cách bán. Bằng nhau: khách hàng và sản phẩm | PT 05 |
| Chi phí cho một đồng phí còn lại ở tháng 13 (lệnh `kenh`) | Chi phí thấp có thể bù duy trì thấp; phải tính cả giá trị hợp đồng mới trước khi kết luận | PT 31 |

## 7. Lợi nhuận giảm dù phí tăng

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Phí tăng nhờ bán mới? | Khoản lỗ năm đầu của hợp đồng mới, có thể lành mạnh; xem năm hoàn vốn | PT 11 |
| Tăng ở sản phẩm biên thấp? (lệnh `co_cau_san_pham`) | Vấn đề cơ cấu sản phẩm | PT 15 |
| Chênh lệch giữa lợi suất quỹ và lãi suất công bố hẹp lại? | Vấn đề đầu tư và lãi suất công bố | PT 17, 29 |
| Chi phí khai thác hoãn lại phải ghi giảm? | Gốc thường là duy trì kém | PT 37, 02 |

## 8. Dự phòng thiếu

Chạy `du_phong` ở cấp sản phẩm trước khi nhìn tổng, vì phần dư của sản phẩm này che phần thiếu của sản phẩm khác. Sau đó đổi từng giả định một (lãi suất, duy trì, tử vong, chi phí) để thấy giả định nào gây ra. Do lãi suất thì hướng xử lý là kỳ hạn tài sản (PT 29) và quyền lợi đảm bảo (PT 09); do duy trì, tử vong thì cập nhật giả định (PT 02, 08).

Lưu ý chiều của duy trì: khách ở lại lâu hơn làm tăng nghĩa vụ ở sản phẩm có đảm bảo cao nhưng lại tốt cho sản phẩm có lãi. Đừng mặc định duy trì tăng là tốt cho mọi khối.

## 9. Tử vong vượt giả định

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Khoảng tin cậy có chứa 100% không? (lệnh `ae`) | Có: chưa đủ số ca, cộng dồn 3-5 năm | PT 13 |
| Theo số tiền cao mà theo số ca bình thường? | Vài hợp đồng lớn; xem mức giữ lại tái bảo hiểm | PT 34 |
| Dồn vào 2 năm đầu hợp đồng? | Nghi kê khai sai hoặc chọn lựa bất lợi, xem thẩm định | PT 41 |
| Dồn vào một năm? | Sự kiện đặc biệt, tách khỏi xu hướng | PT 08 |

## 10. Tỷ lệ chi trả sản phẩm sức khỏe cao

Cộng yêu cầu đang xử lý rồi mới so kỳ gần nhất (lệnh `boi_thuong`). Tách tăng do số ca và do chi phí mỗi ca: do số ca thì xem tuổi, năm hợp đồng, chọn lựa bất lợi (PT 18, 19); do chi phí mỗi ca thì xem bệnh viện, loại điều trị, giá y tế. Trước khi tăng phí, ước tính ai sẽ rời đi (PT 06): khách khỏe rời trước sẽ làm tỷ lệ chi trả tăng tiếp.

## 11. Tỷ lệ an toàn vốn giảm

Tách tử số và mẫu số: vốn khả dụng giảm (lỗ, cổ tức, tài sản mất giá) hay vốn yêu cầu tăng (bán sản phẩm tốn vốn, tăng tài sản rủi ro). Rồi xem rủi ro nào chiếm nhiều nhất (lệnh `von`), kịch bản nào phá ngưỡng (`kich_ban`), sản phẩm nào dùng nhiều vốn mà sinh lời dưới chi phí vốn (`roac`). Mở PT 23, 25, 26, 27.

## 12. Tỷ lệ chi phí tăng

Xem mẫu số trước: phí giảm thì tỷ lệ tăng dù chi phí không đổi. Kế tiếp kiểm tra khóa phân bổ có đổi giữa hai kỳ không. Chỉ khi hai điều này đã loại mới bàn cắt chi phí. Sản phẩm phí nhỏ có tỷ lệ cao tự nhiên, nên xem thêm chi phí mỗi hợp đồng. Mở PT 42, 43.

## 13. Chi trả chậm, khiếu nại

Đo từ ngày khách nộp lần đầu, không từ ngày đủ hồ sơ. Dùng trung vị và phân vị 90. Chạy `pareto` lý do chậm. Lý do nằm ở chứng từ và kê khai thì sửa ở khâu bán và hướng dẫn, tăng nhân sự không giúp nhiều (PT 40). Với khiếu nại bị từ chối chi trả vì không kê khai bệnh, nghe lại ghi âm tư vấn trước khi kết luận khách gian dối.

## 14. Chiến dịch giữ chân "hiệu quả" mà duy trì chung không đổi

Thường vì không có nhóm đối chứng, hoặc chiến dịch chọn sẵn khách sẽ ở lại. Chia ngẫu nhiên, đo bằng `thu_nghiem`, chạy đủ một chu kỳ phí (PT 39). Dồn nguồn lực vào khách có thể đổi quyết định nhờ được gọi, chưa chắc là khách có điểm rủi ro cao nhất.

## 15. Hai báo cáo ra hai số

Đối chiếu theo thứ tự: định nghĩa trạng thái, theo phí hay số hợp đồng, ngày phát hành hay ngày hiệu lực, có loại hủy 21 ngày không, xử lý khôi phục, thời điểm chốt số, phạm vi sản phẩm và kênh. Với số thị trường, xem mục Nguồn mâu thuẫn trong `boi-canh-viet-nam.md`.

## Rà soát toàn doanh nghiệp

Không cần làm đủ 49 phân tích. Thứ tự gợi ý cho một đợt 6-8 tuần:

| Giai đoạn | Mục đích | Phân tích |
|---|---|---|
| 1. Kiểm tra nền (tuần 1-2) | Hợp đồng, phí, trạng thái có khớp giữa các hệ thống không | Mục 6 của `dinh-nghia-va-du-lieu.md`, PT 22 |
| 2. Rủi ro phải xử lý ngay (tuần 2) | Thanh khoản, vốn, dự phòng, bán sai quy định | 04, 07, 23, 24, 32 |
| 3. Giá trị đi đâu (tuần 3-4) | Biến động giá trị, sản phẩm, kênh | 14, 15, 31, 26 |
| 4. Khâu yếu của vòng đời hợp đồng (tuần 4-6) | Bán, thẩm định, duy trì, chi trả | 01, 02, 05, 41, 40, 42 |
| 5. Đào sâu 1-2 khâu yếu nhất (tuần 6-7) | Nguyên nhân và cách sửa | Theo các mục triệu chứng ở trên |
| 6. Tổng hợp (tuần 8) | Ưu tiên, người phụ trách, chỉ số đo lại | Kết quả các bước trên |

Dữ liệu cần xin trước: bản chốt hợp đồng cuối tháng 36 tháng, sự kiện hợp đồng có ngày hiệu lực và lý do, lịch sử kỳ phí, thù lao theo kênh, hồ sơ quyền lợi 24 tháng, giả định định phí theo phiên bản, danh mục tài sản có kỳ hạn, chi phí theo trung tâm chi phí. Tất cả thay tên bằng mã.

## Câu hỏi phỏng vấn theo vai trò

| Vai trò | Câu hỏi |
|---|---|
| Ban điều hành | Ba rủi ro lớn nhất hai năm tới là gì (hỏi riêng từng người)? Quyết định nào năm qua đã đổi nhờ dữ liệu? |
| Trưởng kênh | Mười đại lý hoặc chi nhánh duy trì thấp nhất là ai, đã làm gì với họ? Thưởng trả theo doanh số hay theo duy trì? |
| Chuyên gia tính toán | Giả định nào lệch thực tế nhiều nhất, đã bao lâu chưa cập nhật? |
| Giải quyết quyền lợi | Loại hồ sơ nào hay bị trả lại, thiếu giấy tờ gì? |
| Thẩm định | Quy tắc nào từ chối nhiều nhất, có ai kiểm tra quy tắc đó còn đúng không? |
| Đầu tư | Khối sản phẩm nào khó tìm tài sản đủ dài? Lần gần nhất phải bán tài sản sớm là khi nào? |
| Tài chính | Khóa phân bổ chi phí đổi lần cuối khi nào? Kế toán và định phí lệch nhau ở đâu? |
| Đại lý, nhân viên ngân hàng | Khách hay hiểu sai điều gì nhất? Vì sao khách không đóng kỳ thứ hai? |
