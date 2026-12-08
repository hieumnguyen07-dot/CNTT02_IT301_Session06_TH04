"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def show_reorder_menu():
    print("1. Đảo ngược lộ trình")
    print("2. Bắt đầu từ điểm thứ k")


def read_pos(prompt):
    raw = input(prompt).strip()
    if not raw:
        raise ValueError("Vị trí phải là số nguyên")
    sign = 1
    digits = raw
    if raw[0] in ("+", "-"):
        if raw[0] == "-":
            sign = -1
        digits = raw[1:]
    if not digits or not digits.isdigit():
        raise ValueError("Vị trí phải là số nguyên")
    return sign * int(digits)


def format_route(route):
    if not route:
        return "(Lộ trình trống)"
    return " -> ".join(f"{idx + 1}. {stop}" for idx, stop in enumerate(route))


def main():
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(format_route(route))

        elif choice == "2":
            try:
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            try:
                pos = read_pos("Vị trí xóa: ")
                removed_name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {removed_name} (dịch {shifts} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            show_reorder_menu()
            sub_choice = input("Chọn kiểu sắp xếp (1-2): ").strip()
            if sub_choice == "1":
                swaps = reverse_route(route)
                print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
            elif sub_choice == "2":
                try:
                    k = read_pos("Bắt đầu từ điểm thứ k: ")
                    swaps = rotate_route(route, k)
                    print(f"Đã xoay ({swaps} lần đổi chỗ).")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
