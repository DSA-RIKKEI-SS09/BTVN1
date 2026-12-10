"""Chương trình CLI quản lý danh sách đặt cọc trước của CellphoneS."""

from dat_coc import make_list, to_text


def _parse_int(raw: str):
    """Chuyển chuỗi nhập thành số nguyên chặt chẽ (từ chối số thực, chữ, rỗng)."""
    s = raw.strip()
    if not s:
        return None
    if s.startswith(("+", "-")):
        sign = s[0]
        digits = s[1:]
        if not digits.isdigit():
            return None
        return int(sign + digits)
    if not s.isdigit():
        return None
    return int(s)


def _print_main_menu() -> None:
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def _handle_view(lst) -> None:
    print("1. Toàn bộ  2. Một trang 3 khách")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print(to_text(lst))
        print(f"Tổng: {len(lst)} khách")
    elif choice == "2":
        raw_pos = input("Từ vị trí: ")
        pos = _parse_int(raw_pos)
        if pos is None:
            if len(lst) == 0:
                print("Vị trí không hợp lệ (danh sách hiện có 0 khách).")
            else:
                print(f"Vị trí không hợp lệ (hợp lệ: 1..{len(lst)}).")
            return
        ok, msg, lines = lst.page(pos, 3)
        if not ok:
            print(msg)
            return
        for line in lines:
            print(line)
    else:
        print("Lựa chọn không hợp lệ.")


def _handle_deposit(lst) -> None:
    ma_kh = input("Mã khách: ")
    ok, msg, _ = lst.append(ma_kh)
    print(msg)


def _handle_priority_insert(lst) -> None:
    ma_kh = input("Mã khách ưu tiên: ")
    ok_code, code_msg = lst.validate_customer_code(ma_kh)
    if not ok_code:
        print(code_msg)
        return

    raw_pos = input("Vị trí chèn: ")
    pos = _parse_int(raw_pos)
    max_pos = len(lst) + 1
    if pos is None:
        print(f"Vị trí không hợp lệ (hợp lệ: 1..{max_pos}).")
        return

    ok, msg = lst.insert_at(pos, ma_kh)
    print(msg)


def _handle_cancel(lst) -> None:
    if lst.is_empty():
        print("Danh sách đang trống, không thể hủy suất.")
        return

    raw_pos = input("Vị trí cần hủy: ")
    pos = _parse_int(raw_pos)
    if pos is None:
        print(f"Vị trí không hợp lệ (hợp lệ: 1..{len(lst)}).")
        return

    ok, msg = lst.remove_at(pos)
    print(msg)


def run() -> None:
    """Chạy vòng lặp CLI chính."""
    lst = make_list()
    first_loop = True

    while True:
        if first_loop:
            _print_main_menu()
            first_loop = False
        else:
            print("\n[menu chính]")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _handle_view(lst)
        elif choice == "2":
            _handle_deposit(lst)
        elif choice == "3":
            _handle_priority_insert(lst)
        elif choice == "4":
            _handle_cancel(lst)
        elif choice == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    run()
