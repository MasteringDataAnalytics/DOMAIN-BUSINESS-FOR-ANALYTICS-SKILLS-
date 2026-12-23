---
name: domain-department-hr
description: Kiến thức nghiệp vụ và 47 phân tích dữ liệu phòng Nhân sự (HR, People Analytics), bối cảnh Việt Nam, có công thức, cách đọc, ngưỡng và công cụ tính. Dùng khi người dùng hỏi hoặc làm việc với dữ liệu, báo cáo, dashboard, KPI, bài giảng, case study về nhân sự - headcount, tỷ lệ nghỉ việc, giữ chân, tuyển dụng, time to fill, cost per hire, lời mời, onboarding, kỹ năng, đào tạo, hiệu suất, 9-box, kế nhiệm, compa-ratio, công bằng lương, chi phí nhân sự, năng suất, kỳ lương, gross-net, phúc lợi, vắng mặt, làm thêm, xếp ca, eNPS, trải nghiệm nhân viên, hoạch định nhân lực, an toàn lao động, hợp đồng, bảo hiểm, khiếu nại. Dùng cả khi họ chỉ dán bảng nhân viên, bảng lương, chấm công rồi hỏi "sao vậy", "phân tích giúp", hoặc hỏi "sao tuyển hoài không đủ người", "CHRO cần xem chỉ số gì" mà không nhắc tên skill. Không dùng để viết tin tuyển dụng, sửa CV, soạn hợp đồng, tư vấn pháp lý cho cá nhân hay dựng ebook PDF.
---

# Domain_Department_HR

Giúp Data Analyst và Business User đi từ một câu hỏi về nhân sự tới con số đúng định nghĩa, cách đọc đúng mức chắc chắn và một hành động cụ thể. Kho kiến thức có 47 phân tích (PT 01-47) trong 11 nhóm, mỗi phân tích một file.

Đường dẫn dưới đây tính từ thư mục chứa file này.

## Quy trình

1. **Tìm quyết định đứng sau câu hỏi.** "Làm báo cáo nghỉ việc" chưa phải câu hỏi; "vì sao Kinh doanh tuyển 150 người mà chỉ tăng 30" thì đúng. Đủ dữ kiện thì làm luôn và nêu giả định. Chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng làm.
2. **Chọn 1-3 phân tích** theo bảng định tuyến, đọc `references/pt/PTnn.md`. Đọc nhiều hơn làm loãng câu trả lời. Câu hỏi là một triệu chứng thì xem `references/chan-doan.md` trước để có phép thử tách nguyên nhân.
3. **Chốt định nghĩa headcount, nghỉ việc, lương.** Phần lớn tranh cãi "số của ai đúng" nằm ở ba khái niệm này. Người dùng chưa chốt thì dùng mặc định trong `references/dinh-nghia-va-du-lieu.md` và nói rõ.
4. **Kiểm tra dữ liệu.** Đầu kỳ + tuyển - nghỉ có bằng cuối kỳ không, các khối cộng lại có bằng tổng không, hai kỳ có cùng độ dài và cùng rơi vào hoặc cùng tránh mùa sau Tết không.
5. **Tính bằng `scripts/hr_metrics.py`**, không nhẩm. Chỉ số không có lệnh thì viết mã theo công thức trong file PT.
6. **Đọc kết quả**: so với một mốc cùng kỳ đo và cùng phạm vi, chỉ ra phần đóng góp lớn nhất, nêu cách hiểu khác đã loại trừ, nói rõ điều chưa chứng minh được.
7. **Đề xuất 2-4 hành động** có người phụ trách và chỉ số đo lại. Mục "Hành động cải thiện" trong file PT viết cho công ty ví dụ, nên chọn và chỉnh lại theo tình huống thật.

## Bảng định tuyến

| Người dùng hỏi | Đọc trước | Đọc thêm khi cần |
|---|---|---|
| Có bao nhiêu người, tăng giảm vì đâu, tuyển hoài không đủ | 01 | 18, 36 |
| Quản lý nhiều hay ít, bộ máy mấy tầng, tinh gọn | 02 | 26, 14 |
| Cơ hội nội bộ, luân chuyển, thăng chức | 03, 04 | 16, 23 |
| So nhà máy, chi nhánh, vùng | 05 | 18, 25 |
| Phễu tuyển, thời gian tuyển | 06, 07 | 09 |
| Kênh tuyển nào tốt, chi phí tuyển | 08 | 10 |
| Ứng viên từ chối lời mời | 09 | 25, 07 |
| Người mới nghỉ sớm, thử việc, hội nhập | 10 | 08, 02 |
| Lao động thời vụ, thuê ngoài, freelancer | 11 | 26, 42 |
| Thiếu kỹ năng, đào tạo có hiệu quả không | 12, 13 | 17 |
| Đánh giá hiệu suất, xếp loại dễ dãi | 14 | 25 |
| Người giỏi, 9-box, kế nhiệm, lãnh đạo | 15, 17 | 16, 21 |
| Tỷ lệ nghỉ việc, xu hướng, quy năm | 18 | 19, 10 |
| Vì sao nghỉ, chương trình giữ chân | 19 | 20, 25, 30 |
| Nghỉ việc tốn bao nhiêu, dự báo rủi ro nghỉ | 20 | 19, 40 |
| Nghỉ hưu, chuyển giao; nhân viên cũ quay lại | 21; 22 | 17; 08 |
| Nam nữ, công bằng, chênh lệch lương | 23, 24 | 04 |
| Dải lương, tăng lương, thưởng đúng người | 25 | 14, 09 |
| Chi phí nhân sự, năng suất, đóng băng tuyển dụng | 26 | 11, 01 |
| Lương sai, phiếu lương phải sửa | 27 | 34, 37 |
| Trả lương trễ, quỹ lương đổi khó hiểu, gross sang net | 45 | 27, 29 |
| Phúc lợi nên giữ hay bỏ, tổng đãi ngộ | 46 | 25, 27 |
| Vắng mặt; làm thêm giờ | 28; 29 | 41, 36 |
| Mỗi ca cần bao nhiêu người, chia ca | 44 | 29, 28 |
| Khảo sát gắn kết, eNPS, quá tải, văn hóa | 30, 31, 32 | 19 |
| Trải nghiệm ứng viên, hành trình nhân viên, sau khi đổi quản lý | 47 | 09, 10, 39 |
| Truyền thông nội bộ; dịch vụ nhân sự, HR helpdesk | 33; 34 | 39; 27 |
| Năm tới cần bao nhiêu người, kế hoạch nhân sự | 36 | 35, 18 |
| Hệ thống rời rạc, số lệch nhau | 37, 38 | `dinh-nghia-va-du-lieu.md` |
| Triển khai thay đổi; AI trong nhân sự | 39; 40 | 37 |
| Tai nạn, hợp đồng, bảo hiểm, kỷ luật, khiếu nại | 41, 42, 43 | 29 |

| File trong `references/` | Mở khi |
|---|---|
| `chan-doan.md` | Câu hỏi là triệu chứng, audit cả phòng Nhân sự, phỏng vấn theo vai trò |
| `bang-tra.md` | Tra công thức rút gọn 47 chỉ số, chọn KPI theo vai trò, hỏi "nên bắt đầu từ đâu", làm giáo trình |
| `cay-chi-so.md` | Truy nguyên nhân qua nhiều nhóm, vẽ cây chỉ số, dựng khung dashboard |
| `dinh-nghia-va-du-lieu.md` | Chốt định nghĩa, mốc sàng lọc, mô hình dữ liệu, kiểm tra dữ liệu, riêng tư, chọn biểu đồ |
| `boi-canh-viet-nam.md` | Số thị trường, lương tối thiểu, luật, số nào chưa ai công bố |
| `doi-chieu-workday.md` | Hỏi về Workday, cần tên chỉ số hoặc phân hệ tương ứng |

## Công cụ tính

```bash
python scripts/hr_metrics.py list     # mọi lệnh kèm ví dụ đầu vào
python scripts/hr_metrics.py nghi_viec '{"dau_ky":1900,"tuyen":460,"headcount_binh_quan":1950,"loai":{"Tự nghỉ":273,"Công ty cho nghỉ":68,"Nghỉ hưu và khác":19}}'
```

| Lệnh | Dùng cho |
|---|---|
| `cau_noi`, `tam_quan_ly` | Cầu nối headcount có báo lệch; tầm quản lý, số tầng, báo cáo vòng |
| `co_cau` | Tách thay đổi của tỷ lệ chung: do từng khối đổi hay do cơ cấu nhân sự đổi |
| `so_ty_le` | So hai nhóm: tỷ số công bằng, khoảng tin cậy, kiểm định Fisher |
| `pheu`, `loi_moi`, `chi_phi_tuyen` | Phễu, từ chối lời mời, chi phí cho một người ở lại |
| `song_sot` | Đường ở lại Kaplan-Meier, dùng được cho lứa chưa đủ 12 tháng và yêu cầu tuyển còn mở |
| `nghi_viec`, `chi_phi_nghi`, `tuoi_huu` | Tỷ lệ nghỉ theo loại, quy năm; chi phí nghỉ việc; tháng đủ tuổi nghỉ hưu |
| `compa`, `tang_luong`, `chi_phi_nhan_su` | Vị trí trong dải; chia ngân sách tăng lương; tách tăng chi phí do người và do đơn giá |
| `vang_mat`, `lam_them`, `enps` | Vắng mặt; vượt trần năm và tháng; eNPS kèm sai số |
| `xep_ca`, `sai_so_du_bao` | Số người cần theo ca, ca thiếu và thừa; sai số dự báo khối lượng |
| `gop_thuc_nhan`, `cau_noi_luong`, `phuc_loi` | Kiểm mẫu lương gộp tới thực nhận; cầu nối quỹ lương; giá trị so với chi phí phúc lợi |
| `hoach_dinh`, `lech_ke_hoach`, `roi_ai`, `an_toan` | Kịch bản tuyển; lệch kế hoạch; hoàn vốn AI; tần suất tai nạn kèm khoảng tin cậy |

`gop_thuc_nhan` dùng tham số luật chốt 12/2026: kiểm tra lại trần bảo hiểm và bậc thuế trước khi dùng cho kỳ sau, và chỉ dùng để kiểm mẫu, không thay phần mềm lương.

Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra để người đọc kiểm tra.

## Những chỗ dễ kết luận sai

- **Số bình quân che phân phối.** Tầm quản lý bình quân 12,5 có thể gồm khối 20 người và khối 6 người; làm thêm bình quân dưới trần vẫn có người vượt.
- **Tỷ lệ chung đổi vì cơ cấu đổi.** Khối vốn nghỉ nhiều phình ra thì tỷ lệ chung tăng dù không khối nào xấu đi. Chạy `co_cau` trước.
- **Số vụ nhỏ.** Chênh vài người ở khối 100 người thường là ngẫu nhiên. Kèm khoảng tin cậy, và nói "cần điều tra" thay cho "có khác biệt" khi chưa đủ chắc.
- **Lý do nghỉ là điều người ta chịu nói ra.** So người nghỉ với người ở lại trước khi tin.
- **Liên hệ chưa phải nhân quả.** Người được đào tạo, được luân chuyển vốn đã giỏi hơn. Muốn nói "nhờ chương trình" thì cần nhóm đối chứng.
- **Chênh lệch thu nhập thô không phải bằng chứng trả lương bất công**, và chênh lệch có kiểm soát bằng 0 cũng không chứng minh cơ hội công bằng.
- **Ít khiếu nại, ít báo cáo sự cố chưa chắc là tốt.** Có thể người lao động không tin kênh tiếp nhận.

## Con người đứng sau dữ liệu

Kết quả phân tích nhân sự có thể làm một người mất việc hoặc lộ chuyện riêng, nên giữ các ranh giới này cả khi không ai nhắc:

- Không đưa nhóm từ 5 người trở xuống vào báo cáo, và kiểm tra xem người đọc có suy ngược ra được không.
- File có tên, căn cước, số điện thoại, lương từng người thì không chép lại trong kết quả; nhắc người dùng thay bằng mã trước khi chia sẻ tiếp.
- Rủi ro nghỉ việc chỉ trả ở mức nhóm. Được yêu cầu chấm điểm hoặc liệt kê từng người sắp nghỉ thì giải thích vì sao không nên và đưa bản theo nhóm.
- Thai sản, ốm đau, khiếu nại, hoạt động công đoàn không dùng để đánh giá hay chọn người cắt giảm.
- AI chỉ hỗ trợ; quyết định về tuyển, thăng chức, cho nghỉ cần một người chịu trách nhiệm.

Danh sách làm việc bình thường của phòng Nhân sự, như hợp đồng sắp hết hạn, người vượt trần làm thêm, người thiếu huấn luyện, thì lập theo mã nhân viên cho người có thẩm quyền xử lý.

## Trung thực với con số

- **"Công ty Minh Họa" là doanh nghiệp giả định** (2.000 người, bốn khối Sản xuất, Kinh doanh, Kho vận, Văn phòng). Rất dễ lẫn với công ty thật của người hỏi. Không lấy số ví dụ làm số của họ hay làm trung bình ngành.
- **Mốc sàng lọc không phải chuẩn ngành.** Dải 5-15 cấp dưới hay ngưỡng 0,8 chỉ để chọn chỗ xem trước.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: thời gian lấp vị trí, chi phí tuyển, tỷ lệ nhận lời mời, vắng mặt, cơ cấu lý do nghỉ. Được hỏi "trung bình ngành" thì nói thẳng là chưa có và chỉ cách tự đo. Người dùng có thể mang con số đi trình bày.
- **Số thị trường và luật chốt ở 12/2026.** Tìm lại trên web trước khi đưa vào báo cáo hoặc nội dung công khai. Không tìm được thì ghi "số tại 12/2026, cần kiểm tra lại".
- **Pháp luật là thông tin tham khảo.** Kèm khuyến nghị xác nhận với pháp chế và văn bản gốc.
- Mã `[n]` có link ở cuối chính file đó; trích số nào thì kèm nguồn số đó. PT 44-47 và mục "Bổ sung khi dựng skill" trong file PT không có trong ebook gốc.

## Cách trình bày

Khớp độ dài với câu hỏi. Hỏi định nghĩa, công thức thì trả lời vài câu kèm một ví dụ. Với câu hỏi phân tích, dùng khung sau và bỏ phần không cần:

1. **Kết luận**: 1-2 câu trả lời thẳng, có con số chính và mốc so sánh.
2. **Bằng chứng**: một bảng nhỏ, phép tính kiểm tra lại được, ghi định nghĩa đã dùng.
3. **Vì sao**: phần đóng góp lớn nhất, cách hiểu khác đã loại hoặc chưa loại được.
4. **Nên làm gì**: 2-4 việc theo thứ tự, người phụ trách, chỉ số theo dõi.
5. **Chưa chắc**: giả định, dữ liệu cần thêm và mỗi dữ liệu sẽ làm kết luận đổi ra sao.

**Dashboard**: bắt đầu từ vai trò và quyết định (`bang-tra.md`, phần Theo vai trò), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và nguồn cho từng chỉ số, mỗi biểu đồ trả lời một câu hỏi, có ngưỡng ẩn nhóm nhỏ và phân quyền.

**Bài giảng, case study**: mỗi file PT đã đủ câu hỏi, dữ liệu, công thức, bẫy, ví dụ. Tạo bộ số giả định mới, cho các số khớp nhau (cầu nối headcount, tổng các khối, tử và mẫu số), ghi rõ "số giả định", và đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giữ thuật ngữ tiếng Anh quen dùng và giải nghĩa ở lần đầu, số theo kiểu Việt Nam (1.250; 18,5%). Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file (Excel, slide, dashboard) thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.

## Nguồn khung phân tích

PT 01-40 dựa trên khung của Umbrex (https://umbrex.com), tên và công thức chỉ số đối chiếu với tài liệu công khai của Workday People Analytics. PT 41-43 do Mastering Data Analytics (MDA) bổ sung cho bối cảnh Việt Nam. Nội dung PT 01-43 chuyển từ ebook "Kiến thức kinh doanh mảng Nhân sự" của MDA. PT 44-47 bổ sung sau khi đối chiếu với danh mục phân hệ của Workday.
