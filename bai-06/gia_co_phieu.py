"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên."""

    text_stripped = text.strip() if isinstance(text, str) else str(text)

    if not text_stripped.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")

    text_int = int(text_stripped)

    if not 1000 <= text_int <= 10000000:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")

    prices.append(text_int)

    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống)."""

    if len(prices) == 0:
        return ([], None)

    if k > len(prices):
        k = len(prices)

    recent_prices = prices[-k:]

    total = sum(recent_prices)
    average = total // len(recent_prices)

    return (recent_prices, average)


def best_trade(prices):
    """Tìm giao dịch mua và bán có lợi nhuận cao nhất."""

    if len(prices) < 2:
        return None

    min_price = prices[0]
    min_price_index = 1

    best_profit = 0
    buy_session = 0
    sell_session = 0

    count = 0

    while count < len(prices):
        current_price = prices[count]
        current_profit = current_price - min_price

        if current_profit > best_profit:
            best_profit = current_profit
            buy_session = min_price_index
            sell_session = count + 1

        if current_price < min_price:
            min_price = current_price
            min_price_index = count + 1

        count += 1

    if best_profit == 0:
        return None

    return (buy_session, sell_session, best_profit)


def benchmark(sizes, number=5):
    results = []

    for n in sizes:
        prices = make_big_prices(n)

        seconds = timeit.timeit(
            lambda: best_trade(prices),
            number=number
        )

        ms = seconds * 1000
        mem = sys.getsizeof(prices)

        tuple_time = (n, ms, mem)
        results.append(tuple_time)

    return results