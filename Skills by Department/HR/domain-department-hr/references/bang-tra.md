# Bảng tra 47 phân tích nhân sự

Tìm theo câu hỏi kinh doanh, rồi mở `references/pt/PTnn.md`. Khi câu hỏi là một triệu chứng ("tuyển mãi mà không tăng người"), xem `chan-doan.md` trước. Cột "Lệnh" là lệnh trong `scripts/hr_metrics.py`. Dấu * là phân tích bổ sung, không có trong ebook.

Mục lục: 11 nhóm A-K · Theo vai trò người dùng · Theo vòng đời nhân viên · Theo mức trưởng thành dữ liệu

## Nhóm A. Cơ cấu tổ chức

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [01](pt/PT01.md) | Quy mô, cơ cấu và biến động nhân sự (*Workforce Composition and Headcount Movement*) | Công ty đang có bao nhiêu người, ở đâu, và số đó thay đổi vì tuyển, nghỉ hay điều chuyển? | Headcount cuối kỳ | Đầu kỳ + Tuyển mới − Nghỉ việc + Điều chuyển ròng | Thác nước | cau_noi |
| [02](pt/PT02.md) | Tầm quản lý và số tầng tổ chức (*Span of Control and Organizational Layers*) | Mỗi quản lý đang phụ trách bao nhiêu người, và bộ máy có quá mỏng hay quá dày? | Tầm quản lý bình quân | Cấp dưới trực tiếp / Quản lý có cấp dưới | Thanh ngang có đường tham chiếu | tam_quan_ly |
| [03](pt/PT03.md) | Dịch chuyển nội bộ (*Talent Mobility*) | Nhân viên có tìm được bước tiếp theo ngay trong công ty không, hay phải ra ngoài? | Tỷ lệ lấp nội bộ | Vị trí lấp bằng người nội bộ / Vị trí đã lấp | Thanh chồng |  |
| [04](pt/PT04.md) | Thăng chức (*Promotion*) | Thăng chức có đều, đúng tiêu chí và công bằng giữa các nhóm không? | Tỷ lệ thăng chức | Người được thăng 12 tháng / Headcount bình quân | Nhiều ô nhỏ | so_ty_le |
| [05](pt/PT05.md) | Mức thích ứng với nhu cầu nhân tài địa phương (*Adapting to Local Talent Needs*) | Chính sách nhân sự chung có phù hợp với từng địa điểm hoạt động không? | Chênh lệch theo địa điểm | Chỉ số địa điểm − Chỉ số bình quân công ty | Bản đồ nhiệt, lưới | co_cau |

## Nhóm B. Tuyển dụng

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [06](pt/PT06.md) | Thu hút nhân tài và phễu tuyển dụng (*Talent Acquisition and Recruiting Funnel*) | Ứng viên rơi ở vòng nào trong quy trình tuyển, và vì sao? | Số hồ sơ cho một người tuyển | Hồ sơ ứng tuyển / Người nhận việc | Phễu | pheu |
| [07](pt/PT07.md) | Thời gian tuyển dụng (*Time to Fill and Time to Hire*) | Vị trí nào lấp chậm, chậm ở khâu nào, do quy trình hay do thị trường khan hiếm? | Thời gian lấp vị trí | Ngày vị trí được lấp − Ngày bắt đầu tuyển | Thanh ngang có đường tham chiếu | song_sot |
| [08](pt/PT08.md) | Nguồn tuyển, chi phí và chất lượng tuyển (*Source, Cost per Hire and Quality of Hire*) | Kênh tuyển nào mang về người giỏi và ở lại với chi phí hợp lý? | Chi phí tuyển một người | (Chi phí nội bộ + Bên ngoài) / Người tuyển được | Phân tán | chi_phi_tuyen |
| [09](pt/PT09.md) | Đề nghị nhận việc (*Offer Acceptance and Decline*) | Vì sao ứng viên đã qua mọi vòng lại từ chối, và đãi ngộ còn cạnh tranh ở nhóm nào? | Tỷ lệ từ chối lời mời | Lời mời bị từ chối / (Lời mời − Đang chờ) | Thanh ngang có đường tham chiếu | loi_moi |
| [10](pt/PT10.md) | Hội nhập và giữ chân nhân viên mới (*Onboarding and New Hire Retention*) | Người mới có ở lại và làm được việc sớm không? | Tỷ lệ còn làm sau 12 tháng | Người của lứa còn làm / Người của lứa | Đường | song_sot |
| [11](pt/PT11.md) | Lao động bên ngoài và chuyên gia độc lập (*Contingent Workforce and Independent Professionals*) | Công ty đang dùng bao nhiêu lao động bên ngoài, có đúng luật và hiệu quả không? | Tỷ lệ lao động bên ngoài | Lao động bên ngoài / (Nhân viên + Lao động bên ngoài) | Hai điểm nối |  |

## Nhóm C. Kỹ năng và học tập

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [12](pt/PT12.md) | Khoảng cách kỹ năng (*Skills Gap*) | Công ty thiếu kỹ năng nào, ở đâu, và nên đào tạo, tuyển hay thuê ngoài? | Khoảng cách kỹ năng | 1 − Điểm khớp kỹ năng | Phân tán |  |
| [13](pt/PT13.md) | Học tập và phát triển (*Learning and Development*) | Tiền và giờ đào tạo có đi đúng khoảng cách kỹ năng không? | Tỷ trọng ngân sách vào kỹ năng ưu tiên | Chi phí khóa gắn kỹ năng ưu tiên / Tổng chi phí đào tạo | Hai điểm nối |  |

## Nhóm D. Nhân tài và hiệu suất

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [14](pt/PT14.md) | Quản lý hiệu suất (*Performance Management*) | Hệ thống đánh giá có phân biệt được mức đóng góp và gắn với kết quả đơn vị không? | Tỷ lệ xếp loại cao | Người xếp loại 4 và 5 / Người được đánh giá | Cột nhóm |  |
| [15](pt/PT15.md) | Người có hiệu suất cao và tiềm năng cao (*High Performers, High Potentials and 9-Box*) | Công ty có bao nhiêu người giỏi, họ ở đâu, và có đang mất họ nhanh hơn phần còn lại không? | Tỷ lệ tự nghỉ của người hiệu suất cao | Người hiệu suất cao tự nghỉ / Headcount bình quân nhóm | Bản đồ nhiệt, lưới |  |
| [16](pt/PT16.md) | Phát triển lãnh đạo (*Leadership Development*) | Công ty có tạo ra đủ quản lý tốt từ bên trong không? | Tỷ lệ lấp quản lý từ nội bộ | Vị trí quản lý lấp nội bộ / Vị trí quản lý đã lấp | Nhiều ô nhỏ |  |
| [17](pt/PT17.md) | Kế nhiệm (*Succession Planning*) | Nếu một vị trí trọng yếu trống ngày mai thì ai thay được? | Độ phủ kế nhiệm | Vị trí trọng yếu có người kế nhiệm / Vị trí trọng yếu | Thanh chồng |  |

## Nhóm E. Giữ chân và nghỉ việc

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [18](pt/PT18.md) | Tỷ lệ nghỉ việc và xu hướng (*Attrition Rate and Trends*) | Mức nghỉ việc là bao nhiêu theo một định nghĩa thống nhất, và đang tốt lên hay xấu đi? | Tỷ lệ nghỉ việc lũy kế 12 tháng | Người nghỉ 12 tháng / Headcount bình quân 12 tháng | Đường | nghi_viec, co_cau |
| [19](pt/PT19.md) | Ai rời đi, vì sao và chiến lược giữ chân (*Attrition Drivers and Retention Strategies*) | Ai đang rời đi, vì sao, và chương trình giữ chân có nhắm đúng chỗ không? | Tỷ trọng lý do nghỉ | Người nêu lý do / Người tự nghỉ | Pareto |  |
| [20](pt/PT20.md) | Chi phí nghỉ việc và rủi ro rời đi (*Cost of Turnover and Flight Risk*) | Nghỉ việc đang tốn bao nhiêu tiền, và nhóm nào có rủi ro rời đi cao? | Chi phí nghỉ việc | Σ Người tự nghỉ × Chi phí thay thế | Cột nhóm | chi_phi_nghi |
| [21](pt/PT21.md) | Quy trình nghỉ hưu và chuyển giao tri thức (*Retirement Process*) | Bao nhiêu người sắp nghỉ hưu, và tri thức của họ có được giữ lại không? | Tỷ lệ chuyển giao | Người nghỉ hưu có bàn giao đạt / Người nghỉ hưu | Cột | tuoi_huu |
| [22](pt/PT22.md) | Gắn kết cựu nhân viên (*Alumni Engagement*) | Công ty có giữ quan hệ và thu được giá trị từ người đã rời đi không? | Tỷ lệ tuyển lại | Người tuyển lại / Người tuyển mới | Nhiều ô nhỏ |  |

## Nhóm F. Đa dạng, công bằng và hòa nhập

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [23](pt/PT23.md) | Đa dạng, công bằng, hòa nhập (*Diversity, Equity and Inclusion*) | Các nhóm nhân viên có kết quả ngang nhau ở từng bước tuyển, giữ, thăng chức không? | Tỷ số công bằng | Tỷ lệ nhóm so sánh / Tỷ lệ nhóm tham chiếu | Cột | so_ty_le |
| [24](pt/PT24.md) | Công bằng lương (*Pay Equity*) | Chênh lệch lương giữa các nhóm là bao nhiêu, và bao nhiêu phần chưa giải thích được? | Chênh lệch thu nhập thô | (Bình quân nam − Bình quân nữ) / Bình quân nam | Thanh ngang có đường tham chiếu |  |

## Nhóm G. Đãi ngộ và chi phí nhân sự

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [25](pt/PT25.md) | Đãi ngộ và khen thưởng (*Compensation and Rewards*) | Mức lương có cạnh tranh, nhất quán và thưởng đúng người không? | Hệ số so với điểm giữa dải | Lương thực tế / Điểm giữa dải lương | Cột | compa, tang_luong |
| [26](pt/PT26.md) | Chi phí nhân sự và năng suất (*Workforce Cost and Productivity*) | Chi phí nhân sự tăng vì thêm người hay vì mỗi người đắt hơn, và có sinh ra đủ doanh thu không? | Chi phí nhân sự trên doanh thu | Chi phí nhân sự / Doanh thu | Thác nước | chi_phi_nhan_su |
| [27](pt/PT27.md) | Độ chính xác bảng lương và quản lý phúc lợi (*Payroll Accuracy and Benefits*) | Bao nhiêu phiếu lương bị sai, sai từ khâu nào, và phúc lợi có được dùng không? | Tỷ lệ lỗi lương | Phiếu lương phải sửa / Tổng phiếu lương | Pareto |  |
| [45](pt/PT45.md) * | Vận hành kỳ lương và từ lương gộp tới thực nhận (*Payroll Operations and Gross-to-Net*) | Kỳ lương có trả đúng hạn, đúng luật và giải thích được vì sao quỹ lương đổi không? | Phần quỹ lương chưa giải thích | Thay đổi quỹ lương − Tổng nguyên nhân đã xác định | Thác nước | cau_noi_luong, gop_thuc_nhan |
| [46](pt/PT46.md) * | Hiệu quả gói phúc lợi và tổng đãi ngộ (*Benefits Effectiveness and Total Rewards*) | Tiền phúc lợi có đi vào thứ nhân viên coi trọng không? | Giá trị trên chi phí | Tỷ trọng điểm giá trị / Tỷ trọng chi phí | Hai điểm nối | phuc_loi |

## Nhóm H. Thời gian, vắng mặt và ca làm

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [28](pt/PT28.md) | Vắng mặt (*Absence*) | Mức vắng mặt là bao nhiêu, ở đâu bất thường, và tốn bao nhiêu? | Tỷ lệ vắng mặt | Ngày vắng, không gồm phép năm / Ngày công kế hoạch | Thanh chồng | vang_mat |
| [29](pt/PT29.md) | Giờ công, làm thêm và ca làm (*Time, Overtime and Scheduling*) | Giờ làm thêm đến từ đâu, có vượt trần luật không, và nên tăng ca hay tuyển thêm? | Tỷ lệ người vượt trần làm thêm | Người vượt trần năm / Headcount khối | Cột | lam_them |
| [44](pt/PT44.md) * | Dự báo nhu cầu và xếp ca (*Labor Demand Forecasting and Scheduling*) | Mỗi ca cần bao nhiêu người, thiếu người thật hay chia ca sai? | Mức khớp ca | 1 − (Lượt thiếu + Lượt thừa) / Số người cần có mặt | Cột nhóm | xep_ca, sai_so_du_bao |

## Nhóm I. Tiếng nói và trải nghiệm nhân viên

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [30](pt/PT30.md) | Gắn kết nhân viên (*Employee Engagement and eNPS*) | Nhân viên gắn kết tới đâu, yếu tố nào kéo điểm xuống, và khảo sát có dẫn tới thay đổi không? | Chỉ số eNPS | % chấm 9 và 10 − % chấm 0 đến 6 | Thanh lệch hai phía | enps |
| [31](pt/PT31.md) | Sức khỏe và phúc lợi tinh thần (*Employee Well-being*) | Nhân viên có đang quá tải không, và hỗ trợ có tới đúng người cần không? | Tỷ lệ sử dụng chương trình | Người dùng ít nhất một lần / Người đủ điều kiện | Cột nhóm |  |
| [32](pt/PT32.md) | Văn hóa tổ chức (*Organizational Culture*) | Điều công ty tuyên bố có khớp với điều nhân viên thấy mỗi ngày không? | Khoảng cách nhận thức | Điểm lãnh đạo tự đánh giá − Điểm nhân viên đánh giá | Hai điểm nối |  |
| [33](pt/PT33.md) | Truyền thông với các bên liên quan (*Stakeholder Communication*) | Thông tin nhân sự có tới đúng người, đúng lúc và được hiểu đúng không? | Độ tới | Người đã đọc hoặc xác nhận / Người cần nhận | Thanh ngang có đường tham chiếu |  |
| [34](pt/PT34.md) | Dịch vụ nhân sự (*HR Service Delivery*) | Phòng Nhân sự giải quyết yêu cầu của nhân viên nhanh và đúng tới mức nào? | Tỷ lệ đúng hạn | Yêu cầu xử lý đúng cam kết / Tổng yêu cầu | Thanh chồng |  |
| [47](pt/PT47.md) * | Hành trình nhân viên và trải nghiệm ứng viên (*Employee Journeys and Candidate Experience*) | Trải nghiệm kém nhất và mất người nhiều nhất ở thời điểm nào? | Điểm trải nghiệm theo thời điểm | Trung bình điểm của người vừa đi qua thời điểm đó | Đường | so_ty_le |

## Nhóm J. Chiến lược, hoạch định và nền tảng dữ liệu

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [35](pt/PT35.md) | Chiến lược nhân tài (*Talent Strategy*) | Công ty có chiến lược nhân tài xuất phát từ mục tiêu kinh doanh và được dùng khi ra quyết định không? | Độ phủ chiến lược | Ưu tiên có kế hoạch nhân tài kèm số đo / Tổng ưu tiên | Bản đồ nhiệt, lưới |  |
| [36](pt/PT36.md) | Hoạch định nhân lực (*Workforce Planning*) | Năm tới cần bao nhiêu người, có bao nhiêu người, và thiếu ở đâu theo từng kịch bản? | Mức thực hiện kế hoạch tuyển | Tuyển thực tế / Tuyển kế hoạch | Thác nước | hoach_dinh, lech_ke_hoach |
| [37](pt/PT37.md) | Công nghệ và hệ thống nhân sự (*HR Technology and Systems*) | Hệ thống nhân sự có đủ, nối với nhau, được dùng và đáng tin không? | Tỷ lệ kết nối tự động | Kết nối tự động / Kết nối cần có | Nhiều ô nhỏ |  |
| [38](pt/PT38.md) | Năng lực phân tích nhân tài (*Talent Analytics*) | Đội Nhân sự có dùng dữ liệu để ra quyết định không, hay chỉ làm báo cáo? | Tỷ lệ báo cáo có tác dụng | Báo cáo dẫn tới quyết định / Tổng báo cáo | Cột |  |
| [39](pt/PT39.md) | Quản trị thay đổi (*Change Management*) | Một thay đổi về nhân sự, tổ chức, hệ thống có được nhân viên thật sự làm theo không? | Tỷ lệ áp dụng | Người làm đúng cách mới / Người thuộc phạm vi | Đường |  |
| [40](pt/PT40.md) | Tác động của AI và tự động hóa trong nhân sự (*AI and Automation Impact*) | AI trong nhân sự có tiết kiệm thời gian thật, đủ chính xác và được kiểm soát rủi ro không? | Tỷ suất hoàn vốn của công cụ AI | (Lợi ích quy tiền − Chi phí) / Chi phí | Nhiều ô nhỏ | roi_ai |

## Nhóm K. Tuân thủ, an toàn và quan hệ lao động

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [41](pt/PT41.md) | An toàn, vệ sinh lao động (*Occupational Safety and Health*) | Tai nạn lao động xảy ra ở đâu, vì sao, và công ty có đang phòng ngừa đủ sớm không? | Tần suất tai nạn | Vụ phải nghỉ việc / Tổng giờ làm × 1.000.000 | Thanh ngang có đường tham chiếu | an_toan |
| [42](pt/PT42.md) | Tuân thủ hợp đồng lao động và bảo hiểm (*Labour Contract and Social Insurance Compliance*) | Hợp đồng lao động và bảo hiểm của từng người có đúng hạn, đúng loại và đúng mức không? | Tỷ lệ hợp đồng đúng hạn | Người có hợp đồng còn hiệu lực, đúng loại / Headcount | Cột |  |
| [43](pt/PT43.md) | Quan hệ lao động, kỷ luật và khiếu nại (*Employee Relations, Discipline and Grievances*) | Người lao động đang khiếu nại điều gì, công ty xử lý nhanh và đúng trình tự tới đâu? | Khiếu nại trên 1.000 nhân viên | Khiếu nại trong năm / Headcount bình quân × 1.000 | Pareto |  |

## Theo vai trò người dùng kết quả

Cùng một bộ dữ liệu, mỗi người hỏi một câu khác. Dùng bảng này khi thiết kế dashboard cho một vai trò.

| Người dùng | Điều họ cần biết | Xem trước |
|---|---|---|
| Ban điều hành | Có đủ người đúng năng lực cho chiến lược không, rủi ro lớn nhất ở đâu? | 01, 17, 18, 26, 35, 36 |
| Giám đốc tài chính | Chi phí nhân sự tăng vì đâu, có sinh ra kết quả không? | 08, 11, 20, 26, 27, 29, 45 |
| Giám đốc nhân sự | Vòng đời nhân viên đang yếu ở khâu nào, bộ máy nhân sự có hiệu quả không? | 14, 19, 25, 30, 34, 38, 46, 47 |
| Trưởng khối, quản lý trực tiếp | Đội của tôi thiếu ai, ai cần phát triển, nhóm nào có rủi ro nghỉ? | 02, 07, 10, 12, 15, 28, 44 |
| Nhân viên | Cơ hội, thu nhập và tiếng nói của tôi có được đối xử công bằng không? | 03, 04, 23, 24, 31, 33 |
| Pháp chế, an toàn, công đoàn | Công ty có làm đúng luật, an toàn và giữ quan hệ lao động ổn định không? | 29, 41, 42, 43 |
| Đội dữ liệu và công nghệ | Dữ liệu có sạch, hệ thống có nối với nhau, AI có được kiểm soát không? | 37, 38, 39, 40 |

## Theo vòng đời nhân viên

| Hạng mục | Câu hỏi chính | Phân tích |
|---|---|---|
| Hoạch định và tổ chức | Cần bao nhiêu người, bộ máy sắp xếp ra sao? | 01, 02, 05, 35, 36 |
| Thu hút và tuyển dụng | Tuyển có nhanh, đúng người, hợp chi phí không? | 06, 07, 08, 09, 11, 47 |
| Hội nhập | Người mới có ở lại và làm được việc không? | 10 |
| Học tập và kỹ năng | Thiếu kỹ năng gì, đào tạo có đúng chỗ không? | 12, 13 |
| Hiệu suất và nhân tài | Ai làm tốt, ai sẽ kế nhiệm? | 14, 15, 16, 17 |
| Dịch chuyển và thăng tiến | Nhân viên có đường đi bên trong công ty không? | 03, 04 |
| Đãi ngộ, lương và phúc lợi | Trả lương có đúng và có hiệu quả không? | 25, 26, 27, 45, 46 |
| Thời gian và ca làm | Vắng mặt và làm thêm giờ ở mức nào? | 28, 29, 44 |
| Trải nghiệm và văn hóa | Nhân viên cảm thấy thế nào, có được lắng nghe không? | 30, 31, 32, 33, 34, 47 |
| Đa dạng và công bằng | Cơ hội và thu nhập có ngang nhau không? | 23, 24 |
| Giữ chân và rời đi | Ai nghỉ, vì sao, tốn bao nhiêu? | 18, 19, 20, 21, 22 |
| An toàn, tuân thủ, quan hệ lao động | Có an toàn và đúng luật với người lao động không? | 41, 42, 43 |
| Hệ thống, dữ liệu và AI | Nền tảng có đủ tin cậy để ra quyết định không? | 37, 38, 39, 40 |

## Theo mức trưởng thành dữ liệu

Hỏi "nên bắt đầu từ đâu" thì xác định mức trước, vì làm mô hình dự báo trên dữ liệu chưa khớp chỉ tạo ra sự chính xác giả.

| Cấp độ | Đặc điểm | Ưu tiên |
|---|---|---|
| 1. Nền tảng | Hồ sơ trên bảng tính; headcount lệch giữa các nguồn; mỗi bộ phận một định nghĩa nghỉ việc | 01, 06, 18, 26, 27, 29, 41, 42 |
| 2. Chuẩn hóa | Một mã nhân viên nối hồ sơ, lương, chấm công, tuyển dụng; định nghĩa thống nhất; bản chốt hằng tháng | Thêm 07, 09, 10, 14, 19, 25, 28, 30, 37, 43, 45, 46 |
| 3. Dự báo và tối ưu | Mô hình rủi ro nghỉ việc, kịch bản nhân lực, phân tích có đối chứng, AI có kiểm soát | Thêm 12, 17, 20, 24, 36, 38, 40, 44, 47 |

**Kế hoạch 90 ngày cho người mới vào mảng nhân sự**

1. Ngày 1-30, đi theo một nhân viên: dự một buổi phỏng vấn, xem một kỳ tính lương từ lúc chốt công tới lúc chi trả, dự một phiên xét thăng chức, đọc mười biên bản phỏng vấn nghỉ việc. Vẽ lại cây chỉ số nhóm A và E cho đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai nhập.
2. Ngày 31-60, thống nhất định nghĩa cho 8 đến 10 chỉ số cốt lõi (thường là PT 01, 06, 07, 18, 25, 26) với Nhân sự, Tài chính và các khối.
3. Ngày 61-90, trả lời một câu hỏi thật, ví dụ một khối tuyển nhiều mà headcount không tăng.

Ba chủ đề chưa có phân tích riêng: lao động nước ngoài, quyết toán thuế thu nhập cá nhân, làm việc từ xa. PT 45 chỉ kiểm mẫu thuế theo tháng, không thay cho quyết toán. Gặp các chủ đề này thì nói rõ là ngoài phạm vi, rồi dùng cùng cấu trúc của một file PT để tự dựng khung.
