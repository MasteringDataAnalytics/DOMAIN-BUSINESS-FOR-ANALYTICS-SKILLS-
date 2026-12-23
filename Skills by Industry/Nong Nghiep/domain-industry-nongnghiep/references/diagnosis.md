# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `gia_luong_co_cau` là lệnh của `scripts/agri_metrics.py`.

Mục lục: 1 Doanh thu tăng, lợi nhuận giảm · 2 Năng suất vụ này thấp · 3 Năng suất không đổi mà lãi trên ha giảm · 4 Giá thành nguyên liệu về nhà máy tăng · 5 Thất thoát cao · 6 Tỷ lệ thu hồi giảm · 7 Dây chuyền không đạt sản lượng · 8 Hết tiền giữa vụ · 9 Lỗ vì giá · 10 Nông dân không giao hàng · 11 Giá bán bình quân giảm · 12 Tồn kho tăng, hàng cận hạn · 13 Lô xuất khẩu bị cảnh báo, trả về · 14 Chưa sẵn sàng EUDR · 15 Chi phí phân phối tăng · 16 Đầu tư công nghệ không thấy hiệu quả · 17 Chuẩn bị cho hạn, mặn · 18 Hai phòng ban báo hai con số

## 1. Doanh thu hoặc kim ngạch tăng nhưng lợi nhuận giảm

1. Tách thay đổi thành **giá, sản lượng, cơ cấu** (`gia_luong_co_cau`), chạy trên doanh thu rồi chạy lại trên lợi nhuận gộp.
2. Phần giá âm → giá bán giảm (PT 14, 21) hoặc khách hàng lớn được chiết khấu sâu hơn (PT 19).
3. Phần cơ cấu âm → hàng, kênh biên thấp tăng tỷ trọng: PT 18 cho nông sản, PT 35 và 37 cho hàng chế biến.
4. Cả hai gần bằng 0 mà lợi nhuận vẫn giảm → giá vốn. Tách giá nguyên liệu với tỷ lệ thu hồi (`gia_nguyen_lieu`), rồi sang mục 4 hoặc 6.
5. Lợi nhuận gộp giữ, lợi nhuận đóng góp giảm → chi phí phân phối, vốn tồn kho: mục 15, 12.

## 2. Năng suất vụ này thấp hơn vụ trước hoặc kế hoạch

1. Kiểm tra định nghĩa trước: cùng vụ, cùng độ ẩm chuẩn, cùng diện tích thu hoạch (`quy_doi_am`). Một phần lớn các ca "giảm năng suất" biến mất ở bước này.
2. Xem phân bố theo lô (`nang_suat`): **mọi lô cùng giảm** → thời tiết, sâu bệnh diện rộng, nguồn nước (PT 04, 22); so với bình quân tỉnh cùng vụ để xác nhận.
3. **Chỉ một cụm lô giảm** → quản lý. So nhóm 25% cao với 25% thấp về ngày gieo, giống, lượng đạm, đất (PT 01, 02, 03).
4. Giảm đều qua nhiều vụ ở cùng lô → đất thoái hóa (PT 02) hoặc vườn già.

## 3. Năng suất không đổi mà lợi nhuận trên ha giảm

1. Lấy lợi nhuận trên ha trừ dần: phần do giá bán, phần do từng khoản chi (`bien_gop_cay`, cây chỉ số nhóm A).
2. Chi phân bón tăng → tách **giá phân** với **lượng nguyên chất** (`vat_tu`). Giá tăng thì PT 10, 14; lượng tăng thì PT 03, tìm lô bón vượt khuyến cáo.
3. Công lao động tăng → PT 05, xem khâu nào; chi phí máy tăng → PT 06.

## 4. Giá thành nguyên liệu giao tới nhà máy tăng nhanh hơn giá thu mua

1. Tính chi phí trên **tấn đạt chuẩn**, không phải tấn thu mua. Giá giữ mà chi phí tăng nghĩa là tỷ lệ đạt chuẩn giảm.
2. Tỷ lệ loại tăng ở vài tuyến → thời gian chờ và chuỗi lạnh của tuyến đó (PT 08); tăng ở mọi tuyến → chất lượng tại ruộng, thời điểm thu hoạch (PT 01, 07).
3. Tỷ lệ đạt chuẩn giữ → logistics: tỷ lệ lấp đầy, chuyến rỗng, chặng ra cảng (PT 11).

## 5. Thất thoát sau thu hoạch cao

1. Quy mọi khối lượng về cùng độ ẩm rồi tính theo bước (`that_thoat`). Bước nào ra nhiều hơn vào là lỗi cân.
2. Mất ở phơi sấy → thời gian từ gặt tới sấy, công suất máy sấy (PT 06, 07). Mất tại ruộng → máy gặt, đo bằng ô mẫu.
3. Khối lượng ổn nhưng bị ép giá → giảm cấp chất lượng, tính bằng tiền, thường lớn hơn phần mất khối lượng.

## 6. Tỷ lệ thu hồi thành phẩm giảm

1. Cân bằng khối lượng (`thu_hoi`). Hao hụt không rõ nguyên nhân tăng → cân, ghi chép, thất lạc.
2. Tổng khối lượng giữ, thành phẩm chính giảm, phụ phẩm (tấm) tăng → nguyên liệu hoặc thông số máy.
3. Tách theo **lô nguyên liệu** và theo **ca**. Lệch theo lô → chất lượng đầu vào (PT 07, 25), sửa ở giá thu mua theo chất lượng. Lệch theo ca với cùng loại lô → vận hành.

## 7. Dây chuyền không đạt sản lượng

1. Tách A, P, Q (`oee`). A thấp vì **thiếu nguyên liệu** là bài toán mùa vụ và thu mua, không phải bảo trì (PT 26, 09).
2. A thấp vì hỏng máy, đổi quy cách → bảo trì, giảm thời gian đổi sản phẩm. P thấp → dừng ngắn không được ghi. Q thấp → PT 27.

## 8. Hết tiền giữa vụ, phải giảm thu mua

1. Lập dòng tiền theo tháng hoặc tuần (`dong_tien`), chạy thêm kịch bản `tre_thu` một kỳ. Bình quân năm che mất đỉnh.
2. Phần thiếu do **tồn kho chờ giá** → quyết định đầu cơ, tách khỏi nhu cầu vận hành (PT 13, 14).
3. Do khách trả chậm → PT 19. Do ứng vật tư chưa thu hồi → PT 16.

## 9. Lỗ vì giá nông sản hoặc giá đầu vào biến động

1. Tính **vị thế ròng** từng ngày: đã mua chưa bán trừ đã bán chưa mua, gồm cả hợp đồng thu mua giá cố định với nông dân (`vi_the_gia`).
2. Lỗ xấp xỉ vị thế × mức đổi giá → rủi ro giá chưa phòng vệ (PT 14). Lệch xa → rủi ro cơ sở, tỷ giá, hoặc chất lượng.
3. Phía đầu vào → PT 10 (nguồn thay thế), PT 03 (giảm lượng dùng thừa).

## 10. Nông dân, hợp tác xã không giao đủ hàng

1. Tách phần thiếu thành **mất mùa có xác nhận** và **bán ra ngoài** (`hop_dong`).
2. Vẽ tỷ lệ bán ra ngoài cạnh chênh lệch giá thị trường so với giá hợp đồng theo tuần. Đi cùng nhau → cơ chế giá. Không đi cùng → thanh toán chậm, khâu cân và phân loại gây mất lòng tin, hoặc sản lượng cam kết đặt quá cao so với lịch sử (PT 16, 01).

## 11. Giá bán bình quân giảm mạnh hơn giá thị trường

1. `gia_luong_co_cau` theo khách hàng, rồi theo thị trường, rồi theo cấp chất lượng. Phần cơ cấu lớn ở tầng nào thì nguyên nhân ở tầng đó.
2. Theo khách hàng → PT 19. Theo thời điểm bán (dồn chính vụ) → PT 21, tính `tru_hang`. Theo cấp chất lượng → PT 08, 27.
3. Tách hiệu ứng tỷ giá nếu doanh thu bằng USD.

## 12. Tồn kho tăng, hàng cận hạn nhiều

1. So với **cùng kỳ**, không so tháng trước: tồn sau vụ thu mua là chủ đích.
2. Vượt cùng kỳ → so sản lượng nhập với dự báo bán: mua, sản xuất quá nhanh (PT 09, 36) hay bán chậm (PT 18, 39).
3. Tổng tồn bình thường mà hàng cận hạn tăng → vài mã hàng tồn lâu, hoặc xuất kho không theo hạn dùng.

## 13. Lô xuất khẩu bị cảnh báo, từ chối, trả về

1. Xếp nguyên nhân theo Pareto (`pareto`): dư lượng, kim loại nặng, dịch hại, giấy tờ, mã vùng trồng.
2. Dư lượng, kim loại nặng → truy ngược vùng trồng, đất, nước, phân bón (PT 02, 32). Giấy tờ, mã → PT 34. Dị vật, vi sinh → nhà máy (PT 31).
3. Tính ngay phạm vi ảnh hưởng: mã vùng liên quan có mặt trong bao nhiêu lô (`truy_xuat`), rồi PT 33 nếu hàng đã ra thị trường.

## 14. Chưa sẵn sàng cho quy định chống phá rừng của EU

1. Tỷ lệ lô truy xuất đầy đủ **theo nguồn thu mua** (`truy_xuat`). Phần thiếu thường dồn ở hàng qua đại lý.
2. Có mã nhưng thiếu tọa độ → bổ sung tọa độ; đủ tọa độ nhưng chưa đối chiếu ranh giới rừng → bước sàng lọc (PT 32, 34).
3. Trong lúc chờ, tách riêng luồng hàng đã đủ dữ liệu cho EU, không trộn lô. Kiểm tra lại ngày áp dụng và nhóm doanh nghiệp trong `vietnam-context.md`.

## 15. Chi phí phân phối trên doanh thu tăng

1. Tách theo kênh rồi theo khoản: kho, vận chuyển, giao chặng cuối, chi phí kênh (PT 38).
2. Từng kênh không đổi mà tổng tăng → cơ cấu kênh dịch sang kênh đắt. Một kênh tăng → kích cỡ đơn, tần suất giao hoặc phí trưng bày.

## 16. Đầu tư máy móc, drone, tự động hóa không thấy hiệu quả

1. So với **nhóm đối chứng cùng vụ** (`doi_chung`), không so trước với sau: thời tiết và giá đổi cả hai nhóm.
2. Lợi ích trên ha đạt kế hoạch nhưng tổng không đạt → diện tích phủ thấp, thiếu người vận hành (PT 40, 06, `hoa_von_may`).
3. Lợi ích trên ha không đạt → công nghệ không hợp điều kiện, hoặc giả định lúc duyệt quá lạc quan (PT 15, 41).

## 17. Chuẩn bị cho hạn, mặn mùa khô

1. Xếp vùng theo tổn thất kỳ vọng (`ton_that_khi_hau`) **và** theo mức mất nếu xảy ra. Vườn cây lâu năm xác suất thấp vẫn đáng ưu tiên vì mất nhiều năm.
2. Cân bằng nước theo tháng, loại phần nước vượt ngưỡng mặn (`can_bang_nuoc`, PT 24).
3. Quyết định theo mốc thời gian: đổi lịch gieo sạ, tích nước, mua bảo hiểm đều phải xong trước khi mặn tới (PT 22, 17). Dự báo trình bày theo kịch bản.

## 18. Vùng nguyên liệu, nhà máy, kế toán báo ba con số khác nhau

1. Đối chiếu theo thứ tự hay lệch nhất: độ ẩm quy đổi, thời điểm ghi nhận (ngày cân, ngày nhập kho, ngày hóa đơn), diện tích, hàng mua ngoài lẫn hàng liên kết.
2. Lấy một tuần, một điểm cân, dò từng phiếu. Một mẫu nhỏ khớp hoàn toàn đáng tin hơn so tổng cả vụ.
3. Chốt định nghĩa ở `conventions.md` mục 1 rồi mới tính lại.
