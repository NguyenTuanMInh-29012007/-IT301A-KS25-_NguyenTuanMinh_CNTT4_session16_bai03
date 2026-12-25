# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output


| Chức năng            | Dữ liệu nhập (kiểu)    | Kết quả in ra khi hợp lệ                   | Thông báo trong các bẫy                                                                                                                                                                                                                                                                                |
| ---------------------- | -------------------------- | ---------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 Tạo đơn           | Str, int                   | Tạo đơn thuốc có mã {...} thành công!  | Số điện thoại 10 chữ số, bắt đầu bằng 0 (bỏ khoảng trắng); dòng thuốc cách nhau dấu phẩy; mã thuốc 2 đến 8 chữ cái hoặc chữ số (không phân biệt hoa thường), số lượng 1 đến 10; một thuốc không được lặp trong đơn. Đơn lỗi không được lấy mã đơn |
| 2 Tra cứu theo khách | int (Nhập Menu phụ), str | Danh sách đơn hoặc thuốc mua nhiều nhất | Lựa chọn không hợp lệ, chưa có đơn nào, số điện thoại nhập không hợp lệ                                                                                                                                                                                                                  |
| 3 Hủy đơn           | str                        | Trả ra số điện thoại của đơn xóa      | Tra cứu khách đó báo chưa có đơn; hủy lại đơn đã hủy báo không có đơn                                                                                                                                                                                                                 |
| 4 Thoát               | Không                     | Cảm ơn bạn đã sử dụng dịch vụ!        | Không                                                                                                                                                                                                                                                                                                     |

## 2. Luồng chương trình

- MENU: Hiệu thuốc An Khang cho lặp vòng lặp để chọn đúng chức năng cho đến khi nhập 4 thoát chương trình:
  - 1 - Tạo đơn: Nhập số điện thoại, dòng thuốc và mã thuốc, số lượng để tạo đơn mới đồng thời validate số điện thoại, mã thuốc và số lượng . Nếu lặp đơn thì không append đơn mà chỉ tăng số lượng của đơn có mã trùng đó
  - 2 - Tra cứu theo khách: chọn chức năng nhỏ bên trong , choice == 1 thì hiển thị danh sách mà người dùng cần, choice == 2 thì hiển thị đơn thuốc được mua nhiều nhất
  - 3 - Hủy đơn: nếu thêm đơn vào cuối thì người dùng chỉ cần pop() xóa ra đơn mới nhất khi được thêm vào danh sách là được hủy đơn
  - 4 - Thoát chương trình

## 3. Hai dict sau từng thao tác


| Thao tác                   | orders                 | by_phone                                             |
| --------------------------- | ---------------------- | ---------------------------------------------------- |
| Sổ mẫu                    | DT0001, DT0002, DT0003 | 0912345678: [DT0001, DT0003]<br>0987654321: [DT0002] |
| Xem danh sách đơn        | Không đổi           | Không đổi                                         |
| Xem thuốc mua nhiều nhất | Không đổi           | Không đổi                                         |
| Tạo đơn lỗi thuốc lặp | Không đổi           | Không đổi                                         |
| Tạo đơn lỗi sai dạng   | Không đổi           | Không đổi                                         |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

**Vì sao tạo mã đơn sau khi kiểm tra dữ liệu:** nếu lấy mã trước mà đơn bị lỗi thì mã đó bị bỏ phí, làm mã đơn nhảy số. Kiểm tra xong mới lưu cũng giúp sổ không bị ghi dở


| Cách tra                   | Big-O | Giải thích                                        |
| --------------------------- | ----- | --------------------------------------------------- |
| Duyệt list toàn bộ đơn | O(n)  | Phải xét từng đơn                              |
| Dùng dict`by_phone`        | O(k)  | Tìm khách trung bình O(1), rồi lấy k mã đơn |

Số đơn của một khách (k) nhỏ hơn nhiều so với tổng số đơn (n), nên dùng dict nhanh hơn
