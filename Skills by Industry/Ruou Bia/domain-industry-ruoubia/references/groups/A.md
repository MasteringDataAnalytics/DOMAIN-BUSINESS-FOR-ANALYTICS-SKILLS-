# Nhóm A. Thị trường và người tiêu dùng

Chín phân tích trong nhóm này trả lời câu hỏi nền tảng của mọi doanh nghiệp đồ uống: người tiêu dùng là ai, họ thích gì, họ mua qua kênh nào và vào thời điểm nào. Đây cũng là nhóm phụ thuộc nhiều nhất vào dữ liệu bên ngoài doanh nghiệp.

Phân tích trong nhóm: [PT 01 Phân khúc người tiêu dùng và sở thích](../pt/PT01.md) · [PT 02 Thay đổi nhân khẩu học và thị trường mới nổi](../pt/PT02.md) · [PT 03 Điều chỉnh hương vị theo vùng](../pt/PT03.md) · [PT 04 Xu hướng khẩu vị và tác động đến danh mục sản phẩm](../pt/PT04.md) · [PT 05 Hiệu quả bán hàng theo kênh](../pt/PT05.md) · [PT 06 Dự báo nhu cầu theo mùa vụ và sự kiện](../pt/PT06.md) · [PT 07 Thương mại điện tử và kênh số](../pt/PT07.md) · [PT 08 Trải nghiệm khách tham quan nhà máy và phòng thử rượu](../pt/PT08.md) · [PT 09 Hiệu quả tham gia hội chợ và lễ hội](../pt/PT09.md)

## Bối cảnh của nhóm

Ở Việt Nam, nhóm phân tích này có ba đặc thù. Thứ nhất, kênh tạp hóa và quán chiếm phần lớn sản lượng, nên dữ liệu bán đến người tiêu dùng cuối thường phải ghép từ nhiều nguồn: dữ liệu nhà phân phối, khảo sát điểm bán và panel bán lẻ. Thứ hai, quy định không bán cho người dưới 18 tuổi[28] nghĩa là mọi phân khúc người tiêu dùng chỉ được xây trên nhóm từ 18 tuổi trở lên. Thứ ba, mùa vụ Tết, mùa hè và các giải bóng đá lớn tạo ra những đỉnh nhu cầu rất rõ.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm A: các chỉ số thị trường liên kết với nhau thế nào?*

```text
Sản lượng bán đến người tiêu dùng
   = Số người mua × Lượng mua mỗi người × Mức hiện diện
   × Số người mua theo phân khúc
        Phân khúc và sở thích (từ 18 tuổi) (PT 01)
        Thay đổi nhân khẩu học, thị trường mới (PT 02)
        Khẩu vị theo vùng (PT 03)
   × Tần suất và lượng mua
        Xu hướng khẩu vị, danh mục (PT 04)
        Mùa vụ, Tết và sự kiện (PT 06)
   × Hiện diện đúng kênh
        Hiệu quả kênh tại chỗ, mang về (PT 05)
        Thương mại điện tử, kênh số (PT 07)
   !  (chỉ báo đi kèm) Trải nghiệm trực tiếp
        Phòng thử, tour nhà máy (PT 08)
        Hội chợ và lễ hội (PT 09)

Liên kết ngang: Quy định nồng độ cồn khi lái xe làm giảm tần suất ở kênh tại chỗ (05), kéo nhu cầu sang kênh mang về (07).
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Chín phân tích của nhóm A cùng phục vụ một kết quả: sản lượng bán đến người tiêu dùng. Driver Tree dưới đây chẻ kết quả đó thành ba động lực: số người mua mỗi phân khúc, tần suất và lượng mua, mức hiện diện ở đúng kênh và thời điểm.

**Ví dụ đọc cây (tình huống giả định).** Sản lượng quý này giảm ở miền Trung. Đi từ gốc xuống: số người mua không giảm, nhưng tần suất mua ở kênh tại chỗ giảm mạnh (PT 05), trong khi kênh mang về và thương mại điện tử tăng nhẹ (PT 07). Câu hỏi hành động: có nên chuyển ngân sách trưng bày sang kênh mang về ở vùng này không.
