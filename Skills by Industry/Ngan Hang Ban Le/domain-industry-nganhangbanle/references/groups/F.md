# Nhóm F. Hiệu quả tài chính và quản trị biên lãi

Với phần lớn ngân hàng bán lẻ Việt Nam, thu nhập lãi thuần vẫn chiếm phần lớn tổng thu nhập. Vì vậy, chỉ cần NIM thay đổi vài chục điểm cơ bản, lợi nhuận đã thay đổi đáng kể. Hai phân tích trong nhóm này giúp ngân hàng biết NIM nhạy với lãi suất đến đâu và giá sản phẩm đang hợp lý hay chưa.

Phân tích trong nhóm: [PT 33 Độ nhạy lãi suất và biên lãi ròng](../pt/PT33.md) · [PT 34 Chênh lệch lãi suất và chiến lược định giá](../pt/PT34.md)

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm F: NIM thay đổi vì lý do gì?*

```text
Biên lãi ròng (NIM)
   ≈ Lợi suất tài sản − Chi phí vốn (theo cơ cấu bảng cân đối)
   + Lợi suất tài sản
        Giá cho vay theo sản phẩm (PT 34)
        Độ co giãn giá theo phân khúc (PT 34)
   − Chi phí vốn
        Lãi suất huy động so với thị trường (PT 34)
        Tỷ lệ CASA (PT 36)
   × Cơ cấu bảng cân đối
        Cơ cấu tài sản sinh lãi (PT 33)
        Spread và tỷ trọng từng sản phẩm (PT 34)
   ± Độ nhạy lãi suất
        Chênh lệch định giá lại theo kỳ hạn (PT 33)
        Kịch bản lãi suất, tiền gửi dịch chuyển (PT 33)

Liên kết ngang: CASA (36) nằm ở nhóm G nhưng là đòn bẩy lớn nhất của chi phí vốn trong nhóm F.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

NIM xấp xỉ bằng lợi suất tài sản trừ chi phí vốn, có điều chỉnh theo cơ cấu bảng cân đối. Bốn động lực là lợi suất tài sản, chi phí vốn, cơ cấu bảng cân đối (tỷ trọng và spread của từng sản phẩm) và độ nhạy lãi suất. Nhánh độ nhạy mang dấu cộng trừ vì cùng một chênh lệch kỳ hạn có thể làm NIM tăng hoặc giảm tùy chiều đi của lãi suất.

Nhóm F liên kết chặt với nhóm G: tỷ lệ CASA được phân tích ở nhóm G nhưng là đòn bẩy lớn nhất của chi phí vốn. Đây là ví dụ cho thấy các Driver Tree của từng nhóm cần được nối với nhau khi phân tích toàn ngân hàng.

**Ví dụ đọc cây (tình huống giả định).** NIM giảm dù giá cho vay không đổi. Đi sang nhánh chi phí vốn thấy CASA giảm và lãi suất huy động kỳ hạn ngắn tăng; đi xuống nhánh độ nhạy thấy phần lớn tiền gửi được định giá lại trong ba tháng, nhanh hơn tài sản (PT 33, PT 36).
