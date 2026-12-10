"""Module nghiệp vụ đặt cọc trước điện thoại của CellphoneS (Danh sách liên kết đơn)."""

import re

_MA_KHACH_PATTERN = re.compile(r"^KH\d+$")


class Node:
    """Nút trong danh sách liên kết đơn."""

    def __init__(self, ma_khach: str):
        self.ma_khach = ma_khach
        self.next = None


def to_text(lst) -> str:
    """Chuyển danh sách liên kết thành chuỗi hiển thị."""
    parts = []
    cur = lst.head
    while cur is not None:
        parts.append(cur.ma_khach)
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)


class PreorderList:
    """Danh sách liên kết đơn quản lý khách đặt cọc với head và tail (không dùng list Python)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._count = 0

    def __len__(self) -> int:
        return self._count

    def is_empty(self) -> bool:
        """Kiểm tra danh sách có rỗng hay không."""
        return self.head is None

    def normalize_code(self, ma_khach: str) -> str:
        """Chuẩn hóa mã khách hàng (loại bỏ khoảng trắng đầu/cuối, viết hoa)."""
        if not isinstance(ma_khach, str):
            return ""
        return ma_khach.strip().upper()

    def is_valid_code(self, ma_khach: str) -> bool:
        """Kiểm tra định dạng mã khách hợp lệ (dạng KH theo sau là các chữ số, ví dụ KH101)."""
        chuan_hoa = self.normalize_code(ma_khach)
        return bool(_MA_KHACH_PATTERN.match(chuan_hoa))

    def contains(self, ma_khach: str) -> bool:
        """Kiểm tra mã khách đã tồn tại trong danh sách chưa."""
        chuan_hoa = self.normalize_code(ma_khach)
        cur = self.head
        while cur is not None:
            if cur.ma_khach == chuan_hoa:
                return True
            cur = cur.next
        return False

    def validate_customer_code(self, ma_khach: str):
        """Kiểm tra hợp lệ và trùng mã khách. Trả về (True, ma_chuan_hoa) hoặc (False, thong_bao)."""
        chuan_hoa = self.normalize_code(ma_khach)
        if not self.is_valid_code(chuan_hoa):
            return False, "Mã khách không hợp lệ (ví dụ hợp lệ: KH101)."
        if self.contains(chuan_hoa):
            return False, f"Mã khách {chuan_hoa} đã tồn tại trong danh sách."
        return True, chuan_hoa

    def get(self, pos: int):
        """Lấy Node tại vị trí 1-based pos (1..n). Trả về None nếu pos ngoài phạm vi."""
        if pos < 1 or pos > self._count:
            return None
        idx = 1
        cur = self.head
        while cur is not None and idx < pos:
            cur = cur.next
            idx += 1
        return cur

    def append(self, ma_khach: str):
        """Thêm khách mới vào cuối danh sách. Trả về (True, thong_bao, vi_tri) hoặc (False, thong_bao, None)."""
        ok, info = self.validate_customer_code(ma_khach)
        if not ok:
            return False, info, None

        new_node = Node(info)
        if self.head is None:
            # Bẫy 2: danh sách rỗng -> node mới vừa là head vừa là tail
            self.head = new_node
            self.tail = new_node
        else:
            # Bẫy 1: cập nhật tail khi thêm cuối
            self.tail.next = new_node
            self.tail = new_node

        self._count += 1
        vi_tri = self._count
        return True, f"Đã nhận cọc của {info}, vị trí {vi_tri}.", vi_tri

    def insert_at(self, pos: int, ma_khach: str):
        """Chèn khách ưu tiên vào vị trí 1-based pos (1..n+1)."""
        ok, info = self.validate_customer_code(ma_khach)
        if not ok:
            return False, info

        max_pos = self._count + 1
        if not isinstance(pos, int) or isinstance(pos, bool) or pos < 1 or pos > max_pos:
            return False, f"Vị trí không hợp lệ (hợp lệ: 1..{max_pos})."

        new_node = Node(info)

        if pos == 1:
            # Bẫy 2: chèn đầu thay đổi head (và tail nếu rỗng)
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
        elif pos == max_pos:
            # Bẫy 1: chèn cuối tại n + 1 cập nhật tail
            self.tail.next = new_node
            self.tail = new_node
        else:
            # Chèn ở vị trí giữa (1 < pos <= n)
            prev = self.get(pos - 1)
            new_node.next = prev.next
            prev.next = new_node

        self._count += 1
        return True, f"Đã chèn khách ưu tiên {info} vào vị trí {pos}."

    def remove_at(self, pos: int):
        """Hủy suất tại vị trí 1-based pos (1..n). Trả về (False, thong_bao) hoặc (True, thong_bao, ma_huy)."""
        if self._count == 0 or self.head is None:
            # Bẫy 5: danh sách trống khi hủy
            return False, "Danh sách đang trống, không thể hủy suất."

        if not isinstance(pos, int) or isinstance(pos, bool) or pos < 1 or pos > self._count:
            return False, f"Vị trí không hợp lệ (hợp lệ: 1..{self._count})."

        if pos == 1:
            # Bẫy 2: hủy ở đầu thay đổi head
            removed = self.head
            self.head = self.head.next
            removed.next = None
            if self.head is None:
                # Danh sách trở nên rỗng
                self.tail = None
            self._count -= 1
            return True, f"Đã hủy suất ở vị trí 1 ({removed.ma_khach})."

        prev = self.get(pos - 1)
        removed = prev.next
        prev.next = removed.next
        removed.next = None

        if removed is self.tail:
            # Bẫy 1: hủy ở cuối cập nhật tail
            self.tail = prev

        self._count -= 1
        return True, f"Đã hủy suất ở vị trí {pos} ({removed.ma_khach})."

    def page(self, start_pos: int, page_size: int = 3):
        """Lấy trang gồm tối đa page_size khách bắt đầu từ vị trí 1-based start_pos."""
        if self._count == 0 or self.head is None:
            return False, "Danh sách đang trống (hiện có 0 khách).", []

        if (
            not isinstance(start_pos, int)
            or isinstance(start_pos, bool)
            or start_pos < 1
            or start_pos > self._count
        ):
            return False, f"Vị trí không hợp lệ (hợp lệ: 1..{self._count}).", []

        # Duyệt từng node bằng con trỏ liên kết (không dùng list Python để lưu trạng thái danh sách)
        idx = 1
        cur = self.head
        while cur is not None and idx < start_pos:
            cur = cur.next
            idx += 1

        lines = []
        current_pos = start_pos
        shown = 0
        while cur is not None and shown < page_size:
            lines.append(f"{current_pos}. {cur.ma_khach}")
            cur = cur.next
            current_pos += 1
            shown += 1

        return True, "", lines


def make_list() -> PreorderList:
    """Tạo danh sách mẫu gồm KH101 đến KH105."""
    lst = PreorderList()
    for code in ("KH101", "KH102", "KH103", "KH104", "KH105"):
        lst.append(code)
    return lst
