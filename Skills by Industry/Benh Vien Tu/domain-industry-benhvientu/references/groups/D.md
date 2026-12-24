# Nhóm D. Bảo hiểm, hồ sơ và dòng tiền

Bốn phân tích trong nhóm này theo chân đồng tiền sau khi người bệnh ra viện: hồ sơ được gửi đi, được giám định, bị từ chối hoặc được trả, rồi về tài khoản. Khi cách trả tiền chuyển sang theo nhóm chẩn đoán, chất lượng hồ sơ và mã bệnh sẽ quyết định doanh thu.

Phân tích trong nhóm: [PT 13 Từ chối thanh toán bảo hiểm y tế](../pt/PT13.md) · [PT 14 Chất lượng mã hóa và hồ sơ bệnh án](../pt/PT14.md) · [PT 15 Công nợ và số ngày thu tiền](../pt/PT15.md) · [PT 16 Mức sẵn sàng với thanh toán theo nhóm chẩn đoán](../pt/PT16.md)

## Cây chỉ số

```text
Tiền thu về từ bên trả viện phí
   = Số đề nghị thanh toán
      Ca có bảo hiểm (PT 09)
      × Mức trả mỗi ca (PT 16)
   - Bị từ chối
      Giám định (PT 13)
      + Mã hóa, hồ sơ (PT 14)
   - Công nợ tăng thêm (PT 15)
```

Dấu trước mỗi nhánh cho biết cách ghép nhánh đó với nhánh liền trước cùng cấp: × nhân, + cộng, - trừ, ÷ chia. Số PT trong ngoặc là phân tích đo nhánh đó.

## Đọc cây và truy vết

Gốc của cây là **số tiền thu về từ các bên trả viện phí trong kỳ**. Chỉ số này bằng **số đề nghị thanh toán trừ phần bị từ chối trừ phần công nợ tăng thêm**. Số đề nghị thanh toán phụ thuộc số ca có bảo hiểm (PT 09) và mức trả mỗi ca (PT 16). Phần bị từ chối phụ thuộc giám định (PT 13) và chất lượng mã hóa, hồ sơ (PT 14). Công nợ tăng thêm (PT 15) cho biết tiền đang nằm lại ở bên nào.

**Ví dụ truy vết (minh họa).** Tiền BHYT thu về trong tháng của Hệ thống Bệnh viện Minh Họa giảm từ 21,4 tỷ xuống 20,0 tỷ đồng, dù số đề nghị thanh toán tăng từ 22,6 tỷ lên 23,2 tỷ. Đi xuống cây, phần bị từ chối tăng từ 0,4 lên 0,7 tỷ và công nợ tăng thêm từ 0,8 lên 2,5 tỷ. Mức giảm 1,4 tỷ gồm +0,6 tỷ từ đề nghị, -0,3 tỷ từ chối và -1,7 tỷ công nợ. Kết luận: công nợ kéo giảm nhiều nhất, nên việc đầu tiên là xem tiền đang nằm lại ở khâu bệnh viện gửi hồ sơ hay khâu bên trả (PT 15), sau đó mới tới tỷ lệ từ chối.
