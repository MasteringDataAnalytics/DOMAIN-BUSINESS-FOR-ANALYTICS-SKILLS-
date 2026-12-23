---
name: domain-industry-logistics
description: 'Kiến thức domain ngành Logistics, vận tải, cảng biển Việt Nam (Domain-Industry_Logistics) - 45 phân tích dữ liệu, 9 nhóm: mạng lưới vận tải, kho bãi, công nghệ, hợp đồng và giá, dịch vụ gia tăng, tuân thủ, chống chịu và nhân lực, chi phí, khai thác cảng và tàu; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về vận tải, kho, giao nhận, chuyển phát, cảng, kể cả khi không nhắc tên skill - km rỗng, chất tải, hàng chiều về, giao đúng hạn, chặng cuối, tỷ lệ hoàn, giờ chờ, cross-docking, 3PL, TMS, WMS, giá dầu trong hợp đồng, phụ phí, lưu container, lưu bãi, hóa đơn cước, thiếu lái xe, luồng xanh, AEO, hàng lạnh, TEU, cầu bến, năng suất cẩu, quay vòng xe, WCI; câu như "vì sao doanh thu tăng mà mỗi chuyến lãi ít đi". Không dùng cho hãng bay chở khách, tư vấn pháp lý hải quan hay dựng ebook PDF.'
---

# Domain-Industry_Logistics

Giúp Data Analyst và Business User trong doanh nghiệp vận tải, kho bãi, giao nhận, chuyển phát, khai thác tàu và cảng đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động kịp lịch chạy xe, chạy tàu. Nền tảng là 45 phân tích (PT 01-45) chia 9 nhóm, được Mastering Data Analytics (MDA) biên soạn cho Việt Nam với số liệu có nguồn đến 12/2026. PT 01-40 dựa trên khung của Umbrex; PT 41-45 về cảng và tàu do MDA bổ sung.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("doanh thu tăng mà lãi giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm, ví dụ truy vết, chỉ số nên theo dõi trước | `references/groups/A.md` đến `I.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối dữ liệu, hệ thống, chọn biểu đồ, lộ trình, thuật ngữ | `references/conventions.md` |
| Thị trường, cước, nhiên liệu, doanh nghiệp niêm yết, quy định, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/logistics_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Mạng lưới vận tải và tuyến | 01-10 | Năng lực mạng lưới, nhà vận tải, chặng cuối, rơ moóc, kéo container, tuyến trục, giao nhận quốc tế, gom hàng, đường biển, hàng chiều về |
| B. Kho bãi và hoàn tất đơn hàng | 11-15 | Cửa kho và lịch hẹn, vị trí hàng, trung chuyển thẳng, đóng gói, pallet |
| C. Công nghệ và dữ liệu | 16-20 | Trao đổi dữ liệu điện tử, theo dõi hành trình, mức trưởng thành báo cáo, sàn ghép hàng, đầu tư TMS |
| D. Hợp đồng và cấu trúc giá | 21-24 | Điều khoản nhiên liệu, dịch vụ riêng hay chung, chia sẻ lợi ích, môi giới vận tải |
| E. Dịch vụ giá trị gia tăng | 25-28 | Hàng hoàn, đơn đa kênh, kho nhiều khách, giao vào nhà máy |
| F. Tuân thủ thương mại | 29-33 | Hải quan, hàng lạnh, hàng nguy hiểm, doanh nghiệp ưu tiên, khối lượng tính cước |
| G. Chống chịu và nhân lực | 34-36 | Gián đoạn mạng lưới, xuyên biên giới, giữ chân lái xe |
| H. Tối ưu chi phí và hiệu quả | 37-40 | Phương thức vận tải, kiểm hóa đơn cước, phụ phí, nối chuyến |
| I. Khai thác cảng biển và tàu | 41-45 | Cầu bến, năng suất cẩu, quay vòng xe, lãi chuyến tàu, doanh thu mỗi TEU |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo đội xe") thành câu hỏi ("vì sao chi phí mỗi km tuyến Bắc - Nam tăng 8% dù giá dầu đã giảm?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: đúng hạn theo giờ hẹn đầu hay giờ hẹn đã dời; km rỗng có gồm quãng đi lấy hàng và kéo vỏ container không; container đếm theo chiếc, TEU hay lượt nâng hạ. Sai một trong ba thì mọi kết luận phía sau đều sai, nên kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Chuyến không nối được giữa lệnh điều xe và định vị, giờ hẹn bị ghi đè, xe thuê ngoài thiếu định vị, phụ phí không gắn được vào container, hóa đơn trùng. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng kỳ năm trước (quy về cùng giá dầu, tách tháng Tết), cam kết trong hợp đồng, hoặc tuyến, bến tương đồng, và nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (điều vận, kho, khai thác cảng, giao nhận, kinh doanh, kế toán) và thời điểm: lịch điều xe tuần tới, kỳ thanh toán, hay kỳ gia hạn hợp đồng.

## Công cụ tính

```bash
python3 scripts/logistics_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/logistics_metrics.py bien_hop_dong '{"doanh_thu":100,"chi_phi":90,"ty_trong_nhien_lieu":35,"ty_le_thu_hoi":80,"kich_ban_gia_dau":[0,15,30]}'
```

| Lệnh | Dùng cho |
|---|---|
| `gia_luong_co_cau`, `co_cau_teu` | Tách thay đổi doanh thu thành giá, lượng, cơ cấu; tách doanh thu mỗi TEU |
| `cong_suat`, `chat_tai`, `km_rong`, `gom_hang` | Năng lực kho, điểm; chất tải hai chiều; km rỗng và chiều về; tiết kiệm nhờ gom |
| `nha_van_tai`, `dung_han`, `do_on_dinh`, `chang_cuoi` | Chi phí thật của nhà vận tải; đúng hạn theo hai cách tính; phân vị 90 trên trung vị; giao lần đầu, hoàn |
| `thoi_gian_buoc` | Bước nào làm xe, tàu, lô hàng chậm thêm ở giờ cao điểm |
| `bien_hop_dong`, `rieng_hay_chung`, `moi_gioi`, `chia_loi_ich` | Biên theo kịch bản giá dầu; các điểm hòa vốn; tiết kiệm được xác nhận |
| `phuong_thuc`, `hoa_don_cuoc`, `phu_phi`, `khoi_luong_tinh_cuoc` | So phương thức cửa tới cửa; sai lệch hóa đơn; thu lại phụ phí và ngày vượt miễn phí; khối lượng quy đổi |
| `ton_dong`, `gop_dinh`, `chong_chiu`, `nghi_viec` | Đơn tồn đọng; gộp khách lệch mùa; kịch bản gián đoạn; nghỉ việc quy năm |
| `cau_ben`, `nang_suat_cau`, `tau_hoa_von` | Chiếm dụng cầu bến; năng suất cẩu và giờ tàu; mức lấp đầy hòa vốn |
| `hoan_von`, `doi_chung`, `pareto` | Hoàn vốn, ROI; hiệu quả so với đối chứng; xếp hạng nguyên nhân |

Script báo lỗi khi đầu vào vô lý (đúng giờ nhiều hơn số chuyến nhận, chiếm dụng cầu bến vượt 100%). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích logistics

- **Dự báo nhu cầu bằng kim ngạch.** 11 tháng 2026, kim ngạch xuất nhập khẩu tăng 35,2% nhưng container qua cảng chỉ tăng 8%. Doanh nghiệp logistics thu tiền theo tấn, chuyến, TEU.
- **Nói thị phần phương thức mà không nói thước đo.** Đường bộ khoảng 75% theo tấn; đường biển khoảng 53% theo tấn.km.
- **Tính đúng hạn sau khi đã dời giờ hẹn.** Báo cáo đẹp, khách vẫn rời đi.
- **Chọn nhà vận tải theo giá trên bảng.** Phần bị từ chối chuyến và phạt trễ mới là giá thật.
- **Nhìn bình quân, bỏ cao điểm.** Kho bình quân 80% vẫn vỡ hai tuần trước Tết; cầu bến càng gần kín thì thời gian tàu chờ tăng càng nhanh, không tăng đều theo tỷ lệ chiếm dụng.
- **Khen hoặc chê vận hành khi giá dầu đã đổi.** Quy về cùng mức giá dầu trước khi so chi phí mỗi km.
- **Gộp lưu bãi với lưu container.** Hai bên thu khác nhau, hai đồng hồ khác nhau, hai người phải xử lý khác nhau.
- **Thêm cửa kho, thêm cẩu khi vấn đề là xe đến cùng lúc.** Tách thời gian chờ với thời gian xếp dỡ trước.
- **So năng suất cẩu bằng TEU, hoặc so mỗi giờ cẩu với mỗi giờ tàu.** Dùng lượt nâng hạ và cùng một mẫu số.
- **So biên lợi nhuận giữa các mô hình khác nhau.** Cảng trên 40%, chuyển phát dưới 6%; khoảng cách đó đến từ tài sản.

## Trung thực với con số

- **"Công ty Logistics Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn. Các ngưỡng như 65% cầu bến, 45 phút chờ, 80% nhận chuyến là mốc nội bộ trong ví dụ hoặc nhận định của tác giả.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: tỷ lệ km rỗng, giao đúng hạn, thời gian quay vòng xe tại cảng, tỷ lệ hoàn, tỷ lệ nghỉ việc của lái xe, chi phí mỗi km. Được hỏi "trung bình ngành" thì nói thẳng là chưa có và chỉ cách tự đo. Con số 40-60% xe chạy rỗng chỉ là ý kiến một chuyên gia, không kèm nghiên cứu gốc.
- **Cùng chỉ số, nhiều con số.** Hàng qua cảng năm 2025 là 1,17 tỷ tấn khi gồm cảng thủy nội địa và khoảng 960 triệu tấn khi chỉ tính cảng biển. Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`: giá dầu, cước tàu, khung giá bốc dỡ, giờ lái xe. Hiệu suất khai thác Lạch Huyện 2026-2028 là dự báo.
- **Bảng kết quả doanh nghiệp niêm yết 9 tháng 2026 dẫn qua báo chí**, chưa đối chiếu báo cáo tài chính gốc. Nói rõ điều này khi trích.
- **Pháp lý là thông tin tham khảo.** Với hải quan, giờ lái xe, hàng nguy hiểm, giá và phí cảng, kèm khuyến nghị xác nhận tại văn bản gốc. Hợp đồng và biểu phí của hãng tàu, cảng quyết định cách đếm ngày miễn phí.
- **Dữ liệu người nhận hàng và lái xe là dữ liệu cá nhân; giá cước là thông tin nhạy cảm.** File có tên, số điện thoại, địa chỉ, tọa độ nhà thì không chép lại trong kết quả, dùng mã. Mô hình dự báo nghỉ việc chỉ để hỗ trợ lái xe, không để kỷ luật.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Một nửa hợp đồng không thu hồi được phần dầu tăng"), ghi định nghĩa và thước đo đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (trưởng điều vận, quản lý kho, giám đốc khai thác cảng, trưởng phòng giao nhận, kinh doanh, tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số. Bộ lọc chính là tuyến, chiều, khách hàng, nhà vận tải, loại xe hoặc loại container; điều vận xem theo ngày và tuần, tài chính xem theo tháng.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (km có hàng cộng km rỗng bằng tổng km, các bước cộng lại bằng tổng thời gian, tỷ trọng cộng đủ 100%), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
