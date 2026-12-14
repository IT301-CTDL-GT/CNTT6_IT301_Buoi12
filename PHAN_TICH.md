# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** 
- **Lớp:** 
- **Link repository:** 
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** 12th Gen Intel(R) Core(TM) i7-12650H; Windows 11, build NT 10.0.26300.0; Python 3.13.13

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue`: một hàng ưu tiên và một hàng thường | `enqueue`, `dequeue`: O(1); `to_list`: O(n); `size`, `is_empty`: O(1) | `enqueue` và `dequeue` ở hai đầu hàng diễn ra thường xuyên, cần thời gian cố định và không phụ thuộc độ dài hàng. Hai hàng riêng giúp lấy xe ưu tiên hoặc xe thường theo đúng luồng. | Không dùng `list` vì `pop(0)` và chèn đầu là O(n); không dùng `collections.deque` cho hàng gốc vì yêu cầu của bài là tự cài hàng bằng danh sách liên kết. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` cùng biến đếm `_lien_tiep` và deque `gan_day` | Chọn và gọi một xe: O(1); thêm xe vừa gọi vào `gan_day`: O(1) | Hai hàng `LinkedQueue` cho phép lấy đầu hàng O(1). Biến đếm theo dõi tối đa ba xe ưu tiên liên tiếp; deque có giới hạn tự loại xe cũ. | Không dùng một danh sách tổng hợp vì cần O(n) để gộp/gỡ và luân phiên hai loại hàng; không dùng hai danh sách thường xuyên `pop(0)` vì chi phí O(n). |
| Xe rời hàng chờ (FR-07) | Tìm ở hai `LinkedQueue`, mỗi hàng dùng nút liên kết | `roi_hang`: O(n) xấu nhất; nếu node đầu tiên là O(1), node cuối hoặc không tìm thấy là O(n) | Mỗi hàng cần hỗ trợ bỏ một node ở vị trí bất kỳ, không chỉ bỏ đầu hàng. Nút liên kết cho phép sửa liên kết trực tiếp sau khi đã tìm thấy node. | Không dùng `list.remove`/`pop(i)` vì vẫn phụ thuộc tìm kiếm và dịch chuyển phần tử; không dùng một deque tổng hợp vì không cài đặt thao tác xóa node theo giá trị ở giữa trong O(1) khi chưa biết vị trí. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list ds_lich` cùng hai `LinkedStack`: `_lich_su` và `_lam_lai` | `dat_lich`: trung bình O(n) do kiểm tra trùng, còn chèn cuối có thể coi O(1); `huy_lich`: O(n); `hoan_tac`, `lam_lai`: O(n) xấu nhất do thao tác trên list, còn push/pop ngăn xếp là O(1) | `list` giữ thứ tự lịch hiển thị và hỗ trợ chèn/xoá đúng vị trí; hai ngăn xếp lưu thao tác gần nhất và cho phép hoàn tác/làm lại cục bộ. | Không dùng hai danh sách thay ngăn xếp vì không có thao tác đỉnh O(1) rõ ràng; không dùng hàng đợi vì Hoàn tác và Làm lại phải truy cập phần tử mới nhất. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append`, truy cập độ dài và chuyển thành list để hiển thị: O(1) cho phần thêm; lấy toàn bộ 5 xe là O(5) = O(1) | Khi thêm xe thứ sáu, deque tự loại xe cũ nhất và luôn giữ tối đa 5 phần tử. Xe mới nhất được hiển thị ở cuối. | Không dùng `list` cộng `pop(0)` vì bỏ phần tử đầu là O(n); không tự quản lý mảng tròn nếu deque chuẩn đã đáp ứng đủ và an toàn hơn. |
| Tính tiền theo bậc (FR-08) | Hàm đệ quy, duyệt tuần tự các cặp bậc trong `BANG_GIA` | Với `b` bậc: O(b); với bảng giá hiện có có ba bậc nên O(1) theo giới hạn đầu vào; bộ nhớ đệ quy O(b), với bảng hiện là O(1) | Đệ quy mô tả đúng quy tắc cộng từng bậc, không tính lại các phần kWh đã thuộc bậc trước. Hàm không dùng vòng lặp hay hàm tạo list như yêu cầu. | Không dùng vòng lặp `for`/`while` vì bài yêu cầu đệ quy; không dùng công thức tính toàn bộ bằng công thức đóng mà không khai thác cấu trúc bậc có thể làm giảm tính tổng quát và dễ sai. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Luôn nối nút mới vào `tail` và cập nhật con trỏ đầu nếu hàng rỗng. |
| LinkedQueue.dequeue | O(1) | Luôn lấy giá trị ở `head` và di chuyển con trỏ đầu. |
| LinkedQueue.roi_hang | O(n) | Phải duyệt danh sách liên kết để tìm node đầu tiên có giá trị cần xoá. |
| LichSac.huy_lich | O(n) | `in`, `index`, `pop` trên `ds_lich` có thể duyệt hoặc dịch chuyển nhiều phần tử. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Ngăn xếp pop O(1), nhưng chèn lại biển số vào vị trí cũ có thể dịch chuyển phần tử trong `list`. |
| TramSac.xe_den | O(n) | Phải chuyển hai hàng qua `to_list()` để kiểm tra trùng biển số trước khi chèn vào một hàng. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra hai hàng rỗng, `dequeue` một xe và cập nhật biến đếm/deque 5 xe. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 395.8 | 2.2 | 0.5
40000 | 1526.6 | 4.2 | 1.0
80000 | 5986.8 | 8.8 | 1.9
```

Khi n gấp đôi từ 20.000 lên 40.000, `list.pop(0)` tăng khoảng 3,9 lần, `LinkedQueue.dequeue()` tăng khoảng 1,9 lần và `deque.popleft()` tăng khoảng 2,0 lần. Khi n tăng từ 40.000 lên 80.000, ba tỉ lệ tương ứng là khoảng 3,9 lần, 2,1 lần và 1,9 lần. Mô hình list có `pop(0)` là O(n), nên tốn thời gian khoảng bình phương khi số phần tử tăng gấp đôi do mỗi lần lấy đầu phải dịch các phần tử còn lại. Ngược lại, `LinkedQueue.dequeue()` và `deque.popleft()` là O(1), nên thời gian tăng gần tỉ lệ thuận với n. Vì VoltGo cần gọi xe và xếp xe ở hai đầu luồng, nên nên dùng hàng liên kết đã cài hoặc `deque`; không nên dùng `list.pop(0)`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt đúng một lần danh sách `ds_phien` và cộng trường `kwh`; có bộ nhớ bổ sung O(1). |
| ai_bo_phien_xong | Sai | O(n²) xấu nhất do phải gọi `remove` trong vòng lặp | Hàm thay đổi `ds_phien` bằng `remove` thay vì trả list mới. Xóa trong khi lặp làm bỏ sót phiên xong liên tiếp và làm thay đổi cả thứ tự/lệnh gọi ban đầu. Bản sửa `bo_phien_xong` dùng list comprehension để giữ các phiên chưa xong, không sửa đầu vào và có O(n). |
| ai_dem_luot | Đúng kết quả, nhưng không tối ưu | O(n²) xấu nhất | Với mỗi phần tử, hàm tạo danh sách tên biển số và gọi `count`, do đó một danh sách n biển số có thể phải quét nhiều lần. Với một danh sách có thứ tự xuất hiện đầu tiên, bản sửa tối ưu có thể dùng dict để đếm O(n) thời gian và O(u) bộ nhớ, với `u` là số biển số khác nhau. |
