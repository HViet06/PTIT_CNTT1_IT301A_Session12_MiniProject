# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** 
- **Lớp:** 
- **Link repository:** 
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** 

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ | LinkedQueue | enqueue O(1), dequeue O(1), roi_hang O(n) | Phù hợp nguyên tắc FIFO, thêm cuối và lấy đầu nhanh | List vì pop(0) có O(n) |
| Gọi xe luân phiên | Hai LinkedQueue | goi_xe O(1) | Quản lý riêng hai nhóm ưu tiên và thường | Một list chung vì khó quản lý hai mức ưu tiên |
| Xe rời hàng chờ | LinkedQueue | O(n) | Duyệt node để tìm và xóa xe | Dict vì không phù hợp yêu cầu cấu trúc dữ liệu |
| Lịch sạc có Hoàn tác, Làm lại | List và hai LinkedStack | dat_lich O(n), huy_lich O(n), hoan_tac O(n), lam_lai O(n) | Stack phù hợp LIFO, list giữ thứ tự lịch và vị trí thao tác | Queue vì không phù hợp thứ tự hoàn tác |
| Danh sách 5 xe vừa gọi | Deque | append O(1) | Giới hạn số phần tử bằng maxlen=5 | List vì phải tự xóa phần tử cũ |
| Tính tiền theo bậc | Đệ quy | O(b), với b là số bậc giá được xử lý | Phù hợp yêu cầu tính tiền bằng đệ quy | Vòng lặp vì không đáp ứng yêu cầu đề bài |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới vào tail |
| LinkedQueue.dequeue | O(1) | Cập nhật head |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ hàng |
| LichSac.huy_lich | O(n) | Tìm biển số trong danh sách |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn lại biển số vào đúng vị trí |
| TramSac.xe_den | O(n) | Kiểm tra xe trùng trong hai hàng |
| TramSac.goi_xe | O(1) | Lấy đầu một trong hai hàng |

## 3. Số đo hiệu năng

Dán kết quả thực tế của chức năng 10 tại đây.

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
```

Nhận xét:

Khi số lượng phần tử tăng gấp đôi, thời gian lấy hết phần tử của list thường tăng gần bốn lần do pop(0) phải dịch chuyển các phần tử còn lại. LinkedQueue và deque có thời gian tăng gần hai lần vì mỗi thao tác lấy phần tử đều có độ phức tạp O(1). Vì vậy, LinkedQueue và deque phù hợp hơn khi cần triển khai hàng đợi có số lượng phần tử lớn. Trong VoltGo, LinkedQueue được lựa chọn để đáp ứng yêu cầu tự cài đặt bằng Node.

## 4. Phân tích mã do AI sinh

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt danh sách và cộng tổng kWh |
| ai_bo_phien_xong | Sai | O(n²) trong trường hợp xóa nhiều phần tử | Xóa phần tử khi đang duyệt làm thay đổi danh sách và có thể bỏ sót phần tử |
| ai_dem_luot | Đúng về kết quả với dữ liệu hợp lệ | O(n²) | Dùng count và kiểm tra danh sách kết quả nhiều lần |

Bản sửa `bo_phien_xong` tạo danh sách mới, chỉ duyệt dữ liệu đầu vào một lần, giữ nguyên thứ tự và không làm thay đổi danh sách ban đầu.