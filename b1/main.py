
"""
Chương trình menu hàng chờ tổng đài Mobifone.
Chạy: python main.py
"""

from tong_dai import make_queue, incoming, answer, waiting


def show_menu():
    """In menu chính."""
    print()
    print("===== MOBIFONE - TỔNG ĐÀI 9090 =====")
    print("1. Xem hàng chờ")
    print("2. Có cuộc gọi đến")
    print("3. Nhận cuộc gọi")
    print("4. Xem cuộc gọi tiếp theo")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính."""

    queue = make_queue()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem hàng chờ.
        if choice == "1":
            calls = waiting(queue)

            for index, call in enumerate(calls, start=1):
                print(f"{index}. {call[0]} | {call[1]}")

            print(f"Đang chờ: {queue.size()} cuộc gọi")

        # Chức năng 2: Cuộc gọi đến.
        elif choice == "2":
            phone = input("Số điện thoại: ")

            try:
                call = incoming(queue, phone)
                print(
                    f"Đã xếp {call[0]} ({call[1]}), "
                    f"vị trí {queue.size()}."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Nhận cuộc gọi.
        elif choice == "3":
            try:
                call = answer(queue)
                print(f"Đang nghe {call[0]} ({call[1]}).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Xem cuộc gọi tiếp theo.
        elif choice == "4":
            try:
                call = queue.peek()
                print(f"Tiếp theo: {call[0]} ({call[1]})")
            except IndexError:
                print("Không có cuộc gọi đang chờ.")

        # Chức năng 5: Thoát.
        elif choice == "5":
            print("Tổng đài kết thúc ca trực. Tạm biệt!")
            break

        # Nhập sai lựa chọn.
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
