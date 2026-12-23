---
name: domain-industry-hangkhong
description: 'Kiến thức domain ngành Hàng không Việt Nam (Domain-Industry_Hangkhong) - 40 phân tích dữ liệu, 9 nhóm: mạng đường bay và thị trường, đội tàu bay, hiệu quả vận hành, doanh thu và lợi suất, trải nghiệm và khách hàng thân thiết, pháp lý an toàn môi trường, chi phí và tài chính, liên minh, công nghệ; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về hãng bay, kể cả khi không nhắc tên skill - ASK, RPK, hệ số sử dụng ghế, RASK, CASK, yield, hòa vốn ghế, đúng giờ, tàu bay về muộn, slot, giờ khai thác tàu, MRO, nằm đất, nhiên liệu Jet A1, phòng ngừa giá, tankering, doanh thu phụ trợ, định giá động, giá trần vé, điểm thưởng, thuê khô và thuê ướt, liên danh, CORSIA, Long Thành; câu như "vì sao khách tăng mà lỗ". Không dùng cho quyết định khai thác bay, an toàn bay hay dựng ebook PDF.'
---

# Domain-Industry_Hangkhong

Giúp Data Analyst và Business User trong hãng hàng không, cảng hàng không và đơn vị phục vụ mặt đất đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động phù hợp với ràng buộc khai thác. Nền tảng là 40 phân tích (PT 01-40) chia 9 nhóm, đi từ mạng bay tới đội tàu, vận hành, doanh thu, chi phí và đối tác, dựa trên khung của Umbrex, được Mastering Data Analytics (MDA) biên soạn lại cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("khách tăng mà lỗ") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: kiến thức ngành, dữ liệu, cách làm, công thức, diễn giải, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `I.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối, bản đồ phân tích, mốc tham chiếu, sổ tay công thức, thuật ngữ | `references/conventions.md` |
| Chỉ số nền, chuỗi giá trị, thị trường, hai hãng niêm yết, nhiên liệu 2026, hạ tầng, pháp lý, chỉ số 2027, số liệu vênh | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/airline_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Mạng đường bay và thị trường | 01-07 | Hub, đường bay vệ tinh, lợi nhuận đường bay, mùa vụ, mở đường bay mới, trùng lặp với đối thủ, quyền vận chuyển |
| B. Đội tàu bay và tài sản | 08-12 | Khai thác đội tàu, mua hay thuê, nhiên liệu theo loại tàu, bảo dưỡng và nằm đất, huấn luyện phi công |
| C. Hiệu quả vận hành | 13-21 | Hệ số ghế, MRO, đúng giờ, nguồn lực sân bay, tổ bay, cấu hình khoang, khai thác mặt đất, phí sân bay, luồng hành khách |
| D. Doanh thu và lợi suất | 22-27 | Định giá động, doanh thu phụ trợ, hàng hóa, lợi suất theo nhóm khách, dịch vụ trên chuyến bay, chi phí đổi thưởng |
| E. Trải nghiệm và khách hàng thân thiết | 28-29 | Trải nghiệm hành khách, mức hài lòng với chương trình thân thiết |
| F. Pháp lý, an toàn và môi trường | 30-32 | Môi trường và bền vững, thời tiết, an toàn và báo cáo sự cố |
| G. Chi phí và tài chính | 33-37 | Nhiên liệu và phòng ngừa giá, nợ và thuê tàu, chi phí theo sân bay, tankering, gian lận vé |
| H. Liên minh và đối tác | 38-39 | Đánh giá liên minh, liên danh, cộng hưởng doanh thu |
| I. Công nghệ và chuyển đổi số | 40 | Năng lực công nghệ |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo đường bay") thành câu hỏi ("vì sao đường bay Hà Nội - Phú Quốc lỗ dù hệ số ghế 88%?"). Đủ dữ kiện thì làm luôn và nêu giả định.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md`. Chủ đề thì vào `index.md`.
3. **Khóa thước đo.** Ba chỗ hay lệch nhất: khách thông qua cảng hay khách vận chuyển (khách nội địa được đếm ở cả hai đầu); đúng giờ đo lúc cất cánh hay lúc đến, ngưỡng 15 phút; tỷ trọng phụ trợ trên doanh thu vận tải hay tổng doanh thu (41% và 17,4% có thể cùng mô tả một hãng). Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Chuyến hủy, chuyến chuyển hướng, chuyến kỹ thuật lẫn vào chuyến thương mại; khách miễn phí, khách đổi thưởng, trẻ em dưới 2 tuổi; tàu thuê ướt. Báo số dòng bị loại và lý do.
5. **Tính bằng script, không nhẩm.** Hệ số ghế toàn mạng là RPK chia ASK, không lấy bình quân các chặng.
6. **So với mốc phù hợp**: cùng mùa năm trước, cùng độ dài chặng, cùng loại tàu. CASK chặng ngắn luôn cao hơn chặng dài; điều chỉnh độ dài chặng trước khi so.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc có người phụ trách (mạng bay, quản trị doanh thu, khai thác, kỹ thuật, tài chính) và chỉ số theo dõi, tôn trọng giới hạn slot và quy định.

## Công cụ tính

```bash
python3 scripts/airline_metrics.py list       # mọi lệnh kèm ví dụ đầu vào
python3 scripts/airline_metrics.py rask_cask '{"doanh_thu":4200,"doanh_thu_hanh_khach":3600,"chi_phi":4050,"ask":60000,"rpk":52000}'
```

| Lệnh | Dùng cho |
|---|---|
| `ask_rpk`, `rask_cask`, `loi_nhuan_chang` | ASK, RPK, hệ số ghế toàn mạng; RASK, CASK, yield, hệ số ghế hòa vốn; lợi nhuận chặng hai tầng |
| `nhien_lieu`, `tankering` | Chi phí nhiên liệu, chi phí trên ASK, lãi lỗ phòng ngừa giá theo kịch bản; có nên chở thêm nhiên liệu |
| `otp`, `khai_thac_tau`, `mro` | Đúng giờ, hủy chuyến, nguyên nhân chậm; giờ block mỗi tàu mỗi ngày; chi phí bảo dưỡng trên giờ bay, ngày nằm đất |
| `phu_tro`, `diem_thuong`, `mua_hay_thue` | Doanh thu phụ trợ mỗi khách; tỷ lệ đổi, điểm không sử dụng, nghĩa vụ điểm; hiện giá mua và thuê tàu |
| `gia_luong_co_cau`, `chi_so_mua_vu`, `sai_so_du_bao`, `pheu` | Tách doanh thu thành giá, lượng, cơ cấu đường bay; mùa vụ; sai số dự báo; phễu đặt chỗ |
| `tap_trung`, `pareto`, `dau_tu` | Phụ thuộc thị trường, đại lý; xếp hạng nguyên nhân; NPV, IRR |

Script báo lỗi khi đầu vào vô lý (khách nhiều hơn ghế). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được.

## Những lỗi làm hỏng một bài phân tích hàng không

- **Lẫn khách thông qua cảng với khách vận chuyển.** Hai thước đo chênh nhau rất lớn.
- **So đúng giờ giữa hai nguồn khác định nghĩa.** Cục Hàng không Việt Nam đo cất cánh cho toàn ngành, Cirium đo lúc đến cho từng hãng (PT 15).
- **So CASK giữa các đường bay mà không điều chỉnh độ dài chặng** (PT 35).
- **Đánh giá đường bay chỉ bằng hệ số ghế.** Hệ số ghế cao với yield thấp vẫn lỗ; so với hệ số ghế hòa vốn (`rask_cask`).
- **Phân tích chậm chuyến theo từng chuyến riêng lẻ.** Tháng 2/2026, "tàu bay về muộn" chiếm 72,2% số chuyến chậm; phải đọc theo chuỗi vòng quay tàu (PT 15).
- **So tỷ trọng doanh thu phụ trợ khác mẫu số** (PT 23).
- **Coi lợi nhuận từ bán và thuê lại tàu bay là lợi nhuận vận tải.** Đây là giao dịch tài sản, cần tách riêng (PT 09).

## Trung thực với con số và an toàn

- **Ví dụ trong file PT là tình huống giả định.** Không lấy làm số của người dùng, trung bình ngành hay ngưỡng chuẩn.
- **Nhiều chỉ số chưa có số công khai theo hãng Việt Nam**: CASK theo đường bay, yield theo nhóm khách, chi phí MRO trên giờ bay, tỷ lệ điểm thưởng không sử dụng. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, đưa mốc quốc tế kèm nguồn và chỉ cách tự đo.
- **Cùng chỉ số, nhiều con số.** Số khách, thị phần, đội tàu, lợi nhuận hợp nhất và công ty mẹ khác nhau giữa nguồn. Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường, giá nhiên liệu và quy định chốt ở 12/2026.** Tra lại trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là lịch sân bay Long Thành và giá Jet A1.
- **Pháp lý là thông tin tham khảo.** Với giá trần vé, bồi thường chậm hủy chuyến, quyền vận chuyển, phát thải, kèm khuyến nghị xác nhận tại văn bản gốc.
- **An toàn bay không đánh đổi bằng chi phí.** Phân tích chi phí bảo dưỡng, nhiên liệu, tổ bay chỉ ra cơ hội hiệu quả trong giới hạn quy định; không đề xuất cắt bảo dưỡng bắt buộc, giảm nhiên liệu dự phòng hay vượt giới hạn giờ làm việc tổ bay. Quyết định khai thác thuộc bộ phận có thẩm quyền.
- **Dữ liệu hành khách là dữ liệu cá nhân.** Không chép tên, số hộ chiếu, số điện thoại vào kết quả; dùng mã đặt chỗ hoặc mã hội viên.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số, thước đo và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Yield giảm 9% giải thích phần lớn khoản lỗ dù hệ số ghế tăng"), ghi thước đo đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, mùa lịch bay áp dụng, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (mạng bay, quản trị doanh thu, trung tâm điều hành khai thác, kỹ thuật, dịch vụ khách hàng, tài chính), chọn 5-8 chỉ số nối được thành một cây từ chênh lệch RASK và CASK xuống, ghi định nghĩa và hệ thống nguồn; bộ lọc chính là đường bay, mùa lịch bay và loại tàu.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (ASK bằng ghế nhân km nhân chuyến, hệ số ghế toàn mạng tính từ tổng RPK và ASK), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Cục Hàng không Việt Nam", "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
