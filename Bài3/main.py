"""Chương trình menu An Khang Prescription CLI."""

from don_thuoc import add_order, cancel_order, make_book, orders_of, top_medicine

MENU = """===== AN KHANG - ĐƠN THUỐC =====
1. Tạo đơn
2. Tra cứu theo khách
3. Hủy đơn
4. Thoát"""


def main():
    book = make_book()
    while True:
        print(MENU)
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                items = input("Thuốc: ")
                print(f"Đã tạo đơn {add_order(book, phone, items)}.")
            elif choice == "2":
                phone = input("Số điện thoại: ")
                print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                sub_choice = input("Chọn: ").strip()
                if sub_choice == "1":
                    print(f"Các đơn: {', '.join(orders_of(book, phone))}")
                elif sub_choice == "2":
                    code, quantity = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {code} ({quantity})")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "3":
                order_id = input("Mã đơn: ")
                phone = cancel_order(book, order_id)
                print(f"Đã hủy đơn của khách {phone}.")
            elif choice == "4":
                print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        print()


if __name__ == "__main__":
    main()