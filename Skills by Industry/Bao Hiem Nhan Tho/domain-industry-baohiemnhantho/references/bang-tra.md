# Bảng tra 49 phân tích bảo hiểm nhân thọ

Tìm theo câu hỏi kinh doanh, rồi mở `references/pt/PTnn.md`. Khi câu hỏi là một triệu chứng ("duy trì giảm", "thiếu dự phòng"), xem `chan-doan.md` trước. Cột "Lệnh" là lệnh trong `scripts/bhnt_metrics.py`.

Mục lục: 11 nhóm A-K · Theo vai trò · Theo vòng đời hợp đồng · Theo mức trưởng thành dữ liệu · Chủ đề ngoài phạm vi

## Nhóm A. Hành vi khách hàng và duy trì hợp đồng

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [01](pt/PT01.md) | Hành vi khách hàng và tỷ lệ mất hiệu lực hợp đồng (*Policyholder Behavior and Lapse Rate Analysis*) | Nhóm hợp đồng nào đang mất hiệu lực nhiều nhất, vào thời điểm nào, và vì sao? | Tỷ lệ mất hiệu lực | Hợp đồng mất hiệu lực / Hợp đồng chịu rủi ro mất hiệu lực | Thanh ngang có đường mục tiêu | mat_hieu_luc, co_cau |
| [02](pt/PT02.md) | Tỷ lệ tái tục và duy trì hợp đồng (*Policy Renewal and Persistency Rate Analysis*) | Bao nhiêu hợp đồng còn đóng phí sau 13, 25, 37 tháng, và điểm rơi lớn nhất nằm ở đâu? | Duy trì 13, 25 tháng | Phí quy năm còn đóng ở mốc / Phí quy năm phát hành | Đường | duy_tri, song_sot |
| [03](pt/PT03.md) | Giá trị vòng đời khách hàng và chiến lược giữ chân (*Customer Lifetime Value (CLV) and Retention Strategy Evaluation*) | Mỗi nhóm khách hàng mang lại bao nhiêu giá trị trong suốt vòng đời, và nên đầu tư giữ chân nhóm nào? | Giá trị vòng đời khách hàng | Σ Lợi nhuận năm t × Xác suất còn gắn bó, chiết khấu | Phân tán | clv |
| [04](pt/PT04.md) | Xu hướng hủy hợp đồng và tác động thanh khoản (*Policy Surrender Trends and Impact on Liquidity Analysis*) | Hủy hợp đồng nhận giá trị hoàn lại đang tăng ở đâu, và doanh nghiệp có đủ thanh khoản cho kịch bản xấu không? | Tỷ lệ hủy | Hợp đồng hủy nhận giá trị hoàn lại / Hợp đồng đầu kỳ | Đường | thanh_khoan |
| [05](pt/PT05.md) | Duy trì phí theo kênh phân phối (*Premium Persistency Analysis by Distribution Channel*) | Kênh nào bán được hợp đồng sống lâu, kênh nào bán được hợp đồng mất hiệu lực sớm? | Duy trì theo kênh | Phí quy năm còn đóng ở mốc / Phí quy năm phát hành của kênh | Cột nhóm | duy_tri, co_cau |
| [06](pt/PT06.md) | Độ nhạy của khách hàng khi điều chỉnh phí (*Policyholder Behavioral Elasticity in Premium Adjustments Analysis*) | Khi phí tăng hoặc giảm, mỗi nhóm khách hàng phản ứng mạnh đến đâu? | Độ co giãn theo phí | % thay đổi duy trì / % thay đổi phí | Thanh hai chiều |  |

## Nhóm B. Định phí và dự phòng

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [07](pt/PT07.md) | Mức đầy đủ và định giá dự phòng nghiệp vụ (*Actuarial Reserve Adequacy and Valuation Study*) | Dự phòng nghiệp vụ đang giữ có đủ trả các nghĩa vụ trong tương lai, kể cả khi giả định xấu đi? | Dư (thiếu) dự phòng | Dự phòng đang giữ − Nghĩa vụ ước tính tốt nhất | Thanh hai chiều | du_phong |
| [08](pt/PT08.md) | Xu hướng rủi ro tử vong và tuổi thọ (*Mortality and Longevity Risk Trend Analysis*) | Tử vong thực tế của danh mục đang lệch giả định bao nhiêu, và xu hướng tuổi thọ tác động thế nào? | Tỷ lệ thực tế trên giả định | Ca tử vong thực tế / Ca tử vong dự kiến | Đường | ae |
| [09](pt/PT09.md) | Rủi ro quyền lợi đảm bảo (*Guaranteed Benefits and Embedded Guarantees Risk Analysis*) | Các quyền lợi đảm bảo đang tạo ra nghĩa vụ bao nhiêu, và nghĩa vụ đó tăng thế nào khi lãi suất giảm? | Nghĩa vụ quyền lợi đảm bảo | Giá trị hiện tại phần đảm bảo vượt kết quả đầu tư | Bản đồ nhiệt |  |
| [10](pt/PT10.md) | Định giá và độ nhạy của quyền chọn ẩn trong hợp đồng (*Embedded Derivatives Valuation and Sensitivity Testing*) | Giá trị của các quyền chọn ẩn trong hợp đồng nhạy với lãi suất, thị trường đến mức nào? | Giá trị quyền chọn ẩn | Trung bình kịch bản của chi trả vượt giá trị tài khoản | Thanh hai chiều |  |
| [11](pt/PT11.md) | Lợi nhuận hoãn lại và thặng dư của hợp đồng dài hạn (*Deferred Profitability and Surplus Analysis for Long-Duration Contracts*) | Lợi nhuận của các hợp đồng dài hạn sẽ được ghi nhận vào những năm nào, và thặng dư có đủ đệm không? | Năm hoàn vốn, PVFP | Lợi nhuận năm t lũy kế, chiết khấu | Đường | hoan_von |
| [12](pt/PT12.md) | Mô hình đường sống và hiệu chỉnh bảng tử vong (*Survival Curve Modeling and Mortality Table Calibration*) | Đường sống của khách hàng mình khác bảng tử vong chuẩn ra sao, và nên hiệu chỉnh bao nhiêu? | Xác suất còn sống | S(t) = S(t−1) × (1 − d(t) / n(t)) | Đường | song_sot |
| [13](pt/PT13.md) | Biên tử vong và kinh nghiệm tử vong (*Mortality Margin and Experience Analysis*) | Biên an toàn trong giả định tử vong còn bao nhiêu ở mỗi nhóm khách hàng? | Biên tử vong | (Giả định − Thực tế) / Giả định | Thanh ngang có đường mục tiêu | ae |

## Nhóm C. Lợi nhuận và sản phẩm

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [14](pt/PT14.md) | Giá trị nội tại và giá trị hợp đồng mới (*Embedded Value (EV) and Value of New Business (VNB) Analysis*) | Giá trị doanh nghiệp tăng giảm vì đâu, và hợp đồng mới bán năm nay tạo thêm bao nhiêu giá trị? | EV, VNB | Tài sản ròng + PVFP − Chi phí nắm giữ vốn | Thác nước | cau_noi_ev, ape |
| [15](pt/PT15.md) | Lợi nhuận theo cơ cấu sản phẩm và vị thế thị trường (*Product Mix Profitability and Market Positioning Evaluation*) | Sản phẩm nào vừa lớn vừa lời, sản phẩm nào lớn nhưng ăn mòn lợi nhuận? | Biên lợi nhuận sản phẩm | Lợi nhuận sản phẩm / Phí sản phẩm | Phân tán | co_cau_san_pham |
| [16](pt/PT16.md) | Hiệu quả sản phẩm liên kết đơn vị và thu nhập phí (*Unit-Linked Product Performance and Fee Income Assessment*) | Sản phẩm liên kết đơn vị đang thu phí từ đâu, và kết quả quỹ có giữ chân được khách hàng? | Lợi suất quỹ liên kết | (Giá đơn vị cuối / đầu kỳ)^(1/năm) − 1 | Thanh xếp chồng |  |
| [17](pt/PT17.md) | Hiệu quả sản phẩm liên kết chung có lãi suất đảm bảo (*Guaranteed Universal Life (GUL) and Indexed Universal Life (IUL) Product Performance Review*) | Lãi suất công bố của sản phẩm liên kết chung có còn bền khi lợi suất đầu tư thay đổi? | Chênh lệch lãi | Lợi suất quỹ − Lãi suất công bố | Đường |  |
| [18](pt/PT18.md) | Lợi nhuận sản phẩm bệnh hiểm nghèo và sản phẩm bổ trợ (*Critical Illness and Riders Profitability Assessment*) | Sản phẩm bổ trợ nào đang lời, sản phẩm nào chi trả vượt phí thu về? | Tỷ lệ chi trả bệnh hiểm nghèo | Chi trả / Phí đã hưởng | Thanh ngang có đường mục tiêu | boi_thuong, ae |
| [19](pt/PT19.md) | Mức sử dụng quyền lợi sống và tác động đến lợi nhuận (*Living Benefits Utilization and Impact on Profitability Study*) | Khách hàng dùng quyền lợi sống nhiều hơn hay ít hơn giả định, và ảnh hưởng lợi nhuận ra sao? | Tần suất sử dụng quyền lợi sống | Yêu cầu / Hợp đồng có quyền lợi × 1.000 | Quả tạ |  |
| [20](pt/PT20.md) | Lợi nhuận và rủi ro danh mục bảo hiểm nhóm (*Group Life Insurance Portfolio Profitability and Risk Assessment*) | Hợp đồng bảo hiểm nhóm nào đang lỗ, và nên định phí lại hay không tái tục? | Tỷ lệ bồi thường nhóm | Chi trả / Phí đã hưởng | Bản đồ nhiệt | boi_thuong |
| [21](pt/PT21.md) | Lợi nhuận của hợp đồng chuyển đổi (*Policy Conversion Profitability Analysis*) | Hợp đồng chuyển từ tử kỳ sang dài hạn có lời bằng hợp đồng bán mới không? | Biên hợp đồng chuyển đổi | (Phí − Chi trả − Chi phí − Tăng dự phòng) / Phí | Khung nhỏ so sánh |  |
| [22](pt/PT22.md) | Tăng trưởng phí và khai thác mới (*Premium Growth and New Business Volume Analysis*) | Doanh thu phí tăng nhờ hợp đồng mới hay nhờ tái tục, và tăng trưởng đó có bền không? | Tăng trưởng phí | (Phí kỳ này − Kỳ trước) / Kỳ trước | Thanh xếp chồng | tang_phi, ape |

## Nhóm D. Vốn và khả năng thanh toán

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [23](pt/PT23.md) | Vốn trên cơ sở rủi ro và tỷ lệ an toàn vốn (*Risk-Based Capital (RBC) and Solvency Ratio Assessment*) | Vốn khả dụng có đủ cho các rủi ro đang gánh, và rủi ro nào chiếm nhiều vốn nhất? | Tỷ lệ an toàn vốn | Vốn khả dụng / Vốn yêu cầu | Thanh xếp chồng | von |
| [24](pt/PT24.md) | Tuân thủ chuẩn mực vốn và kiểm tra sức chịu đựng theo quy định (*Solvency II and Local Regulatory Stress Testing Compliance Review*) | Doanh nghiệp có vượt qua các kịch bản sức chịu đựng mà cơ quan quản lý yêu cầu không? | Tỷ lệ sau cú sốc | (Vốn khả dụng − Tổn thất) / Vốn yêu cầu sau sốc | Thanh ngang có đường mục tiêu | kich_ban |
| [25](pt/PT25.md) | Kiểm tra sức chịu đựng theo kịch bản kinh tế vĩ mô và chính sách (*Macroeconomic and Regulatory Scenario Stress Testing Analysis*) | Một cú sốc lãi suất, thị trường hay chính sách sẽ kéo tỷ lệ an toàn vốn xuống bao nhiêu? | Tác động kịch bản | Tỷ lệ sau kịch bản − Tỷ lệ cơ sở | Thác nước | kich_ban |
| [26](pt/PT26.md) | Hiệu quả phân bổ vốn theo dòng sản phẩm (*Capital Allocation Efficiency Across Product Lines*) | Mỗi đồng vốn đặt vào dòng sản phẩm nào đang sinh lời cao nhất? | ROAC | Lợi nhuận sản phẩm / Vốn phân bổ | Phân tán | roac |
| [27](pt/PT27.md) | Giải pháp tài trợ dự phòng và tái bảo hiểm tài chính (*Reserve Financing and Captive Insurance Strategy Evaluation*) | Các giải pháp tài trợ dự phòng giải phóng được bao nhiêu vốn, với chi phí và rủi ro đối tác ra sao? | Cải thiện tỷ lệ vốn | Tỷ lệ sau giải pháp − Tỷ lệ trước | Quả tạ | giai_phap_von |
| [28](pt/PT28.md) | Chuyển giao rủi ro tuổi thọ và tối ưu tái bảo hiểm (*Longevity Risk Transfer and Reinsurance Optimization Analysis*) | Chuyển giao một phần rủi ro tuổi thọ có rẻ hơn tự giữ vốn cho rủi ro đó không? | Vốn được giải phóng | Vốn yêu cầu trước − sau chuyển giao | Cột nhóm | giai_phap_von |

## Nhóm E. Đầu tư và quản lý tài sản - nợ

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [29](pt/PT29.md) | Hiệu quả danh mục đầu tư và khớp tài sản - nợ (*Investment Portfolio Performance and Asset-Liability Matching (ALM) Review*) | Danh mục đầu tư có sinh lời đủ và có khớp kỳ hạn với nghĩa vụ hợp đồng không? | Chênh lệch kỳ hạn | Kỳ hạn nghĩa vụ − Kỳ hạn tài sản | Cột nhóm | ky_han |
| [30](pt/PT30.md) | Kế toán phản chiếu và quản lý nghĩa vụ gắn với thị trường (*Shadow Accounting and Market-Linked Liability Management Analysis*) | Biến động thị trường đang làm báo cáo lệch giữa tài sản và nghĩa vụ đến mức nào? | Mức giảm biến động | 1 − Biến động có / không phản chiếu | Đường |  |

## Nhóm F. Kênh phân phối

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [31](pt/PT31.md) | Hiệu quả và chi phí kênh phân phối (*Distribution Channel Effectiveness and Cost Efficiency Analysis*) | Mỗi kênh tốn bao nhiêu để có một đồng phí, và kênh nào tạo ra hợp đồng chất lượng? | Tỷ lệ chi phí khai thác | Chi phí khai thác / Phí năm đầu | Phân tán | kenh |
| [32](pt/PT32.md) | Tích hợp và hiệu quả kênh bancassurance (*Bancassurance Channel Integration and Performance Review*) | Kênh ngân hàng đang chuyển đổi khách hàng tốt đến đâu, và hợp đồng bán ra có bền không? | Hợp đồng bền trên 1.000 khách | Hợp đồng còn hiệu lực tháng 13 / Khách giới thiệu × 1.000 | Phễu | pheu |
| [33](pt/PT33.md) | Tối ưu tỷ lệ chuyển đổi từ hợp đồng tử kỳ sang dài hạn (*Conversion Rate Optimization for Term-to-Permanent Policy Transitions*) | Bao nhiêu khách hàng tử kỳ đủ điều kiện chuyển sang hợp đồng dài hạn, và vì sao họ chưa chuyển? | Tỷ lệ chuyển đổi tử kỳ | Hợp đồng đã chuyển / Hợp đồng đủ điều kiện | Quả tạ | thu_nghiem |

## Nhóm G. Quản trị rủi ro và phòng vệ

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [34](pt/PT34.md) | Hiệu quả và chi phí chiến lược tái bảo hiểm (*Reinsurance Strategy Effectiveness and Cost Optimization Analysis*) | Chương trình tái bảo hiểm có đáng với chi phí bỏ ra, và mức giữ lại đã hợp lý chưa? | Chi phí ròng tái bảo hiểm | Phí nhượng − Thu hồi − Hoa hồng + Chi phí quản lý | Thác nước | tai_bao_hiem |
| [35](pt/PT35.md) | Hiệu quả danh mục niên kim và phòng vệ rủi ro tuổi thọ (*Annuity Book Performance and Longevity Hedging Strategy Review*) | Danh mục niên kim, hưu trí có lời không, và rủi ro khách hàng sống lâu hơn dự kiến được phòng vệ thế nào? | Phơi nhiễm tuổi thọ | Chi trả kịch bản tuổi thọ tăng − Chi trả hiện hành | Đường |  |

## Nhóm H. Tuân thủ và báo cáo tài chính

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [36](pt/PT36.md) | Tuân thủ quy định và mức sẵn sàng áp dụng IFRS 17 (*Regulatory Compliance and IFRS 17 Implementation Readiness Review*) | Doanh nghiệp đã sẵn sàng về dữ liệu, mô hình và quy trình cho IFRS 17 và các quy định mới chưa? | Mức sẵn sàng IFRS 17 | Hạng mục đạt / Tổng hạng mục | Bản đồ nhiệt | csm |
| [37](pt/PT37.md) | Chiến lược phân bổ chi phí khai thác hoãn lại (*Deferred Acquisition Cost (DAC) Amortization Strategy Analysis*) | Chi phí khai thác đang được phân bổ có khớp với dòng lợi nhuận của hợp đồng không? | Tỷ lệ phân bổ DAC | Phân bổ DAC trong kỳ / Phí | Đường | dac |

## Nhóm I. Trải nghiệm khách hàng và số hóa

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [38](pt/PT38.md) | Chuyển đổi số và ứng dụng InsurTech (*Digital Transformation and InsurTech Adoption Analysis*) | Đầu tư số hóa đã rút ngắn thời gian, giảm chi phí và cải thiện trải nghiệm đến đâu? | Thời gian xử lý giảm | Trung vị trước − Trung vị sau | Quả tạ |  |
| [39](pt/PT39.md) | Tác động của kinh tế học hành vi đến việc mua và duy trì hợp đồng (*Behavioral Economics Impact on Policy Purchase and Retention Analysis*) | Thay đổi cách trình bày, nhắc nhở, mặc định nào giúp khách mua đúng và giữ hợp đồng lâu hơn? | Tác động thử nghiệm | Tỷ lệ nhóm thử nghiệm − Nhóm đối chứng | Cột nhóm | thu_nghiem |

## Nhóm J. Vận hành và chi phí

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [40](pt/PT40.md) | Hiệu quả giải quyết quyền lợi và phát hiện trục lợi (*Claims Management Efficiency and Fraud Detection Analysis*) | Yêu cầu chi trả đang được giải quyết nhanh và đúng đến đâu, và trục lợi được phát hiện ra sao? | Tỷ lệ hồ sơ chậm | Hồ sơ vượt chuẩn / Tổng hồ sơ | Pareto | pareto |
| [41](pt/PT41.md) | Hiệu quả thẩm định và chất lượng chọn lọc rủi ro (*Underwriting Efficiency and Risk Selection Quality Review*) | Thẩm định có nhanh mà vẫn chọn đúng rủi ro không? | Tỷ lệ duyệt tự động | Hồ sơ duyệt tự động / Tổng hồ sơ | Thanh xếp chồng | ae |
| [42](pt/PT42.md) | Tỷ lệ chi phí và đối chuẩn hiệu quả chi phí (*Expense Ratio Analysis and Cost Efficiency Benchmarking*) | Chi phí vận hành trên mỗi đồng phí đang ở mức nào so với kế hoạch và đối thủ? | Tỷ lệ chi phí | Chi phí vận hành phân bổ / Phí | Thanh ngang có đường mục tiêu | co_cau |
| [43](pt/PT43.md) | Hiệu quả khối hợp đồng đóng và chiến lược runoff (*Closed Block and Runoff Portfolio Efficiency Analysis*) | Khối hợp đồng không còn bán mới đang lời hay lỗ, và nên giữ, tái bảo hiểm hay chuyển nhượng? | Thặng dư khối đóng | Phí + Thu nhập đầu tư − Chi trả − Chi phí − Tăng dự phòng | Đường |  |

## Nhóm K. Chiến lược thị trường

| PT | Phân tích | Câu hỏi | Chỉ số chính | Công thức rút gọn | Biểu đồ mẫu | Lệnh |
|---|---|---|---|---|---|---|
| [44](pt/PT44.md) | Bối cảnh cạnh tranh và đổi mới sản phẩm (*Competitive Landscape and Product Innovation Analysis*) | Sản phẩm của mình đang đứng ở đâu so với đối thủ, và khoảng trống nào trên thị trường còn bỏ ngỏ? | Chỉ số giá tương đối | Phí của doanh nghiệp / Phí trung vị đối thủ | Bản đồ nhiệt |  |
| [45](pt/PT45.md) | Mức thâm nhập thị trường và phân khúc nhân khẩu học (*Market Penetration and Demographic Segmentation Analysis*) | Nhóm dân số nào đang được bảo vệ ít so với nhu cầu, và doanh nghiệp thâm nhập tới đâu? | Tỷ lệ thâm nhập phân khúc | Người có hợp đồng / Dân số phân khúc | Cột nhóm |  |
| [46](pt/PT46.md) | Chi trả lãi chia của hợp đồng có tham gia chia lãi (*Policyholder Dividend Payout Analysis*) | Lãi chia cho hợp đồng có tham gia chia lãi có tương xứng với thặng dư tạo ra không? | Tỷ lệ chia cho khách | Lãi chia cho khách / Thặng dư quỹ | Thanh xếp chồng | chia_lai |
| [47](pt/PT47.md) | Tối ưu chiến lược chia lãi (*Dividend Strategy Optimization for Participating Policies*) | Chính sách chia lãi nào vừa công bằng với khách hàng vừa giữ được sức khỏe tài chính? | Quỹ đệm sau kịch bản xấu | Phần giữ lại + Thặng dư xấu − Lãi chia | Khung nhỏ so sánh | chia_lai |
| [48](pt/PT48.md) | Chuyển đổi niên kim trả chậm sang giai đoạn chi trả (*Deferred Annuity Conversion to Payout Phase Analysis*) | Khi tài khoản tích lũy đến hạn, khách hàng chọn nhận một lần hay nhận dần, và lựa chọn đó ảnh hưởng gì? | Tỷ lệ chọn phương án nhận tiền | Hợp đồng chọn phương án / Hợp đồng đến hạn | Thanh xếp chồng |  |
| [49](pt/PT49.md) | Hành vi rút tiền và vay theo hợp đồng (*Policy Loan and Withdrawal Behavior Analysis*) | Khách hàng rút tiền, vay theo hợp đồng nhiều đến đâu, và điều đó báo trước rủi ro hủy hợp đồng thế nào? | Tỷ lệ vay trên giá trị hoàn lại | Dư nợ vay / Giá trị hoàn lại | Phân tán | vay |

## Theo vai trò người dùng kết quả

Dùng khi thiết kế dashboard hoặc báo cáo cho một vai trò.

| Người dùng | Điều họ cần biết | Xem trước |
|---|---|---|
| Ban điều hành, hội đồng quản trị | Giá trị doanh nghiệp tăng giảm vì đâu, vốn có chịu được cú sốc không? | 14, 22, 02, 23, 25, 26 |
| Giám đốc tài chính | Dự phòng, vốn, thanh khoản và chi phí có trong tầm kiểm soát không? | 04, 07, 11, 23, 26, 34, 37, 42 |
| Trưởng kênh đại lý | Đại lý nào bán hợp đồng sống lâu, chi phí mỗi đồng phí là bao nhiêu? | 01, 02, 05, 31 |
| Trưởng kênh ngân hàng (bancassurance) | Phễu rơi ở đâu, hợp đồng bán ra có bền và đúng quy định không? | 32, 05, 01, 31 |
| Chuyên gia tính toán, định phí | Giả định còn đúng với thực tế không, sai ở nhóm nào? | 07, 08, 10, 12, 13, 18, 19, 21, 35 |
| Sản phẩm, marketing | Sản phẩm nào vừa bán được vừa lời, phân khúc nào còn dư địa? | 15, 17, 18, 33, 44, 45 |
| Đầu tư | Lợi suất có đủ cho cam kết và có khớp kỳ hạn không? | 29, 17, 09, 04, 30 |
| Thẩm định, giải quyết quyền lợi | Có nhanh mà vẫn đúng không? | 40, 41, 13, 19 |
| Quản trị rủi ro, tuân thủ | Rủi ro nào lớn nhất, quy định mới đã sẵn sàng chưa? | 24, 25, 09, 28, 32, 36 |
| Chăm sóc khách hàng | Gọi cho ai trước, nói gì? | 01, 03, 39, 49, 04 |

## Theo vòng đời hợp đồng

| Giai đoạn | Câu hỏi chính | Phân tích |
|---|---|---|
| Thiết kế, định phí | Giả định nào, đảm bảo nào, lời ở đâu? | 09, 10, 11, 12, 15, 17, 18, 44 |
| Tiếp cận, tư vấn, bán | Bán cho ai, qua kênh nào, tốn bao nhiêu? | 31, 32, 45, 22 |
| Thẩm định, phát hành | Nhận đúng rủi ro không, có nhanh không? | 41, 38, 13 |
| Thu phí, duy trì | Ai còn đóng, ai sắp ngừng? | 01, 02, 03, 05, 06, 39 |
| Phục vụ, thay đổi, vay, chuyển đổi | Khách đang cần tiền hay cần sản phẩm khác? | 33, 21, 49, 16 |
| Chi trả, đáo hạn, hủy | Trả nhanh, trả đúng, có đủ tiền không? | 04, 19, 40, 46, 48 |
| Cuối đời khối hợp đồng | Giữ, chuyển hệ thống hay chuyển nhượng? | 43, 35 |
| Xuyên suốt: dự phòng, vốn, báo cáo | Lời hứa dài hạn có được bảo đảm không? | 07, 08, 14, 23-30, 34, 36, 37, 42, 47, 20 |

## Theo mức trưởng thành dữ liệu

Hỏi "nên bắt đầu từ đâu" thì xác định mức trước, vì mô hình dự báo dựng trên dữ liệu chưa khớp chỉ tạo ra sự chính xác giả.

| Cấp độ | Đặc điểm | Ưu tiên |
|---|---|---|
| 1. Nền tảng | Báo cáo phí, chi trả theo tháng từ hệ thống quản trị hợp đồng; mỗi bộ phận một định nghĩa duy trì, hủy, phí khai thác mới | 01, 02, 05, 22, 31, 40 |
| 2. Chuẩn hóa | Mã hợp đồng, mã đại lý, mã khách hàng nối xuyên hệ thống; dữ liệu theo nhóm phát hành; định nghĩa thống nhất | Thêm 08, 13, 15, 18, 32, 41, 42, 49 |
| 3. Dự báo và tối ưu | Mô hình dòng tiền theo nhóm hợp đồng, mô phỏng kịch bản, dự báo hủy theo từng khách hàng | Thêm 07, 10, 14, 23, 25, 26, 29, 36, 47 |

**Kế hoạch 90 ngày cho người mới vào ngành**

1. Ngày 1-30, đi theo một hợp đồng: dự một buổi tư vấn, theo hồ sơ qua thẩm định, phát hành, nhắc phí, rồi theo một hồ sơ quyền lợi tới lúc chi trả. Vẽ lại cây chỉ số nhóm A và F cho đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai nhập.
2. Ngày 31-60, thống nhất định nghĩa cho 8-10 chỉ số cốt lõi (thường là PT 01, 02, 05, 22, 31, 40, 42) với kinh doanh, định phí, kế toán và vận hành.
3. Ngày 61-90, trả lời một câu hỏi thật, ví dụ vì sao duy trì 13 tháng của kênh ngân hàng giảm năm vừa rồi.

## Chủ đề ngoài phạm vi

Chưa có phân tích riêng cho: năng suất và tuyển dụng đại lý, chẩn đoán khiếu nại khách hàng, bảo hiểm phi nhân thọ, bảo hiểm xã hội, thuế của doanh nghiệp bảo hiểm. Gặp các chủ đề này thì nói rõ là ngoài phạm vi, rồi dùng cùng cấu trúc của một file PT (câu hỏi, dữ liệu, công thức, bẫy, cách đọc, hành động) để tự dựng khung. Với năng suất đại lý, PT 31 và PT 05 là điểm bắt đầu gần nhất.
