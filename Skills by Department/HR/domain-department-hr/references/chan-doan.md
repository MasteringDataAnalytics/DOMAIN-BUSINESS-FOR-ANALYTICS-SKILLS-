# Chẩn đoán: từ triệu chứng tới nguyên nhân

Mở file này khi câu hỏi là một hiện tượng ("sao nghỉ việc tăng") hoặc khi audit cả phòng Nhân sự. Mỗi mục có phép thử tách nguyên nhân: làm phép thử trước, vì cùng một triệu chứng có thể cần hai cách xử lý ngược nhau.

Mục lục: 1 Tuyển nhiều mà không tăng người · 2 Nghỉ việc tăng · 3 Người giỏi rời đi · 4 Người mới nghỉ sớm · 5 Tuyển chậm · 6 Ứng viên từ chối · 7 Chi phí nhân sự tăng · 8 Làm thêm nhiều · 9 Vắng mặt cao · 10 Khối xếp loại cao mà kết quả kém · 11 Chênh lệch nam nữ · 12 Lương sai, khiếu nại · 13 Gắn kết thấp · 14 Hai báo cáo ra hai số · 15 Đào tạo nhiều mà vẫn thiếu kỹ năng · 16 Tai nạn · 17 Công cụ AI, hệ thống mới không ai dùng · 18 Phúc lợi · 19 Sau tái cơ cấu · Audit cả phòng · Câu hỏi phỏng vấn

## 1. Tuyển nhiều mà headcount không tăng

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Lập cầu nối theo khối: tuyển bù chiếm bao nhiêu trong số tuyển? | Trên một nửa là tuyển bù thì vấn đề là nghỉ việc, không phải năng lực tuyển | PT 01, 18 |
| So tuyển thực tế với kế hoạch và nghỉ thực tế với kế hoạch | Chênh lệch nằm ở tuyển thì xem phễu; nằm ở nghỉ thì xem nhóm E | PT 36, 06 |
| Bao nhiêu người nghỉ có thâm niên dưới 12 tháng? | Tỷ trọng lớn nghĩa là đang tuyển rồi mất, xem hội nhập và nguồn tuyển | PT 10, 08 |

## 2. Tỷ lệ nghỉ việc tăng

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Hai kỳ có cùng định nghĩa, cùng mẫu số, cùng độ dài không? Có rơi vào mùa sau Tết không? | Khác thì tính lại trước, chưa có gì để giải thích | PT 18, `dinh-nghia-va-du-lieu.md` |
| Tách cơ cấu: tỷ lệ từng khối đổi, hay khối vốn nghỉ nhiều phình ra? (lệnh `co_cau`) | Do cơ cấu thì không khối nào xấu đi | PT 18, 05 |
| Loại nào tăng: tự nghỉ, công ty cho nghỉ, nghỉ hưu? | Chỉ tự nghỉ và nghỉ đáng tiếc mới cần chương trình giữ chân | PT 18 |
| Cắt tự nghỉ theo thâm niên, quản lý, vị trí trong dải lương, so với người ở lại | Dưới 1 năm: tuyển và hội nhập. 1-3 năm: lộ trình, lương. Dồn vào vài quản lý: năng lực quản lý | PT 19, 10, 25 |
| Mức tăng có vượt dao động ngẫu nhiên không? (lệnh `so_ty_le`) | Khối nhỏ chênh vài người chưa phải xu hướng | PT 18 |

## 3. Người giỏi rời đi

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Tỷ lệ tự nghỉ của người hiệu suất cao so với phần còn lại, trên headcount của chính nhóm đó | Chênh ít trên nhóm nhỏ thì nói "chưa giữ người giỏi tốt hơn", không nói "mất người giỏi nhanh hơn" | PT 15 |
| So người giỏi đã nghỉ và còn ở lại: compa-ratio, thời gian chờ thăng chức, quản lý trực tiếp | Khác biệt lớn nhất là giả thuyết đầu tiên | PT 25, 04, 02 |
| Mức tăng lương loại cao nhất và loại đạt chênh bao nhiêu? | Chênh ít nghĩa là hệ thống lương không thưởng người giỏi | PT 25, 14 |
| Xếp loại cao có quá rộng không? | Quá nhiều người "giỏi" thì chỉ số này mất nghĩa, hiệu chỉnh trước | PT 14 |

## 4. Người mới nghỉ sớm

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Nghỉ dồn trong 30-90 ngày hay tháng 6-12? | Sớm: kỳ vọng sai khi tuyển, kèm cặp kém. Muộn: lương, lộ trình | PT 10 |
| Khác nhau theo nguồn tuyển? | Đổi kênh theo chi phí cho một người ở lại | PT 08 |
| Khác nhau theo quản lý, theo tầm quản lý, theo ca? | Thiếu tổ trưởng kèm người | PT 02, 29 |

## 5. Tuyển chậm

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Chia thời gian theo đoạn: duyệt yêu cầu, sàng lọc, phỏng vấn, duyệt lời mời, chờ trả lời, chờ vào làm | Đoạn nội bộ dài thì sửa quy trình | PT 07 |
| Số hồ sơ cho một yêu cầu có đủ không? | Ít hồ sơ: thị trường khan hiếm, tin tuyển, khung lương | PT 06, 25 |
| Báo cáo có tính cả yêu cầu đang mở không? | Chỉ tính yêu cầu đã lấp sẽ đẹp giả; dùng `song_sot` | PT 07 |

## 6. Ứng viên từ chối lời mời

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Đã loại lời mời đang chờ khỏi mẫu số chưa? | Chưa loại thì tỷ lệ thấp giả | PT 09 |
| Khối bị từ chối nhiều có compa-ratio thấp không? | Thấp: vấn đề lương | PT 25 |
| Ứng viên có được báo kết quả đúng hẹn không? | Im lặng lâu làm mất ứng viên trước cả khi có lời mời | PT 47 |
| Compa-ratio cao mà vẫn bị từ chối? | Xem số ngày từ vòng cuối tới lời mời: nghi vấn là tốc độ | PT 07 |

## 7. Chi phí nhân sự tăng nhanh hơn doanh thu

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Tách do thêm người và do đơn giá (lệnh `chi_phi_nhan_su`) | Do người: xem năng suất, tuyển bù. Do đơn giá: xem tăng lương, cơ cấu cấp bậc, làm thêm | PT 26, 01 |
| Đơn giá tăng vì tăng lương hay vì tỷ trọng nhóm lương cao tăng? | Hai việc khác nhau, chỉ một việc thuộc chính sách lương | PT 26, 25 |
| Chi phí lao động bên ngoài đang nằm ở đâu? | Nằm ở mua ngoài thì tỷ lệ báo cáo bị thấp giả | PT 11 |
| Doanh thu giảm hay chi phí tăng? | Tỷ lệ tăng do mẫu số thì câu hỏi thuộc kinh doanh | PT 26 |

Đề xuất "đóng băng tuyển dụng" chỉ tác động phần do thêm người. Nêu rõ phần này chiếm bao nhiêu trước khi ủng hộ.

## 8. Làm thêm nhiều, vượt trần

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Ngành của công ty thuộc trần 200 hay 300 giờ? Có kiểm tra trần ngày và trần 40 giờ mỗi tháng không? | Xác định trần trước khi đếm người vượt | PT 29 |
| Xem phân phối theo người, không chỉ bình quân | Bình quân dưới trần vẫn có người vượt | PT 29 |
| Bao nhiêu giờ là bù vắng đột xuất? | Phần nhỏ: giảm vắng mặt không đủ, xem vị trí trống và kế hoạch sản xuất | PT 28, 36 |
| So số người cần với số người đang xếp theo từng ca (lệnh `xep_ca`) | Tổng đủ mà có ca thiếu: chuyển người giữa các ca, chưa tuyển thêm | PT 44 |
| Giờ dồn vào vài người hay trải đều? | Dồn vào vài người: chia lại ca trước khi tuyển thêm | PT 29 |

## 9. Vắng mặt cao

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Đã bỏ phép năm khỏi tử số chưa? Thai sản, ốm dài ngày có tách riêng không? | Chưa tách thì số không so được | PT 28 |
| Vắng đột xuất dồn vào ca, ngày trong tuần, quản lý nào? | Ca đêm: xem lịch xoay và làm thêm | PT 28, 29 |
| Khối văn phòng gần bằng 0? | Có thể là không ghi nhận | PT 28 |

## 10. Khối xếp loại cao nhưng kết quả kém

Đặt tỷ lệ xếp loại cao cạnh mức đạt kế hoạch của khối (PT 14). Lệch ngược chiều là dấu hiệu nới tay, cần phiên hiệu chỉnh để kiểm chứng. Kiểm tra trước hai khả năng khác: kế hoạch đặt quá cao, hoặc mục tiêu cá nhân không nối với mục tiêu khối. Hệ quả lan sang lương thưởng (PT 25) và danh sách người giỏi (PT 15).

## 11. Chênh lệch giữa nam và nữ, giữa các nhóm

| Phép thử | Nếu đúng | Mở |
|---|---|---|
| Đang so thu nhập thô hay so cùng công việc? | Thô chỉ cho biết tổng khoảng cách; muốn nói về trả lương phải kiểm soát cấp bậc, nghề, địa điểm, thâm niên | PT 24 |
| Lệch ở bước nào: tuyển, giữ, thăng chức, lên lãnh đạo? | Sửa ở bước lệch, không mở chương trình chung | PT 23, 04 |
| Tỷ số ngoài dải 0,8 tới 1,25 có vượt dao động ngẫu nhiên không? | Chưa vượt thì viết "cần điều tra", không viết "phân biệt đối xử" | PT 23, lệnh `so_ty_le` |

## 12. Lương sai, khiếu nại nhiều

Phân loại lỗi theo nơi phát sinh, không theo người tính lương (PT 27). Phần lớn lỗi thường nằm trước phòng tính lương: dữ liệu công, thay đổi nhân sự nhập trễ. Đối chiếu chủ đề khiếu nại (PT 43) với loại yêu cầu gửi Nhân sự (PT 34) và nhóm vượt trần làm thêm (PT 29). Ít khiếu nại chưa chắc là tốt: kiểm tra người lao động có tin kênh tiếp nhận không. Quỹ lương đổi mà không ai giải thích được, trả lương trễ, hoặc nghi sai bảo hiểm, thuế ở phần thực nhận thì dùng cầu nối quỹ lương và kiểm mẫu ở PT 45.

## 13. Điểm gắn kết thấp

Xem tỷ lệ tham gia trước, dưới 60% thì điểm có thể cao hơn thực tế (PT 30). Tìm yếu tố vừa điểm thấp vừa liên hệ mạnh với điểm chung, rồi đối chiếu với lý do nghỉ (PT 19). Kiểm tra tỷ lệ hoàn thành hành động của kỳ trước: khảo sát mà không làm gì sẽ kéo tỷ lệ tham gia kỳ sau xuống. Khối lượng việc quá tải thì chương trình thư giãn không bù được (PT 31).

## 14. Hai báo cáo ra hai con số

Kiểm tra theo thứ tự: phạm vi (công ty mẹ, hợp nhất, lao động ngoài), ngày chốt, ai được tính (thử việc, thai sản, tạm hoãn), mẫu số (bình quân, đầu kỳ, cuối kỳ), loại nghỉ (tự nghỉ hay tất cả), kỳ đo (lũy kế, quy năm). Xem `dinh-nghia-va-du-lieu.md`. Lệch headcount giữa hồ sơ, bảng lương và bảo hiểm phải giải thích từng mã nhân viên (PT 37, 42). Người có trong bảng lương mà không có trong hồ sơ là việc phải làm ngay.

## 15. Đào tạo nhiều mà vẫn thiếu kỹ năng

Tính tỷ trọng ngân sách đi vào kỹ năng ưu tiên (PT 13) và đối chiếu với nhóm nghề có số người nhân khoảng cách lớn nhất (PT 12). Kiểm tra riêng kỹ năng chỉ có một hai người biết, vì trung bình che mất rủi ro này. So người học với nhóm tương đương chưa học trước khi nói khóa học có tác dụng.

## 16. Tai nạn lao động

Chia cho giờ làm việc, không chia cho số người (PT 41). Số vụ nhỏ nên đọc lũy kế 12 và 36 tháng kèm khoảng tin cậy. Cắt theo thâm niên, ca, giờ làm thêm. Nơi ít báo cáo sự cố suýt xảy ra mà tần suất cao là nơi cần xem trước.

## 17. Công cụ AI, hệ thống, quy trình mới không ai dùng

Đo hành vi thật, không đo lượt đăng nhập (PT 39). Tìm nhóm áp dụng thấp và hỏi thuộc loại nào: không biết, không muốn, không làm được, hay bị quy trình cũ kéo lại. Đếm số thay đổi rơi vào cùng nhóm trong quý. Với AI, tính lợi ích ròng sau khi trừ thời gian kiểm tra và chấm độ chính xác trên ít nhất 200 mẫu (PT 40).

## 18. Chi nhiều phúc lợi mà nhân viên vẫn không hài lòng

So tỷ trọng chi phí với tỷ trọng giá trị cảm nhận của từng khoản (PT 46, lệnh `phuc_loi`). Tách ba khả năng: khoản đang chi không phải thứ họ cần, họ không biết mình có, hoặc vấn đề thật nằm ở lương so với dải (PT 25). Khả năng thứ hai sửa rẻ nhất bằng bảng tổng đãi ngộ cá nhân.

## 19. Nghỉ việc tăng sau tái cơ cấu, đổi quản lý

So tỷ lệ tự nghỉ 6 tháng sau sự kiện với nhóm không có sự kiện (PT 47). Đội đổi quản lý thường đang có vấn đề sẵn, nên so thêm với mức nghỉ của chính đội đó trước khi đổi. Xem kèm số thay đổi rơi vào cùng nhóm trong quý (PT 39).

## Audit cả phòng Nhân sự

Không cần làm đủ 47 phân tích. Thứ tự gợi ý cho một đợt 6-8 tuần:

| Giai đoạn | Mục đích | Phân tích |
|---|---|---|
| 1. Kiểm tra nền (tuần 1-2) | Headcount, nghỉ việc, lương có cùng định nghĩa và khớp nguồn không | 01, 37, 38, 42 |
| 2. Rủi ro phải xử lý ngay (tuần 2) | Vượt trần làm thêm, hợp đồng quá hạn, an toàn, bảo hiểm | 29, 41, 42, 43 |
| 3. Kinh tế nhân sự (tuần 2-3) | Tiền đi đâu, có sinh ra kết quả không | 26, 11, 20, 45 |
| 4. Tìm khâu yếu của vòng đời nhân viên (tuần 3-5) | Tuyển, hội nhập, giữ, thưởng, phát triển | 06, 09, 10, 18, 19, 25, 14, 30 |
| 5. Đào sâu 1-2 khâu yếu nhất (tuần 5-7) | Nguyên nhân và cách sửa | Theo các mục triệu chứng ở trên |
| 6. Tổng hợp (tuần 7-8) | Ưu tiên, nhu cầu nhân lực năm tới | 35, 36 |

Bộ tối thiểu cho doanh nghiệp nhỏ: 01, 18, 26, 27, 29, 42. Sáu phân tích này làm được bằng danh sách nhân viên, bảng lương và bảng chấm công.

Dữ liệu cần xin trước: bản chốt nhân sự hằng tháng 24 tháng, danh sách tuyển và nghỉ có ngày hiệu lực và lý do, bảng lương 12 tháng đã thay tên bằng mã, dải lương, bảng chấm công, danh sách yêu cầu tuyển và lời mời, danh sách hợp đồng, danh sách tham gia bảo hiểm, kết quả đánh giá hai kỳ, kết quả khảo sát ở mức nhóm.

Thứ tự ưu tiên khuyến nghị: rủi ro pháp lý và an toàn trước, chất lượng dữ liệu nền kế tiếp, rồi tới việc có giá trị tiền lớn nhất.

## Câu hỏi phỏng vấn theo vai trò

| Vai trò | Câu hỏi |
|---|---|
| Ban điều hành | Ba ưu tiên nhân tài hàng đầu là gì (hỏi riêng từng người)? Quyết định nhân sự nào năm qua đã đổi nhờ dữ liệu? |
| Tuyển dụng | Yêu cầu nào đang mở lâu nhất và kẹt ở đâu? Lý do từ chối thật là gì so với lý do ghi trong biểu mẫu? |
| Lương thưởng | Dải lương cập nhật lần cuối khi nào, theo nguồn nào? Lỗi lương tháng trước bắt đầu từ khâu nào? |
| Quản lý trực tiếp | Nếu một người giỏi nghỉ tuần sau, ai thay? Anh chị có bao nhiêu thời gian kèm người mới? |
| Tổ trưởng, công nhân (nhóm riêng theo cấp) | Ai thường làm thêm, vì sao? Thông báo gần nhất về lương anh chị nghe từ đâu? |
| Tài chính | Tổng lương trên sổ cái và bảng lương lệch bao nhiêu? Chi phí lao động bên ngoài ghi vào khoản nào? |
| Pháp chế, công đoàn | Hợp đồng nào sắp hết hạn lần hai? Kiến nghị nào trong đối thoại gần nhất chưa xử lý? |
