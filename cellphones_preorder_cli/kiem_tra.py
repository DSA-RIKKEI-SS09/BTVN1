"""Tập lệnh kiểm thử tự động (6 mục) cho module CellphoneS Pre-order CLI."""

import subprocess
import sys

from dat_coc import make_list, to_text


def muc_1_danh_sach_mau():
    """Mục 1: Kiểm tra danh sách mẫu KH101..KH105, head, tail và to_text."""
    lst = make_list()
    assert len(lst) == 5, f"Kỳ vọng 5 khách, nhận {len(lst)}"
    assert lst.head is not None and lst.head.ma_khach == "KH101"
    assert lst.tail is not None and lst.tail.ma_khach == "KH105"
    assert to_text(lst) == "KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None"
    print("[PASS] Mục 1: Danh sách mẫu & to_text")


def muc_2_bay_1_va_2_dau_cuoi():
    """Mục 2: Bẫy 1 & Bẫy 2 — Chèn/hủy đầu, cuối, cập nhật head/tail và danh sách rỗng."""
    lst = make_list()

    # Chèn cuối (n + 1 = 6) -> cập nhật tail
    ok, _ = lst.insert_at(6, "kh106")
    assert ok and lst.tail.ma_khach == "KH106"

    # Chèn đầu (1) -> cập nhật head
    ok, _ = lst.insert_at(1, "KH099")
    assert ok and lst.head.ma_khach == "KH099"

    # Hủy cuối -> cập nhật tail
    ok, _ = lst.remove_at(len(lst))
    assert ok and lst.tail.ma_khach == "KH105"

    # Hủy đầu -> cập nhật head
    ok, _ = lst.remove_at(1)
    assert ok and lst.head.ma_khach == "KH101"

    # Xóa sạch danh sách -> head và tail đều None
    while len(lst) > 0:
        ok, _ = lst.remove_at(1)
        assert ok
    assert lst.head is None and lst.tail is None

    # Danh sách rỗng chèn vào vị trí 1 -> head và tail đều là node mới
    ok, _ = lst.insert_at(1, "KH200")
    assert ok and lst.head is lst.tail and lst.head.ma_khach == "KH200"

    # Hủy phần tử duy nhất -> head và tail về None
    ok, _ = lst.remove_at(1)
    assert ok and lst.head is None and lst.tail is None
    print("[PASS] Mục 2: Bẫy 1 & Bẫy 2 (đầu, cuối, head/tail, rỗng)")


def muc_3_bay_3_trang_cuoi():
    """Mục 3: Bẫy 3 — Trang bắt đầu ở n - 1 chỉ có 2 khách."""
    lst = make_list()  # n = 5, n - 1 = 4 -> KH104, KH105
    ok, msg, lines = lst.page(4, 3)
    assert ok and msg == ""
    assert lines == ["4. KH104", "5. KH105"], f"Nhận được: {lines}"
    print("[PASS] Mục 3: Bẫy 3 (trang cuối 2 khách)")


def muc_4_bay_4_vi_tri_sai():
    """Mục 4: Bẫy 4 — Vị trí 0, lớn hơn giới hạn, không phải số nguyên."""
    lst = make_list()  # n = 5

    ok, msg, _ = lst.page(0, 3)
    assert not ok and "1..5" in msg

    ok, msg, _ = lst.page(6, 3)
    assert not ok and "1..5" in msg

    ok, msg = lst.insert_at(0, "KH300")
    assert not ok and "1..6" in msg

    ok, msg = lst.insert_at(7, "KH300")
    assert not ok and "1..6" in msg

    ok, msg = lst.remove_at(0)
    assert not ok and "1..5" in msg

    ok, msg = lst.remove_at(6)
    assert not ok and "1..5" in msg
    print("[PASS] Mục 4: Bẫy 4 (vị trí sai & giới hạn)")


def muc_5_bay_5_nhap_sai():
    """Mục 5: Bẫy 5 — Mã sai dạng, mã trùng (kiểm tra mã trước vị trí), danh sách trống khi hủy."""
    lst = make_list()

    # Mã sai dạng
    ok, msg, _ = lst.append("ABC")
    assert not ok

    # Mã trùng
    ok, msg, _ = lst.append("kh101")
    assert not ok

    # Kiểm tra mã trước vị trí khi chèn ưu tiên: mã sai trước vị trí sai
    ok, msg = lst.insert_at(999, "SAI_MA")
    assert not ok and "hợp lệ" in msg.lower()

    # Danh sách trống khi hủy
    empty_lst = make_list()
    while len(empty_lst) > 0:
        empty_lst.remove_at(1)
    ok, msg = empty_lst.remove_at(1)
    assert not ok and "trống" in msg.lower()
    print("[PASS] Mục 5: Bẫy 5 (mã sai, mã trùng kiểm tra trước vị trí, hủy khi rỗng)")


def muc_6_chay_main_cli():
    """Mục 6: Tự chạy main.py với chuỗi lựa chọn gồm cả dữ liệu hợp lệ và dữ liệu sai."""
    script_inputs = "\n".join([
        "1", "1",          # Xem toàn bộ (5 khách)
        "1", "2", "4",     # Trang cuối từ vị trí 4 -> 2 khách
        "1", "x",          # Menu phụ sai -> Lựa chọn không hợp lệ.
        "2", "kh106",      # Thêm cuối -> Đã nhận cọc của KH106, vị trí 6.
        "2", "kh106",      # Trùng mã
        "3", "KH001", "1", # Chèn ưu tiên đầu
        "4", "7",          # Hủy cuối mới (7)
        "9",               # Menu chính sai -> Lựa chọn không hợp lệ.
        "5",               # Thoát
    ]) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=script_inputs,
        text=True,
        capture_output=True,
        timeout=10,
    )
    assert proc.returncode == 0, f"main.py lỗi: {proc.stderr}"
    out = proc.stdout

    expected_snippets = [
        "===== CELLPHONES - ĐẶT CỌC TRƯỚC =====",
        "KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None",
        "Tổng: 5 khách",
        "4. KH104",
        "5. KH105",
        "Lựa chọn không hợp lệ.",
        "Đã nhận cọc của KH106, vị trí 6.",
        "[menu chính]",
    ]
    for snippet in expected_snippets:
        assert snippet in out, f"Thiếu chuỗi kỳ vọng: {snippet!r}"

    print("[PASS] Mục 6: Chạy tự động main.py & kiểm tra output")


def main():
    muc_1_danh_sach_mau()
    muc_2_bay_1_va_2_dau_cuoi()
    muc_3_bay_3_trang_cuoi()
    muc_4_bay_4_vi_tri_sai()
    muc_5_bay_5_nhap_sai()
    muc_6_chay_main_cli()
    print("ALL 6 CHECKS PASSED!")


if __name__ == "__main__":
    main()
