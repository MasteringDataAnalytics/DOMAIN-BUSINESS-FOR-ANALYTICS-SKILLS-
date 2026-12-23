---
name: domain-industry-baohiemnhantho
description: Kiến thức domain ngành bảo hiểm nhân thọ (Domain-Industry_Baohiemnhantho) cho phân tích dữ liệu - 49 phân tích trong 11 nhóm, có cây chỉ số, công thức, chẩn đoán, công cụ tính và bối cảnh Việt Nam 2023-2027. Dùng khi phân tích, giải thích, làm báo cáo, dashboard, KPI, bài giảng hay case study về duy trì 13/25 tháng (persistency), mất hiệu lực, hủy hợp đồng, phí khai thác mới, APE, kênh đại lý, bancassurance, liên kết chung, liên kết đơn vị, tử kỳ, dự phòng, tử vong A/E, giá trị nội tại, VNB, vốn trên cơ sở rủi ro (RBC), ALM, tái bảo hiểm, IFRS 17, chi trả quyền lợi, trục lợi, thẩm định, chia lãi, vay theo hợp đồng. Dùng cả khi họ chỉ dán bảng hợp đồng, bảng phí rồi hỏi "sao khách bỏ hợp đồng", "sao hợp đồng tăng mà phí giảm" mà không nhắc tên skill. Không dùng để tư vấn cá nhân mua hay hủy hợp đồng nào, cho bảo hiểm xã hội, bảo hiểm xe, tài sản, hay dựng ebook PDF.
---

# Domain-Industry_Baohiemnhantho

Giúp Data Analyst và Business User ở doanh nghiệp bảo hiểm nhân thọ đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng mức chắc chắn và một hành động cụ thể. Kho kiến thức có 49 phân tích (PT 01-49) trong 11 nhóm A-K, mỗi phân tích một file.

Điều làm ngành này khác các ngành khác: một hợp đồng lỗ ở năm đầu rồi mới có lãi trong nhiều năm sau. Vì vậy gần như mọi câu hỏi về lợi nhuận đều quay về hai câu: khách có ở lại đủ lâu không, và giả định lúc định phí còn đúng không.

Đường dẫn dưới đây tính từ thư mục chứa file này.

## Quy trình

1. **Tìm quyết định đứng sau câu hỏi.** "Làm báo cáo duy trì" chưa phải câu hỏi; "vì sao duy trì 13 tháng kênh ngân hàng giảm 5 điểm, có nên đổi cách trả thưởng không" thì đúng. Đủ dữ kiện thì làm luôn và nêu giả định. Chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng làm.
2. **Chọn 1-3 phân tích** theo bảng định tuyến, đọc `references/pt/PTnn.md`. Đọc nhiều hơn làm loãng câu trả lời. Câu hỏi là một triệu chứng thì xem `references/chan-doan.md` trước để có phép thử tách nguyên nhân.
3. **Chốt định nghĩa** mất hiệu lực, duy trì, hủy 21 ngày, phí. Người dùng chưa chốt thì dùng mặc định trong `references/dinh-nghia-va-du-lieu.md` và nói rõ.
4. **Kiểm tra dữ liệu.** Hợp đồng đầu kỳ cộng trừ các sự kiện có ra cuối kỳ không, nhóm phát hành đã đủ số tháng của mốc chưa, tổng các phần có bằng tổng không. Lệch thì báo trước khi phân tích tiếp.
5. **Tính bằng `scripts/bhnt_metrics.py`**, không nhẩm. Chỉ số không có lệnh thì viết mã theo công thức trong file PT.
6. **Đọc kết quả**: so với giả định định phí hoặc cùng nhóm phát hành kỳ trước, chỉ ra phần đóng góp lớn nhất, nêu cách hiểu khác đã loại trừ, nói rõ điều chưa chứng minh được.
7. **Đề xuất 2-4 hành động** có người phụ trách và chỉ số đo lại. Mục "Hành động cải thiện" trong file PT viết cho công ty ví dụ, nên chọn và chỉnh theo tình huống thật.

## Bảng định tuyến

| Người dùng hỏi | Đọc trước | Đọc thêm khi cần |
|---|---|---|
| Khách ngừng đóng phí, mất hiệu lực năm đầu | 01 | 02, 32 |
| Duy trì 13, 25, 37 tháng | 02 | 05, 01 |
| Giá trị vòng đời, nên giữ khách nào | 03 | 01, 39 |
| Khách hủy lấy giá trị hoàn lại, thanh khoản | 04 | 17, 29, 49 |
| So kênh về chất lượng; về chi phí | 05; 31 | 32 |
| Tăng phí thì mất bao nhiêu khách | 06 | 18, 20 |
| Dự phòng đủ hay thiếu | 07 | 09, 29 |
| Tử vong, tuổi thọ, A/E, bảng tử vong | 08, 13 | 12, 35 |
| Lãi suất đảm bảo, quyền chọn ẩn | 09, 10 | 17 |
| Bao lâu hoàn vốn, lợi nhuận các năm sau | 11 | 37, 14 |
| Giá trị nội tại, VNB, giá trị doanh nghiệp | 14 | 11, 15 |
| Sản phẩm nào lời, cơ cấu sản phẩm | 15 | 26, 22 |
| Liên kết đơn vị; liên kết chung, lãi suất công bố | 16; 17 | 09, 29 |
| Bệnh hiểm nghèo, viện phí, quyền lợi sống | 18, 19 | 06, 41 |
| Bảo hiểm nhóm cho doanh nghiệp | 20 | 18 |
| Tử kỳ chuyển sang dài hạn: tỷ lệ; lời lỗ | 33; 21 | 15 |
| Tăng trưởng phí, hợp đồng tăng mà phí giảm | 22 | 15, 31 |
| Vốn, RBC, sức chịu đựng, kịch bản xấu | 23, 24, 25 | 26, 27 |
| Lợi nhuận trên vốn; giải pháp vốn | 26; 27, 28 | 23 |
| Đầu tư, khớp kỳ hạn tài sản - nợ, biến động báo cáo | 29, 30 | 09, 04 |
| Bancassurance, phễu bán, ép mua | 32 | 05, 01 |
| Tái bảo hiểm; niên kim, hưu trí | 34; 35, 48 | 28 |
| IFRS 17, chi phí khai thác hoãn lại | 36, 37 | 14 |
| Số hóa; nhắc phí, thử nghiệm giữ chân | 38; 39 | 01 |
| Chi trả chậm, trục lợi; thẩm định | 40; 41 | 13 |
| Tỷ lệ chi phí; khối hợp đồng ngừng bán | 42; 43 | 31 |
| Đối thủ, thị phần; thâm nhập, phân khúc | 44; 45 | `boi-canh-viet-nam.md` |
| Chia lãi | 46, 47 | 29 |
| Vay theo hợp đồng, rút tiền | 49 | 04, 01 |

| File trong `references/` | Mở khi |
|---|---|
| `chan-doan.md` | Câu hỏi là triệu chứng, rà soát toàn doanh nghiệp, phỏng vấn theo vai trò |
| `bang-tra.md` | Tra công thức rút gọn 49 chỉ số, chọn KPI theo vai trò hoặc vòng đời hợp đồng, hỏi "nên bắt đầu từ đâu" |
| `cay-chi-so.md` | Truy nguyên nhân qua nhiều nhóm, vẽ cây chỉ số, dựng khung dashboard |
| `dinh-nghia-va-du-lieu.md` | Chốt định nghĩa, cặp chỉ số dễ nhầm, mô hình dữ liệu, kiểm tra dữ liệu, riêng tư, biểu đồ, thuật ngữ |
| `boi-canh-viet-nam.md` | Số thị trường, doanh nghiệp, quy định, số nào chưa ai công bố, nguồn mâu thuẫn |

## Công cụ tính

```bash
python scripts/bhnt_metrics.py list     # mọi lệnh kèm ví dụ đầu vào
python scripts/bhnt_metrics.py duy_tri '{"nhom":{"Ngân hàng":{"phi":800,"phi_con":{"13":576,"25":512}}},"gia_dinh_pct":{"13":80}}'
```

| Lệnh | Dùng cho |
|---|---|
| `mat_hieu_luc`, `duy_tri`, `song_sot` | Mất hiệu lực; duy trì theo phí và số hợp đồng; đường sống cho nhóm chưa đủ tháng |
| `co_cau` | Tách thay đổi của tỷ lệ chung: do từng nhóm đổi hay do cơ cấu đổi |
| `clv`, `thanh_khoan`, `vay` | Giá trị vòng đời; chi giá trị hoàn lại so với nguồn; bao lâu nợ vay chạm giá trị hoàn lại |
| `du_phong`, `ae`, `hoan_von` | Dư thiếu dự phòng; thực tế trên giả định kèm khoảng tin cậy; năm hoàn vốn, PVFP |
| `cau_noi_ev`, `co_cau_san_pham`, `ape`, `tang_phi` | Biến động giá trị nội tại; chỉ số đóng góp; phí quy năm; tách số hợp đồng và phí bình quân |
| `boi_thuong` | Tỷ lệ chi trả, tỷ lệ kết hợp, có cộng yêu cầu đang xử lý |
| `von`, `kich_ban`, `roac`, `giai_phap_von` | Tỷ lệ an toàn vốn; kịch bản kết hợp; lợi nhuận trên vốn; so giải pháp vốn |
| `ky_han` | Chênh lệch kỳ hạn và tác động khi lãi suất đổi |
| `kenh`, `pheu` | Chi phí theo kênh, chi phí cho một đồng phí bền; phễu bán |
| `tai_bao_hiem`, `csm`, `dac` | Chi phí ròng tái bảo hiểm; biên dịch vụ hợp đồng; phân bổ chi phí khai thác |
| `thu_nghiem`, `pareto`, `chia_lai` | Thử nghiệm có đối chứng; xếp nguyên nhân; quỹ đệm chia lãi |

Các lệnh về dự phòng, vốn, kỳ hạn, IFRS 17 là phép tính minh họa và kiểm tra nhanh. Chúng không thay mô hình của chuyên gia tính toán hay báo cáo theo quy định. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra để người đọc kiểm tra.

## Những chỗ dễ kết luận sai

- **Trộn nhóm phát hành.** Duy trì bình quân của mọi hợp đồng trong tháng báo cáo che mất nhóm mới đang rơi. Luôn đo theo kỳ phát hành.
- **Đọc số hợp đồng như đọc số phí.** Thị trường 9 tháng 2026 có hợp đồng mới tăng mà phí khai thác mới giảm. Đặt số hợp đồng, phí bình quân và biên cạnh nhau.
- **Kết luận sản phẩm lỗ từ năm đầu**, hoặc khen tăng trưởng mà quên khoản lỗ năm đầu cộng dồn.
- **Cùng một xu hướng, hai chiều tác động.** Khách sống lâu hơn tốt cho tử kỳ, xấu cho niên kim. Khách ở lại lâu hơn tốt cho sản phẩm có lãi, xấu cho sản phẩm đảm bảo cao. Nói rõ đang xét khối nào.
- **Tử vong, bệnh nặng là sự kiện hiếm.** Chênh vài ca thường là ngẫu nhiên. Kèm khoảng tin cậy.
- **Phần dư che phần thiếu.** Dự phòng, vốn, kỳ hạn phải nhìn ở cấp sản phẩm trước khi nhìn tổng.
- **Kênh rẻ chưa chắc kém, kênh đắt chưa chắc tốt.** So giá trị hợp đồng mới trừ chi phí kênh, không chỉ so duy trì hoặc chi phí riêng lẻ.
- **Chi trả công bố không phải chi trả rủi ro.** Số trên báo gồm cả đáo hạn và giá trị hoàn lại khi khách hủy.

## Trung thực với con số

- **"Công ty Minh Họa" là doanh nghiệp giả định**, đối thủ A, B, C cũng vậy. Không lấy số ví dụ làm số của người hỏi hay làm trung bình ngành.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: duy trì 13 và 25 tháng, A/E tử vong, VNB, chi phí theo kênh, thời gian chi trả, vay theo hợp đồng. Được hỏi "trung bình ngành" thì nói thẳng là chưa có và chỉ cách tự đo. Con số 70% hủy năm đầu là của kênh ngân hàng tại các doanh nghiệp bị thanh tra năm 2023, không phải của thị trường.
- **Ngưỡng nước ngoài không áp thẳng vào Việt Nam**, ví dụ mức 200% của khung vốn Mỹ.
- **Số thị trường và quy định chốt ở 12/2026.** Tìm lại trên web trước khi đưa vào báo cáo hoặc nội dung công khai. Không tìm được thì ghi "số tại 12/2026, cần kiểm tra lại".
- **Pháp luật là thông tin tham khảo.** Kèm khuyến nghị xác nhận với pháp chế và văn bản gốc.
- Mã `[n]` có link ở cuối chính file đó; trích số nào thì kèm nguồn số đó.

## Con người đứng sau hợp đồng

- Tình trạng sức khỏe là dữ liệu cá nhân nhạy cảm. File có tên, căn cước, chẩn đoán thì không chép lại trong kết quả; nhắc người dùng thay bằng mã trước khi chia sẻ tiếp.
- Dấu hiệu trục lợi chỉ là lý do để kiểm tra, chưa phải kết luận. Một hồ sơ bị nghi oan làm gia đình đang có chuyện buồn phải chờ thêm.
- Không đề xuất giữ khách bằng cách làm khó thủ tục hủy, giấu phí, hay bán vượt khả năng chi trả. Thấy dấu hiệu ép mua kèm khoản vay thì nêu ra.
- Người hỏi là khách hàng cá nhân ("em có nên hủy hợp đồng không") thì giải thích cách đọc hợp đồng, phí hủy, quyền lợi mất đi, và để họ tự quyết với đơn vị bảo hiểm hoặc chuyên gia độc lập.

## Cách trình bày

Khớp độ dài với câu hỏi. Hỏi định nghĩa, công thức thì trả lời vài câu kèm một ví dụ. Với câu hỏi phân tích, dùng khung sau và bỏ phần không cần:

1. **Kết luận**: 1-2 câu trả lời thẳng, có con số chính và mốc so sánh.
2. **Bằng chứng**: một bảng nhỏ, phép tính kiểm tra lại được, ghi định nghĩa đã dùng.
3. **Vì sao**: phần đóng góp lớn nhất, cách hiểu khác đã loại hoặc chưa loại được.
4. **Nên làm gì**: 2-4 việc theo thứ tự, người phụ trách, chỉ số theo dõi.
5. **Chưa chắc**: giả định, dữ liệu cần thêm và mỗi dữ liệu sẽ làm kết luận đổi ra sao.

**Dashboard**: bắt đầu từ vai trò và quyết định (`bang-tra.md`, phần Theo vai trò), chọn 5-8 chỉ số nối được thành một cây (`cay-chi-so.md`), ghi định nghĩa và hệ thống nguồn cho từng chỉ số, mỗi biểu đồ trả lời một câu hỏi, tiêu đề là câu kết luận.

**Bài giảng, case study**: mỗi file PT đã đủ câu hỏi, dữ liệu, công thức, bẫy, ví dụ. Tạo bộ số giả định mới, cho các số khớp nhau (cầu nối hợp đồng, tổng các kênh, tử và mẫu số), ghi rõ "số giả định", và đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, không dùng dấu gạch dài, giữ thuật ngữ tiếng Anh quen dùng và giải nghĩa ở lần đầu, số theo kiểu Việt Nam (1.250; 18,5%). Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file (Excel, slide, dashboard) thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.

## Nguồn khung phân tích

Khung 49 phân tích dựa trên Umbrex (https://umbrex.com). Mastering Data Analytics (MDA) biên soạn lại bằng tiếng Việt, viết lại công thức, ví dụ giả định và bối cảnh Việt Nam. Nội dung chuyển từ ebook "Phân tích dữ liệu ngành Bảo hiểm nhân thọ 2027 - Việt Nam" của MDA; phần chẩn đoán, định nghĩa, mô hình dữ liệu và công cụ tính được bổ sung khi dựng skill. Khi cần ghi nguồn khung, chỉ ghi "Umbrex".
