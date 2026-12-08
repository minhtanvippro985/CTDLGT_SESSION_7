"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")

def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"

def main():
    prices = make_prices()

    while True:
        show_menu()
        choice = input("Nhập chức năng: ").strip()

        match choice:
            case "1":
                text_input = input("Nhập giá mới: ")

                try:
                    session = add_price(prices, text_input)
                    print(f"Đã thêm phiên {session}.")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "2":
                input_sess = input("Nhập số phiên muốn tính trung bình: ")

                try:
                    k = int(input_sess)

                    if k <= 0:
                        raise ValueError

                    recent_prices, average = recent_average(prices, k)

                    formatted_prices = ", ".join(
                        format_money(price) for price in recent_prices
                    )

                    print(formatted_prices)
                    print(
                        f"Trung bình {len(recent_prices)} phiên: "
                        f"{format_money(average)}"
                    )

                except ValueError:
                    print(" Số phiên phải là số nguyên dương")

            case "3":
                trade = best_trade(prices)

                if trade is None:
                    print("Không tìm được giao dịch có lợi nhuận")
                else:
                    buy_session, sell_session, profit = trade

                    print(
                        f"Mua phiên {buy_session}, "
                        f"bán phiên {sell_session}: "
                        f"lãi {format_money(profit)} mỗi cổ phiếu."
                    )

            case "4":
                sizes = [50000, 100000, 200000]
                results = benchmark(sizes)

                for n, ms, mem in results:
                    print(
                        f"{n} phiên | "
                        f"{ms:.3f} ms | "
                        f"{mem} bytes"
                    )

            case "5":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." )




if __name__ == "__main__":
    main()
