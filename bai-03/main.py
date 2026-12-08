"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import (
    add_order,
    cancel_order,
    drop_cancelled,
    make_orders,
    merge_duplicates,
    money,
    reverse_in_place,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    if not orders:
        print("Chưa có đơn nào.")
        return

    for index, order in enumerate(orders, start=1):
        print(f"{index}. {order[0]} | {order[1]} | {money(order[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """In menu phụ và thực hiện thao tác dọn danh sách được chọn."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    choice = input("Chọn thao tác: ").strip()

    try:
        choice_number = int(choice)
    except ValueError:
        print("Lựa chọn không hợp lệ.")
        return

    if choice_number == 1:
        removed = drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
    elif choice_number == 2:
        removed = merge_duplicates(orders)
        print(f"Đã gộp {removed} đơn trùng. Còn {len(orders)} đơn.")
    elif choice_number == 3:
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    orders = make_orders()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            choice_number = int(choice)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice_number < 1 or choice_number > 5:
            print("Lựa chọn không hợp lệ.")
        elif choice_number == 1:
            show_orders(orders)
        elif choice_number == 2:
            code = input("Mã đơn: ")
            amount_text = input("Số tiền: ")
            try:
                order = add_order(orders, code, amount_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã nhận đơn {order[0]}.")
        elif choice_number == 3:
            code = input("Mã đơn: ")
            try:
                count = cancel_order(orders, code)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã hủy {count} đơn.")
        elif choice_number == 4:
            clean_menu(orders)
        else:
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
