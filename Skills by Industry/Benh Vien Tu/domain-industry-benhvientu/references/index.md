# Bảng tra 36 phân tích bệnh viện tư

Tìm theo câu hỏi kinh doanh, rồi mở `references/pt/PTnn.md`. Câu hỏi là một hiện tượng cần tìm nguyên nhân thì xem `diagnosis.md` trước. Cột cuối là lệnh của `scripts/hospital_metrics.py`.

## Nhóm A. Tiếp nhận và nhu cầu khám chữa bệnh

Bốn phân tích trong nhóm này trả lời câu hỏi đầu tiên của mọi bệnh viện: ai đang đến khám, bao nhiêu người đã hẹn mà không đến, họ phải chờ ở đâu và bao nhiêu người cần điều trị nội trú thực sự ở lại. Đây là đầu nguồn của doanh thu, công suất giường và cả trải nghiệm người bệnh. Cây chỉ số: [groups/A.md](groups/A.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ gợi ý | Lệnh |
|---|---|---|---|---|---|
| [01](pt/PT01.md) | Lượt khám và cơ cấu nhu cầu theo chuyên khoa | Chuyên khoa nào đang tăng, chuyên khoa nào đang mất người bệnh dù tổng lượt khám vẫn tăng? | Tăng trưởng lượt khám = (Lượt kỳ này - Cùng kỳ) / Cùng kỳ | thác nước, thanh hai chiều hoặc phễu | `luot_kham`, `chi_so_mua_vu`, `sai_so_du_bao` |
| [02](pt/PT02.md) | Đặt hẹn và tỷ lệ không đến khám | Bao nhiêu khung giờ khám bị bỏ trống vì người bệnh không đến, và nhóm hẹn nào rủi ro nhất? | Tỷ lệ không đến khám = Lượt hẹn không đến / Lượt hẹn đến kỳ | cột, cột nhóm | `khong_den` |
| [03](pt/PT03.md) | Thời gian chờ và hành trình khám ngoại trú | Người bệnh mất nhiều thời gian nhất ở bước nào, và phần nào là chờ không cần thiết? | Tỷ lệ thời gian có giá trị = (Khám + Cận lâm sàng) / Tổng thời gian | thanh xếp chồng | `hanh_trinh` |
| [04](pt/PT04.md) | Tỷ lệ chuyển từ ngoại trú sang nội trú | Bao nhiêu người bệnh cần nhập viện đã không điều trị tại đây, và họ dừng lại ở bước nào? | Tỷ lệ thực hiện chỉ định nhập viện = Ca nhập viện / Người có chỉ định | thác nước, thanh hai chiều hoặc phễu | `pheu`, `tach_hai_nhan_to` |

## Nhóm B. Công suất và dòng người bệnh

Bốn phân tích trong nhóm này đo cách bệnh viện sử dụng những nguồn lực đắt nhất: giường bệnh, thời gian nằm viện, phòng mổ và máy chẩn đoán. Chi phí của chúng gần như không đổi dù có người bệnh hay không, nên mỗi giờ trống là chi phí không thu lại được. Cây chỉ số: [groups/B.md](groups/B.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ gợi ý | Lệnh |
|---|---|---|---|---|---|
| [05](pt/PT05.md) | Công suất sử dụng giường bệnh | Giường nào đang trống, giường nào đang quá tải, và cơ sở mới cần bao lâu để lấp đầy? | Công suất giường = Ngày điều trị nội trú / (Giường × Ngày) | đường theo thời gian, có ngưỡng | `cong_suat_giuong` |
| [06](pt/PT06.md) | Ngày điều trị trung bình và vòng quay giường | Nhóm bệnh nào đang nằm viện lâu hơn cần thiết, và mỗi ngày rút ngắn được mang lại bao nhiêu giường? | Ngày điều trị trung bình = Ngày điều trị nội trú / Ca ra viện | quả tạ | `ngay_dieu_tri` |
| [07](pt/PT07.md) | Hiệu suất phòng mổ | Phòng mổ đang mất bao nhiêu giờ, mất vì trống lịch hay vì chậm trễ giữa các ca? | Hiệu suất phòng mổ = Giờ có ca mổ / Giờ mở phòng | thác nước, thanh hai chiều hoặc phễu | `phong_mo` |
| [08](pt/PT08.md) | Hiệu suất máy chẩn đoán | Máy nào đang quá tải, máy nào để không, và nên mua thêm hay điều phối lại? | Hiệu suất máy chẩn đoán = Ca quy đổi thực hiện / Ca có thể thực hiện | thanh ngang xếp hạng, có đường mục tiêu | `may_chan_doan` |

## Nhóm C. Doanh thu và nguồn chi trả

Bốn phân tích trong nhóm này tách doanh thu bệnh viện theo người trả tiền, theo ca bệnh, theo chuyên khoa và theo giá. Hai bệnh viện cùng doanh thu có thể rất khác nhau nếu một bên thu tiền ngay, bên kia chờ bảo hiểm nhiều tháng. Cây chỉ số: [groups/C.md](groups/C.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ gợi ý | Lệnh |
|---|---|---|---|---|---|
| [09](pt/PT09.md) | Cơ cấu doanh thu theo nguồn chi trả | Bệnh viện đang phụ thuộc vào nguồn chi trả nào, và điều gì xảy ra nếu nguồn đó thay đổi chính sách? | Tỷ trọng nguồn chi trả = Doanh thu từ nguồn / Tổng doanh thu | thanh xếp chồng | `tap_trung` |
| [10](pt/PT10.md) | Doanh thu trên lượt khám và trên ca nội trú | Doanh thu mỗi ca tăng do ca bệnh phức tạp hơn, do tăng giá hay do thêm dịch vụ? | Doanh thu mỗi ca nội trú = Doanh thu nội trú / Ca ra viện | thác nước, thanh hai chiều hoặc phễu | `gia_luong_co_cau` |
| [11](pt/PT11.md) | Doanh thu theo chuyên khoa | Chuyên khoa nào đang nuôi bệnh viện, và rủi ro gì nếu một chuyên khoa chủ lực suy giảm? | Tỷ trọng doanh thu chuyên khoa = Doanh thu chuyên khoa / Tổng doanh thu | Pareto | `pareto`, `tap_trung` |
| [12](pt/PT12.md) | Giá dịch vụ và phần người bệnh tự trả | Người bệnh có bảo hiểm y tế phải trả thêm bao nhiêu, và dịch vụ nào đang có giá khó giải thích? | Phần chênh lệch tự trả = (Giá bệnh viện - Giá BHYT) / Giá bệnh viện | thanh ngang xếp hạng, có đường mục tiêu | theo công thức trong file PT |

## Nhóm D. Bảo hiểm, hồ sơ và dòng tiền

Bốn phân tích trong nhóm này theo chân đồng tiền sau khi người bệnh ra viện: hồ sơ được gửi đi, được giám định, bị từ chối hoặc được trả, rồi về tài khoản. Khi cách trả tiền chuyển sang theo nhóm chẩn đoán, chất lượng hồ sơ và mã bệnh sẽ quyết định doanh thu. Cây chỉ số: [groups/D.md](groups/D.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ gợi ý | Lệnh |
|---|---|---|---|---|---|
| [13](pt/PT13.md) | Từ chối thanh toán bảo hiểm y tế | Bệnh viện mất bao nhiêu tiền vì bị từ chối thanh toán, và nguyên nhân nào sửa được ngay? | Tỷ lệ từ chối thanh toán = Tiền bị từ chối / Tiền đề nghị | Pareto | `tu_choi_bhyt` |
| [14](pt/PT14.md) | Chất lượng mã hóa và hồ sơ bệnh án | Bệnh án và mã bệnh của khoa nào chưa đủ tin cậy để thanh toán và để phân tích? | Tỷ lệ gửi sạch lần đầu = Hồ sơ không lỗi lần đầu / Hồ sơ gửi | bản đồ nhiệt | theo công thức trong file PT |
| [15](pt/PT15.md) | Công nợ và số ngày thu tiền | Tiền của bệnh viện đang nằm ở bên nào, bao lâu, và phần nào có nguy cơ không thu được? | Số ngày thu tiền = Công nợ / Doanh thu bình quân ngày | thanh ngang xếp hạng, có đường mục tiêu | `ngay_thu_tien` |
| [16](pt/PT16.md) | Mức sẵn sàng với thanh toán theo nhóm chẩn đoán | Nếu mỗi ca chỉ được trả một mức cố định, nhóm bệnh nào sẽ lỗ và cần sửa điều gì trước? | Lãi, lỗ mỗi ca theo nhóm chẩn đoán = Mức trả của nhóm - Chi phí mỗi ca | thác nước, thanh hai chiều hoặc phễu | `drg` |

## Nhóm E. Chi phí và lợi nhuận

Bốn phân tích trong nhóm này đi từ chi phí của một ca bệnh tới lợi nhuận của cả hệ thống. Bệnh viện có tỷ trọng chi phí cố định cao, nên cùng mức doanh thu có thể lãi hoặc lỗ tùy cơ cấu ca bệnh và mức lấp đầy. Cây chỉ số: [groups/E.md](groups/E.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ gợi ý | Lệnh |
|---|---|---|---|---|---|
| [17](pt/PT17.md) | Chi phí trên mỗi ca bệnh | Một ca mổ ruột thừa thực sự tốn bao nhiêu, và khoản nào chiếm nhiều nhất? | Chi phí mỗi ca = Thuốc + Vật tư + Nhân sự + Phòng mổ + Giường + Chung | thác nước, thanh hai chiều hoặc phễu | `chi_phi_ca` |
| [18](pt/PT18.md) | Cơ cấu chi phí và biên lợi nhuận | Trong 100 đồng doanh thu, bao nhiêu đồng trả lương, mua thuốc, trả lãi, và lớp chi phí nào đang phình ra? | Biên EBITDA = EBITDA / Doanh thu | thác nước, thanh hai chiều hoặc phễu | `bien_loi_nhuan` |
| [19](pt/PT19.md) | Lợi nhuận theo chuyên khoa | Chuyên khoa nào vừa lớn vừa có biên tốt, chuyên khoa nào cần giữ vì vai trò chứ không vì lợi nhuận? | Biên đóng góp chuyên khoa = Lợi nhuận đóng góp của khoa / Doanh thu | phân tán, ma trận bốn ô | `dong_gop_khoa` |
| [20](pt/PT20.md) | Điểm hòa vốn và đòn bẩy công suất | Cơ sở mới cần đạt bao nhiêu phần trăm công suất để hết lỗ, và còn cách bao xa? | Doanh thu hòa vốn = Chi phí cố định / Tỷ lệ số dư đảm phí | đường theo thời gian, có ngưỡng | `hoa_von` |

## Nhóm F. Nhân lực bệnh viện

Bốn phân tích trong nhóm này nói về nguồn lực khó mua nhất của ngành y: bác sĩ và điều dưỡng. Nhân sự thường là khoản chi lớn nhất của bệnh viện tư, đồng thời quyết định bao nhiêu giường mở được và chất lượng chăm sóc tới đâu. Cây chỉ số: [groups/F.md](groups/F.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ gợi ý | Lệnh |
|---|---|---|---|---|---|
| [21](pt/PT21.md) | Năng suất bác sĩ | Bác sĩ nào đang quá tải, ai còn nhiều khung giờ trống, và lịch làm việc có khớp với nhu cầu không? | Tỷ lệ lấp đầy lịch khám = Khung giờ có người bệnh / Khung giờ mở | phân tán, ma trận bốn ô | theo công thức trong file PT |
| [22](pt/PT22.md) | Nhân lực điều dưỡng và mức phủ ca trực | Khoa nào, ca nào đang thiếu điều dưỡng so với mức an toàn, và thiếu thường xuyên hay nhất thời? | Mức phủ ca trực = Điều dưỡng thực tế / Điều dưỡng cần | bản đồ nhiệt | `dieu_duong` |
| [23](pt/PT23.md) | Tỷ lệ nghỉ việc và giữ chân nhân viên y tế | Nhân viên y tế rời đi nhiều nhất ở giai đoạn nào, và mỗi người nghỉ khiến bệnh viện tốn bao nhiêu? | Tỷ lệ nghỉ việc = Người nghỉ 12 tháng / Nhân viên bình quân | cột, cột nhóm | `nghi_viec` |
| [24](pt/PT24.md) | Chi phí nhân sự và thù lao bác sĩ | Chi phí nhân sự cao do trả nhiều hơn, do nhiều người hơn hay do doanh thu chưa đủ? | Chi phí nhân sự trên doanh thu = Chi phí nhân sự / Doanh thu | thanh ngang xếp hạng, có đường mục tiêu | `bien_loi_nhuan` |

## Nhóm G. Chất lượng và an toàn người bệnh

Bốn phân tích trong nhóm này đo kết quả điều trị: người bệnh có phải quay lại sớm không, có nhiễm khuẩn trong bệnh viện không, sự cố nào lặp lại và cách điều trị có thống nhất không. Các chỉ số này phục vụ việc học hỏi và cải tiến, không dùng để đổ lỗi cho cá nhân. Cây chỉ số: [groups/G.md](groups/G.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ gợi ý | Lệnh |
|---|---|---|---|---|---|
| [25](pt/PT25.md) | Tái nhập viện trong 30 ngày | Nhóm bệnh nào quay lại nhập viện nhiều nhất, và bao nhiêu trong số đó có thể tránh được? | Tái nhập viện 30 ngày = Ca nhập viện lại ngoài kế hoạch / Ca ra viện | thanh ngang xếp hạng, có đường mục tiêu | `ty_le_an_toan` |
| [26](pt/PT26.md) | Nhiễm khuẩn bệnh viện | Nhiễm khuẩn vết mổ đang ổn định hay tăng bất thường, và tăng ở phòng mổ hay khoa nào? | Nhiễm khuẩn vết mổ = Ca nhiễm khuẩn vết mổ / Ca phẫu thuật | đường theo thời gian, có ngưỡng | `ty_le_an_toan`, `mat_do_su_co` |
| [27](pt/PT27.md) | Sự cố y khoa và học hỏi từ sự cố | Loại sự cố nào lặp lại nhiều nhất, và biện pháp khắc phục có thực sự làm giảm nó không? | Mật độ sự cố = Sự cố / Ngày điều trị × 1.000 | Pareto | `mat_do_su_co`, `pareto` |
| [28](pt/PT28.md) | Tuân thủ phác đồ và biến thiên điều trị | Cùng một bệnh, các bác sĩ điều trị khác nhau bao nhiêu, và khác biệt đó có giúp người bệnh tốt hơn không? | Tỷ lệ tuân thủ phác đồ = Bước làm đúng / Bước bắt buộc | phân tán, ma trận bốn ô | theo công thức trong file PT |

## Nhóm H. Trải nghiệm và tăng trưởng người bệnh

Bốn phân tích trong nhóm này đo quan hệ dài hạn giữa bệnh viện và người bệnh: họ hài lòng ở điểm nào, có quay lại không, đến từ kênh nào và khám doanh nghiệp có tạo ra người bệnh lâu dài hay không. Ở bệnh viện, niềm tin là tài sản tăng trưởng quan trọng nhất. Cây chỉ số: [groups/H.md](groups/H.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ gợi ý | Lệnh |
|---|---|---|---|---|---|
| [29](pt/PT29.md) | Mức hài lòng và sẵn sàng giới thiệu | Điểm chạm nào đang kéo điểm hài lòng xuống, và sửa điểm nào có tác động lớn nhất? | NPS = % chấm 9-10 - % chấm 0-6 | thác nước, thanh hai chiều hoặc phễu | `nps` |
| [30](pt/PT30.md) | Tỷ lệ quay lại và giữ chân người bệnh | Sau lần khám đầu tiên, bao nhiêu người bệnh quay lại, và nhóm nào đang rời đi? | Tỷ lệ quay lại sau 12 tháng = Người quay lại / Người khám lần đầu | đường theo thời gian, có ngưỡng | theo công thức trong file PT |
| [31](pt/PT31.md) | Phễu kênh số và chi phí có một người bệnh mới | Kênh nào mang lại người bệnh mới với chi phí hợp lý, và chúng ta mất họ ở bước nào? | Chi phí có một người bệnh mới = Chi phí marketing / Người bệnh mới | thác nước, thanh hai chiều hoặc phễu | `cac`, `pheu` |
| [32](pt/PT32.md) | Khám sức khỏe và hợp đồng doanh nghiệp | Hợp đồng nào vừa có lãi vừa mang lại người bệnh lâu dài, hợp đồng nào chỉ làm kín lịch? | Biên gói khám doanh nghiệp = (Doanh thu - Chi phí trực tiếp) / Doanh thu | cột, cột nhóm | `goi_kham_doanh_nghiep` |

## Nhóm I. Thuốc, vật tư và mở rộng mạng lưới

Bốn phân tích trong nhóm này nói về vốn: vốn nằm trong tồn kho thuốc, trong vật tư mỗi ca mổ, trong cơ sở mới và trong thiết bị, chuyên khoa mới. Đây là phần nối với skill domain-industry-duocpham, nhưng nhìn từ phía bệnh viện, nơi thuốc và vật tư phục vụ ca bệnh chứ không phải hàng để bán. Cây chỉ số: [groups/I.md](groups/I.md).

| PT | Phân tích | Trả lời câu hỏi | Chỉ số chính | Biểu đồ gợi ý | Lệnh |
|---|---|---|---|---|---|
| [33](pt/PT33.md) | Tồn kho thuốc, vật tư và tình trạng hết hàng | Nhóm thuốc, vật tư nào đang đọng vốn, nhóm nào có nguy cơ thiếu cho ca điều trị? | Số ngày tồn kho = Tồn kho / Giá trị sử dụng mỗi ngày | thanh ngang xếp hạng, có đường mục tiêu | `ton_kho` |
| [34](pt/PT34.md) | Chi phí vật tư trên mỗi ca và khác biệt giữa bác sĩ | Cùng một ca mổ, vì sao chi phí vật tư chênh nhau, và phần nào có thể thống nhất? | Chỉ số chi phí vật tư = Vật tư mỗi ca / Trung vị × 100 | quả tạ | `vat_tu_bac_si` |
| [35](pt/PT35.md) | Hiệu quả cơ sở mới theo lứa | Cơ sở mới đang tăng trưởng nhanh hay chậm hơn cơ sở trước ở cùng thời điểm, và khi nào sẽ đạt mức bình thường? | Doanh thu mỗi giường mỗi tháng = Doanh thu tháng / Số giường | đường theo thời gian, có ngưỡng | `lua_co_so` |
| [36](pt/PT36.md) | Hiệu quả đầu tư thiết bị và chuyên khoa mới | Với cùng một khoản vốn, nên đầu tư vào thiết bị hay chuyên khoa nào trước? | NPV, thời gian hoàn vốn = Dòng tiền tăng thêm chiết khấu - Vốn đầu tư | cột, cột nhóm | `dau_tu` |
