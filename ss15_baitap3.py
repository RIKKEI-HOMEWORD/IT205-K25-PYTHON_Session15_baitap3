available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0


def calculate_ticket_price(quantity, ticket_class):
    """
    Tính tổng tiền vé máy bay.

    Tham số:
        quantity (int): Số lượng vé.
        ticket_class (int): 1 là Economy, 2 là Business.

    Giá trị trả về:
        float: Tổng tiền sau khi cộng 5% phí dịch vụ.
    """
    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = quantity * ticket_price
    service_fee = subtotal * 0.05
    total = subtotal + service_fee

    return total


def book_ticket(quantity, ticket_class, total):
    global available_seats
    global flight_revenue

    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return

    if ticket_class == 1:
        class_name = "Economy"
        ticket_price = BASE_PRICE
    else:
        class_name = "Business"
        ticket_price = BASE_PRICE * 1.5

    subtotal = quantity * ticket_price
    service_fee = subtotal * 0.05

    available_seats -= quantity
    flight_revenue += total

    print("-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {quantity} | Hạng: {class_name}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Phí dịch vụ (5%): ${service_fee}")
    print(f"Tổng thanh toán: ${total}")
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")


def cancel_ticket(quantity):
    global available_seats
    global flight_revenue

    if available_seats + quantity > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0

    refund = quantity * BASE_PRICE * 0.8

    available_seats += quantity
    flight_revenue -= refund

    return refund


def print_report():
    """
    In báo cáo tình trạng chuyến bay.

    Báo cáo gồm:
    - Sức chứa tối đa.
    - Ghế đã đặt.
    - Ghế trống.
    - Tổng doanh thu.
    """
    booked = 50 - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")


def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")

            try:
                quantity = int(input("Nhập số lượng vé: "))

                if quantity <= 0:
                    print("Số lượng vé không hợp lệ.")
                    continue

                ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))

                if ticket_class != 1 and ticket_class != 2:
                    print("Hạng vé không hợp lệ.")
                    continue

                total = calculate_ticket_price(quantity, ticket_class)
                book_ticket(quantity, ticket_class, total)

            except:
                print("Vui lòng nhập đúng kiểu dữ liệu.")

        elif choice == "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")

            try:
                quantity = int(input("Nhập số lượng vé muốn hủy: "))

                if quantity <= 0:
                    print("Số lượng vé không hợp lệ.")
                    continue

                refund = cancel_ticket(quantity)

                if refund > 0:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund}")
                    print(f"Ghế trống hiện tại: {available_seats}")

            except:
                print("Vui lòng nhập đúng kiểu dữ liệu.")

        elif choice == "3":
            print_report()

        elif choice == "4":
            print("Đóng hệ thống thành công!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()