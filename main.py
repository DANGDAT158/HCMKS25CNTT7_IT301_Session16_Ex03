"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                items = input("Thuốc: ")
                print(f"Đã tạo đơn {add_order(book, phone, items)}.")
            elif choice == "2":
                phone = input("Số điện thoại: ")
                print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                sub = input("Chọn: ").strip()
                if sub == "1":
                    print("Các đơn: " + ", ".join(orders_of(book, phone)))
                elif sub == "2":
                    code, quantity = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {code} ({quantity})")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "3":
                code = input("Mã đơn: ")
                print(f"Đã hủy đơn của khách {cancel_order(book, code)}.")
            elif choice == "4":
                print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
