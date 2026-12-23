# Đối chiếu với Workday

Mở khi người dùng hỏi skill phủ phần nào của Workday, cần tên chỉ số theo Workday, hoặc dựng dữ liệu mẫu, báo cáo theo cấu trúc Workday. Kiểm tra ngày 23/12/2026. Workday là hệ quy chiếu, không phải khuyến nghị mua.

## Theo phân hệ sản phẩm

| Phân hệ Workday | PT | Mức phủ |
|---|---|---|
| Core HCM (hồ sơ, tổ chức, vị trí) | 01-05 | Đủ |
| Compensation | 24, 25, 46 | Khá đủ, chưa có cổ phiếu thưởng |
| Benefits | 27, 46 | Khá đủ, chưa có quản lý nhà cung cấp bảo hiểm |
| Payroll | 26, 27, 45 | Khá đủ, chưa có quyết toán thuế năm và chi lương nhiều nước |
| Talent Acquisition | 06-09, 47 | Đủ |
| Onboarding, Journeys | 10, 22, 47 | Đủ ở mức phân tích |
| Talent Management | 03, 04, 14-17 | Đủ |
| Skills, Learning | 12, 13 | Đủ |
| Absence, Time Tracking | 28, 29 | Đủ |
| Scheduling and Labor Optimization | 29, 44 | Đủ ở mức phân tích, không thay công cụ tối ưu lịch |
| Peakon Employee Voice | 30-32 | Đủ |
| Help (dịch vụ nhân sự) | 34 | Đủ |
| Workforce Planning | 35, 36 | Đủ |
| Analytics | 37, 38 | Đủ |
| VNDLY (lao động bên ngoài) | 11 | Đủ |
| Paradox (AI trò chuyện với ứng viên) | 06, 40, 47 | Một phần: đo hiệu quả AI và phản hồi ứng viên, không mô tả tính năng |

PT 41-43 (an toàn, hợp đồng và bảo hiểm Việt Nam, khiếu nại) không có mục riêng trong danh sách sản phẩm này.

## Theo chỉ số People Analytics

| Chủ đề Workday | Chỉ số tiêu biểu | PT |
|---|---|---|
| Workforce Composition | Active Headcount, Female Composition, Female Composition in Leadership, Average Workforce Age, 50+ và 60+ Age Rate, Part-time Rate | 01, 21, 23 |
| Organization Composition | Headcount Growth Rate, Average Span of Control, Individual Contributor to Manager Rate, Average Tenure, Average Compa-Ratio, Promotion Rate, Promotion Speed Ratio, Internal Placement Rate | 01, 02, 03, 04, 25 |
| Retention and Attrition | 12-Month Rolling, Annualized, Voluntary, Involuntary, Regrettable Attrition Rate; Retention Rate; New Hires Attrition Rate, New Hires Retention Rate; Average Voluntary Terminations Tenure; Average Compa-Ratio of Terminations | 10, 18, 19 |
| Hiring | Average Time to Fill, Average Time to Hire, Offer Decline Rate, Applicant to Hire Ratio, Referral Hire Rate, Referral Conversion Rate, Pay Transparency Rate | 06, 07, 08, 09 |
| Talent and Performance | High Performers Rate, High Performers Voluntary Attrition Rate, High Potentials Composition, High Potential Leader Retention Rate | 15, 16 |
| Skills | Average Gap Score | 12 |
| Pay | Mean Gender Pay Gap, Pay Baseline Gap, Average Compensation Cost | 24, 26 |
| VIBE Index | Tổng hợp từ nghỉ việc, cảm giác thuộc về, tuyển mới, lãnh đạo, thăng chức | 23 (các tỷ số rời) |

Dễ nhầm khi so tên:

- `Internal Placement Rate` của Workday bằng ứng viên nội bộ được tuyển chia ứng viên nội bộ được xem xét. Đây là chỉ số thứ hai ở PT 03, không phải tỷ lệ lấp nội bộ.
- `Pay Baseline Gap` là hiệu compa-ratio bình quân của nam và nữ, chưa kiểm soát cấp bậc hay nghề (PT 24).
- `Part-time Rate` dùng headcount cuối tháng trước làm mẫu số.

Chưa phủ: công thức VIBE Index (chưa đọc được trong tài liệu công khai, nên không tự dựng công thức rồi gọi là VIBE); chỉ số theo chủng tộc và tình trạng cựu chiến binh, ít phù hợp với bối cảnh Việt Nam.

## Nguồn

- Workday, All Products: https://community-content.workday.com/en-us/public/products.html
- Workday Suite, menu giải pháp HR (Paradox, Workforce Planning): https://www.workday.com/en-hk/products/suite.html
- Workday, User Guide People Analytics: https://doc.workday.com/content/dam/fmdita-outputs/pdfs/user-guide/en-us/User-Guide-Workday-People-Analytics.pdf
