# Quy ước: định nghĩa, dữ liệu, vai trò, công thức, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu · 4 Vai trò nào dùng phân tích nào, doanh nghiệp giả định cho ví dụ · 5 Hệ thống dữ liệu, so sánh và biểu đồ (từ Chương 3 của ebook) · 6 Sổ tay công thức · 7 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch bao nhiêu nếu nhầm |
|---|---|---|---|
| Lượt khám | Lượt đến; lượt khám chuyên khoa (một người khám ba khoa là ba lượt); gồm hay không khám sức khỏe đoàn | Lượt khám chuyên khoa, tách riêng khám sức khỏe, ghi rõ | TNH năm 2025: 375.234 lượt khám trong viện, riêng khám sức khỏe là 125.740 lượt[25] |
| Mẫu số giường | Giường kế hoạch; giường mở thực tế (thực kê) | Báo cả hai; điều hành theo giường mở thực tế | Đa khoa Hà Giang năm 2025 đạt 141,2% trên 715 giường kế hoạch, trong khi thực kê 957 giường[57]; quy về giường thực kê còn khoảng 105,5% (tính toán của tác giả) |
| Doanh thu của kỳ | Theo ngày chỉ định; theo ngày ra viện | Một quy tắc cho mọi báo cáo, thường là ngày ra viện cho nội trú | Ca nằm dài qua tháng làm doanh thu hai tháng lệch nhau |
| Doanh thu chuyên khoa | Theo khoa chỉ định; theo khoa thực hiện | Khoa chỉ định cho báo cáo ban giám đốc | Cộng cả hai là tính trùng cận lâm sàng |
| Phần người bệnh tự trả | Chênh lệch giá; cùng chi trả theo thẻ; dịch vụ ngoài danh mục | Ghi riêng từng phần, cộng lại khi tư vấn | Phần cùng chi trả là tiền túi, không phải tiền BHYT |
| Tỷ lệ từ chối thanh toán | Theo tiền; theo hồ sơ; trước hay sau giải trình | Theo tiền, trước giải trình, theo tháng phát sinh dịch vụ | Hai cách tính cho hai con số khác hẳn nhau, không đặt chung một biểu đồ |
| Số ngày thu tiền | Gồm hay không tiền túi | Tính riêng từng bên trả | Tiền túi gần 0 ngày, gộp chung sẽ che đi nguồn trả chậm |
| Chi phí nhân sự | Gồm hay không thù lao bác sĩ cộng tác ghi ở dịch vụ mua ngoài | Gồm cả thù lao cộng tác | Bỏ sót làm cơ sở dùng nhiều bác sĩ cộng tác trông rẻ hơn thật |
| Biên EBITDA | Trên tổng doanh thu; trên doanh thu thuần | Ghi rõ mẫu số | Siloam năm 2025: 22,55% trên tổng doanh thu, 29,1% trên doanh thu thuần[41] |
| Tái nhập viện 30 ngày | Mọi nguyên nhân; chỉ ngoài kế hoạch; chỉ cùng nhóm bệnh | Ngoài kế hoạch, tính từ ngày ra viện lần đầu | Gộp truyền hóa chất, mổ thì hai sẽ làm tỷ lệ tăng giả |
| Nhiễm khuẩn | Trên số ca mổ; trên 1.000 ngày dùng thiết bị | Vết mổ theo ca mổ; viêm phổi thở máy theo ngày thở máy | Khác mẫu số thì không so được |
| Hài lòng | Tỷ lệ hài lòng thang 5; NPS thang 0-10 | Ghi rõ thang, thời điểm gửi và tỷ lệ phản hồi | 97,11% ở khảo sát 86 bệnh viện tại Hà Nội, 71,1% trong một nghiên cứu tại Bệnh viện Hoàn Mỹ Đà Lạt[75][76] |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Mã người bệnh**: một người có một mã trên toàn hệ thống; hồ sơ trùng làm thấp tỷ lệ quay lại và tỷ lệ tái nhập viện.
2. **Mã đợt điều trị**: nối được bệnh án, viện phí, dược, vật tư và hồ sơ giám định của cùng một ca.
3. **Mốc thời gian**: giờ in phiếu khác giờ bắt đầu khám; giờ mổ ghi tay hay được làm tròn 5-15 phút; kiểm tra mốc sau nhỏ hơn mốc trước.
4. **Trạng thái lịch hẹn**: tách hủy trước, dời lịch, đến trễ, không đến.
5. **Ngày vào và ngày ra**: thống nhất cách đếm ngày điều trị; số giường cập nhật theo từng đợt mở thêm.
6. **Doanh thu**: tách tạm ứng, chiết khấu, từ chối thanh toán, doanh thu bán thuốc.
7. **Vật tư**: phần xuất về kho khoa chưa gắn mã người bệnh làm chi phí mỗi ca thấp giả tạo.
8. **Mã bệnh**: theo dõi tỷ lệ mã "không xác định" và tỷ lệ ghi đủ bệnh kèm trước khi phân tích theo nhóm chẩn đoán.

Báo số dòng bị loại và lý do trong mọi kết quả.

## 3. Mã nối dữ liệu

```text
Người bệnh (mã duy nhất toàn hệ thống)
   → Lượt hẹn (kênh, ngày đặt, giờ hẹn, trạng thái)
      → Lượt khám (chuyên khoa, bác sĩ, giờ từng bước, chẩn đoán)
         → Chỉ định (xét nghiệm, chẩn đoán hình ảnh, giờ chỉ định, giờ có kết quả)
         → Đợt điều trị nội trú (ngày vào, ngày ra, khoa, giường, mã chẩn đoán chính và bệnh kèm)
            → Ca mổ (phòng, giờ vào, giờ ra, ê kíp) · Thuốc, vật tư xuất theo người bệnh · Sự cố, nhiễm khuẩn
            → Dòng viện phí (dịch vụ, giá, bên trả) → Hồ sơ giám định (lỗi, từ chối, giải trình) → Tiền thu, công nợ
   → Khảo sát hài lòng, lượt quay lại
Nguồn lực: giường theo ngày · lịch bác sĩ · ca trực điều dưỡng · giờ máy · chi phí kế toán theo khoa
```

Chỗ đứt thường gặp nhất nằm giữa bệnh án, viện phí và kế toán: mã đợt điều trị không theo tới kho vật tư, còn kế toán ghi chi phí theo khoa. Nối được ba nơi này thì mới tính được chi phí mỗi ca (PT 17) và thử kịch bản trả theo nhóm chẩn đoán (PT 16).

## 4. Vai trò nào dùng phân tích nào

| Vai trò | Câu hỏi chính | Phân tích nên đọc trước |
|---|---|---|
| Ban giám đốc, chủ đầu tư | Hệ thống có lãi không, cơ sở nào kéo lùi? | 05, 09, 18, 19, 20, 35, 36 |
| Kế hoạch tổng hợp, trưởng khoa khám bệnh | Người bệnh nghẽn ở đâu, lịch xếp đúng chưa? | 01, 02, 03, 04, 21 |
| Trưởng khoa nội trú, phòng mổ, chẩn đoán hình ảnh | Giường, phòng mổ, máy dùng tới đâu? | 05, 06, 07, 08, 28, 34 |
| Tài chính, kế toán | Doanh thu, chi phí và tiền mặt đi đâu? | 09, 10, 11, 15, 17, 18, 20, 24 |
| Phòng bảo hiểm, giám định | Vì sao bị từ chối, sẵn sàng cho cách trả mới chưa? | 12, 13, 14, 15, 16 |
| Điều dưỡng trưởng, nhân sự | Ca nào thiếu người, ai sắp nghỉ? | 22, 23, 24, 27 |
| Quản lý chất lượng, kiểm soát nhiễm khuẩn | Kết quả điều trị có an toàn không? | 25, 26, 27, 28, 29 |
| Marketing, chăm sóc khách hàng, khách doanh nghiệp | Người bệnh đến từ đâu, có quay lại không? | 02, 12, 29, 30, 31, 32 |
| Dược, vật tư, mua sắm | Tồn đúng chưa, dùng khác nhau vì sao? | 17, 33, 34 |
| Chuỗi phòng khám, trung tâm xét nghiệm (không có giường) | Lịch, máy và hợp đồng có hiệu quả không? | 01, 02, 03, 08, 09, 21, 29, 30, 31, 32 |
| Nhà đầu tư, bên mua bệnh viện | Lợi nhuận bền không, cơ sở mới bao giờ hòa vốn? | 05, 09, 13, 18, 20, 35, 36 |

Bệnh viện công dùng được phần vận hành, chất lượng và BHYT; phần giá, vốn và điểm hòa vốn cần điều chỉnh vì cơ chế giá và khấu hao khác.

**Doanh nghiệp giả định dùng trong mọi ví dụ của các file PT: "Hệ thống Bệnh viện Minh Họa".** Dùng lại bộ số này khi soạn case study để các con số khớp nhau:

| Mục (mỗi tháng) | Số giả định |
|---|---|
| Quy mô | Cơ sở 1: 200 giường, ổn định; cơ sở 2: 120 giường, mở được 12 tháng; ba phòng khám đa khoa |
| Lượt khám, ca nội trú | 60.000 lượt; 1.800 ca; 6.900 ngày điều trị |
| Công suất | Cơ sở 1 khoảng 82%, cơ sở 2 là 55%, toàn hệ thống 72% |
| Doanh thu | 90 tỷ đồng: tiền túi 40,5, BHYT 22,5, bảo hiểm tư nhân 18, doanh nghiệp 9 |
| Chi phí | Nhân sự 31,5; thuốc, vật tư 27; vận hành khác 13,5; khấu hao 7,2; lãi vay 4,5 |
| Kết quả | EBITDA 18 tỷ đồng (20%), lợi nhuận trước thuế 6,3 tỷ đồng (7%) |

## 5. Hệ thống dữ liệu, so sánh và biểu đồ

### 3.1 Dữ liệu bệnh viện nằm ở những hệ thống nào?

Mỗi chỉ số trong ebook lấy dữ liệu từ một hoặc vài hệ thống dưới đây; ở phòng khám nhỏ, một số "hệ thống" vẫn là bảng tính.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình |
|---|---|---|
| HIS | Hospital Information System, quản lý bệnh viện | Lượt khám, chỉ định, giường, viện phí |
| EMR | Electronic Medical Record, bệnh án điện tử | Chẩn đoán, diễn biến, y lệnh, tóm tắt ra viện |
| LIS | Laboratory Information System, xét nghiệm | Mẫu, thời gian trả kết quả, giá trị bất thường |
| RIS, PACS | Radiology Information System; Picture Archiving and Communication System | Ca chụp, giờ chụp, giờ đọc, hình ảnh |
| Phòng mổ | Phần mềm lịch mổ, gây mê hồi sức | Giờ vào, giờ rạch da, giờ ra, vật tư |
| Giám định | Cổng tiếp nhận dữ liệu giám định BHYT | Hồ sơ gửi, lỗi, số bị từ chối |
| Dược, vật tư | Phần mềm kho dược, vật tư | Tồn kho, hạn dùng, xuất theo người bệnh |
| ERP, kế toán | Enterprise Resource Planning, hoạch định nguồn lực | Chi phí, công nợ, tài sản, khấu hao |
| CRM | Customer Relationship Management, chăm sóc khách hàng | Đặt hẹn, cuộc gọi, kênh đến |
| Nhân sự, chất lượng | Chấm công, lịch trực; báo cáo sự cố, khảo sát | Giờ công, nghỉ việc, sự cố, điểm hài lòng |

**Bảng 3.1.** Các hệ thống chứa dữ liệu trong bệnh viện và phòng khám.

### 3.3 Ba loại so sánh giúp một con số có ý nghĩa

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Công suất giường tháng này so với cùng tháng năm trước | So tháng Tết với tháng thường |
| Với kế hoạch hoặc mục tiêu | Có đạt điều đã cam kết? | Doanh thu cơ sở mới so với phương án đầu tư | Kế hoạch đặt theo doanh thu, bỏ quên số ca |
| Với nhóm tương đồng | Ở mức nào so với cơ sở khác? | Ngày điều trị mổ ruột thừa giữa hai cơ sở | So hai bệnh viện có mức độ nặng của ca bệnh khác nhau |

**Bảng 3.2.** Ba loại so sánh và bẫy thường gặp.

### 3.4 Chọn đúng biểu đồ cho đúng câu hỏi

| Câu hỏi của người xem | Loại biểu đồ trong ebook | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường mục tiêu | PT 08, 12, 15, 24, 25, 33 |
| Nguyên nhân nào lớn nhất? | Pareto (thanh xếp hạng kèm đường lũy kế) | PT 11, 13, 27 |
| Thay đổi theo thời gian thế nào? | Đường, có đường ngưỡng | PT 05, 20, 26, 30, 35 |
| Phần nào làm tăng, làm giảm, hoặc mất ở bước nào? | Thác nước, thanh hai chiều, phễu | PT 01, 04, 07, 10, 16, 17, 18, 29, 31 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán, ma trận bốn ô | PT 19, 21, 28 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 03, 09 |
| Hiện tại và mục tiêu, thấp nhất và cao nhất? | Quả tạ | PT 06, 34 |
| So các nhóm trên một hoặc hai chỉ số? | Cột, cột nhóm, khung nhỏ | PT 02, 23, 32, 36 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 14, 22 |

**Bảng 3.3.** Chọn loại biểu đồ theo câu hỏi.

## 6. Sổ tay công thức

Công thức rút gọn; định nghĩa đầy đủ và biến thể nằm trong file PT.

| PT | Chỉ số | Công thức |
|---|---|---|
| [01](pt/PT01.md) | Tăng trưởng lượt khám | (Lượt kỳ này - Cùng kỳ) / Cùng kỳ |
| [02](pt/PT02.md) | Tỷ lệ không đến khám | Lượt hẹn không đến / Lượt hẹn đến kỳ |
| [03](pt/PT03.md) | Tỷ lệ thời gian có giá trị | (Khám + Cận lâm sàng) / Tổng thời gian |
| [04](pt/PT04.md) | Tỷ lệ thực hiện chỉ định nhập viện | Ca nhập viện / Người có chỉ định |
| [05](pt/PT05.md) | Công suất giường | Ngày điều trị nội trú / (Giường × Ngày) |
| [06](pt/PT06.md) | Ngày điều trị trung bình | Ngày điều trị nội trú / Ca ra viện |
| [07](pt/PT07.md) | Hiệu suất phòng mổ | Giờ có ca mổ / Giờ mở phòng |
| [08](pt/PT08.md) | Hiệu suất máy chẩn đoán | Ca quy đổi thực hiện / Ca có thể thực hiện |
| [09](pt/PT09.md) | Tỷ trọng nguồn chi trả | Doanh thu từ nguồn / Tổng doanh thu |
| [10](pt/PT10.md) | Doanh thu mỗi ca nội trú | Doanh thu nội trú / Ca ra viện |
| [11](pt/PT11.md) | Tỷ trọng doanh thu chuyên khoa | Doanh thu chuyên khoa / Tổng doanh thu |
| [12](pt/PT12.md) | Phần chênh lệch tự trả | (Giá bệnh viện - Giá BHYT) / Giá bệnh viện |
| [13](pt/PT13.md) | Tỷ lệ từ chối thanh toán | Tiền bị từ chối / Tiền đề nghị |
| [14](pt/PT14.md) | Tỷ lệ gửi sạch lần đầu | Hồ sơ không lỗi lần đầu / Hồ sơ gửi |
| [15](pt/PT15.md) | Số ngày thu tiền | Công nợ / Doanh thu bình quân ngày |
| [16](pt/PT16.md) | Lãi, lỗ mỗi ca theo nhóm chẩn đoán | Mức trả của nhóm - Chi phí mỗi ca |
| [17](pt/PT17.md) | Chi phí mỗi ca | Thuốc + Vật tư + Nhân sự + Phòng mổ + Giường + Chung |
| [18](pt/PT18.md) | Biên EBITDA | EBITDA / Doanh thu |
| [19](pt/PT19.md) | Biên đóng góp chuyên khoa | Lợi nhuận đóng góp của khoa / Doanh thu |
| [20](pt/PT20.md) | Doanh thu hòa vốn | Chi phí cố định / Tỷ lệ số dư đảm phí |
| [21](pt/PT21.md) | Tỷ lệ lấp đầy lịch khám | Khung giờ có người bệnh / Khung giờ mở |
| [22](pt/PT22.md) | Mức phủ ca trực | Điều dưỡng thực tế / Điều dưỡng cần |
| [23](pt/PT23.md) | Tỷ lệ nghỉ việc | Người nghỉ 12 tháng / Nhân viên bình quân |
| [24](pt/PT24.md) | Chi phí nhân sự trên doanh thu | Chi phí nhân sự / Doanh thu |
| [25](pt/PT25.md) | Tái nhập viện 30 ngày | Ca nhập viện lại ngoài kế hoạch / Ca ra viện |
| [26](pt/PT26.md) | Nhiễm khuẩn vết mổ | Ca nhiễm khuẩn vết mổ / Ca phẫu thuật |
| [27](pt/PT27.md) | Mật độ sự cố | Sự cố / Ngày điều trị × 1.000 |
| [28](pt/PT28.md) | Tỷ lệ tuân thủ phác đồ | Bước làm đúng / Bước bắt buộc |
| [29](pt/PT29.md) | NPS | % chấm 9-10 - % chấm 0-6 |
| [30](pt/PT30.md) | Tỷ lệ quay lại sau 12 tháng | Người quay lại / Người khám lần đầu |
| [31](pt/PT31.md) | Chi phí có một người bệnh mới | Chi phí marketing / Người bệnh mới |
| [32](pt/PT32.md) | Biên gói khám doanh nghiệp | (Doanh thu - Chi phí trực tiếp) / Doanh thu |
| [33](pt/PT33.md) | Số ngày tồn kho | Tồn kho / Giá trị sử dụng mỗi ngày |
| [34](pt/PT34.md) | Chỉ số chi phí vật tư | Vật tư mỗi ca / Trung vị × 100 |
| [35](pt/PT35.md) | Doanh thu mỗi giường mỗi tháng | Doanh thu tháng / Số giường |
| [36](pt/PT36.md) | NPV, thời gian hoàn vốn | Dòng tiền tăng thêm chiết khấu - Vốn đầu tư |

## 7. Thuật ngữ

| Viết tắt | Viết đầy đủ | Nghĩa tiếng Việt |
|---|---|---|
| BHYT | Bảo hiểm y tế | Bảo hiểm y tế do Nhà nước tổ chức |
| CAC | Customer Acquisition Cost | Chi phí để có một người bệnh mới |
| CRM | Customer Relationship Management | Quản lý quan hệ khách hàng, người bệnh |
| CT | Computed Tomography | Chụp cắt lớp vi tính |
| DRG | Diagnosis Related Group | Nhóm chẩn đoán, dùng để trả một mức cho mỗi ca |
| EBITDA | Earnings Before Interest, Taxes, Depreciation and Amortization | Lợi nhuận trước lãi vay, thuế và khấu hao |
| EMR | Electronic Medical Record | Bệnh án điện tử |
| ERP | Enterprise Resource Planning | Hoạch định nguồn lực doanh nghiệp |
| HIS | Hospital Information System | Hệ thống quản lý bệnh viện |
| ICD-10 | International Classification of Diseases, 10th Revision | Phân loại quốc tế về bệnh tật, phiên bản 10 |
| LIS | Laboratory Information System | Hệ thống quản lý xét nghiệm |
| MRI | Magnetic Resonance Imaging | Chụp cộng hưởng từ |
| NPS | Net Promoter Score | Chỉ số sẵn sàng giới thiệu |
| NPV | Net Present Value | Giá trị hiện tại ròng |
| PACS | Picture Archiving and Communication System | Hệ thống lưu trữ và truyền hình ảnh |
| RIS | Radiology Information System | Hệ thống quản lý chẩn đoán hình ảnh |
| TDABC | Time-Driven Activity-Based Costing | Tính chi phí theo thời gian hoạt động |
