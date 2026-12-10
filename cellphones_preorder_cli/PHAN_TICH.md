# PHÂN TÍCH VÀ THIẾT KẾ — CELLPHONES PRE-ORDER CLI

## 1. Phân tích bài toán & Input / Output từng chức năng

Hệ thống quản lý danh sách khách đặt cọc trước điện thoại sử dụng **danh sách liên kết đơn có `head` và `tail`** (1-based indexing cho vị trí thao tác từ phía người dùng; không dùng `list` Python để lưu trữ bên trong `PreorderList`).

### Danh sách chức năng & Input / Output

1. **Khởi tạo danh sách mẫu (`make_list()`)**
   - **Input:** Không có.
   - **Output (trường hợp thường):** Trả về `PreorderList` chứa 5 khách từ `KH101` đến `KH105` (`head` trỏ tới `KH101`, `tail` trỏ tới `KH105`).

2. **Chức năng 1 — Xem danh sách (Menu phụ: `1. Toàn bộ  2. Một trang 3 khách`)**
   - **Xem toàn bộ (lựa chọn `1`):**
     - **Input:** Chọn `1` ở menu phụ.
     - **Output (thường):** In chuỗi `to_text(lst)` và dòng `Tổng: <n> khách` (ví dụ `Tổng: 5 khách`).
     - **Output (danh sách rỗng):** In `Danh sách trống.` và `Tổng: 0 khách`.
   - **Xem một trang 3 khách (lựa chọn `2`):**
     - **Input:** Chọn `2` ở menu phụ, nhập `Từ vị trí` (1-based).
     - **Output (thường):** In tối đa 3 dòng theo định dạng `<vt>. <ma_khach>` (ví dụ `4. KH104`, `5. KH105`).
     - **Bẫy 3 — Trang cuối:** Bắt đầu tại vị trí `n - 1` (ví dụ `n = 5`, bắt đầu `4`) chỉ in 2 dòng (`4. KH104`, `5. KH105`), không lỗi thiếu phần tử.
     - **Bẫy 4 — Vị trí sai:** Vị trí `<= 0`, `> n`, hoặc không phải số nguyên -> báo lỗi rõ ràng kèm giới hạn theo số khách hiện tại `n` (hoặc thông báo danh sách trống nếu `n == 0`), quay lại menu.

3. **Chức năng 2 — Khách đặt cọc (Thêm cuối)**
   - **Input:** Mã khách hàng (người dùng có thể nhập chữ thường như `kh106`, chuẩn hóa hoa nếu cần hoặc kiểm tra định dạng `KH` + chữ số).
   - **Output (thường):** Thêm vào cuối (`tail`), in `Đã nhận cọc của <MA>, vị trí <vị_trí_mới>.`.
   - **Bẫy 2 — Danh sách rỗng:** Node mới trở thành cả `head` lẫn `tail` (vị trí `1`).
   - **Bẫy 5 — Nhập sai:** Mã sai định dạng hoặc mã đã tồn tại trong danh sách -> báo lỗi, không thêm node, không dừng chương trình.

4. **Chức năng 3 — Chèn khách ưu tiên (`1` đến `n + 1`)**
   - **Input:** Mã khách ưu tiên và vị trí chèn `pos` (`1 <= pos <= n + 1`).
   - **Output (thường):** Chèn node mới vào đúng vị trí `pos`, in `Đã chèn khách ưu tiên <MA> vào vị trí <pos>.`.
   - **Bẫy 1 — Chèn cuối (`pos == n + 1`):** Cập nhật `tail` trỏ tới node mới.
   - **Bẫy 2 — Chèn đầu (`pos == 1`):** Cập nhật `head` trỏ tới node mới (nếu danh sách rỗng thì `head = tail = node_moi`).
   - **Bẫy 4 — Vị trí sai:** `pos < 1` hoặc `pos > n + 1` hoặc không phải số nguyên -> báo lỗi kèm phạm vi hợp lệ `1..n+1` (hoặc `1..1` khi rỗng), không đổi danh sách.
   - **Bẫy 5 — Nhập sai:** **Kiểm tra mã trước vị trí** (mã sai định dạng hoặc đã có -> báo lỗi ngay, không chèn).

5. **Chức năng 4 — Hủy suất theo vị trí (`1` đến `n`)**
   - **Input:** Vị trí cần hủy `pos` (`1 <= pos <= n`).
   - **Output (thường):** Xóa node tại vị trí `pos`, in `Đã hủy suất ở vị trí <pos> (<MA>).`.
   - **Bẫy 1 — Hủy cuối (`pos == n`):** Node trước đó trở thành `tail`, `tail.next = None`.
   - **Bẫy 2 — Hủy đầu (`pos == 1`):** `head = head.next`; nếu xóa hết phần tử cuối cùng thì `head = None` và `tail = None`.
   - **Bẫy 4 — Vị trí sai:** `pos < 1` hoặc `pos > n` hoặc không phải số nguyên -> báo lỗi kèm phạm vi hợp lệ `1..n`.
   - **Bẫy 5 — Danh sách trống:** Khi `n == 0` -> báo danh sách trống, không thực hiện hủy.

6. **Chức năng 5 — Thoát**
   - **Input:** Chọn `5` ở menu chính.
   - **Output:** In thông báo kết thúc và thoát vòng lặp CLI an toàn.

---

### Luồng chương trình (Mã giả)

```text
Khởi tạo lst = make_list()
Vòng lặp vô hạn:
    In menu chính (1..5)
    Đọc lựa chọn menu_chinh
    Nếu menu_chinh == "1":
        In menu phụ (1. Toàn bộ, 2. Một trang 3 khách)
        Đọc lua_chon_xem
        Nếu lua_chon_xem == "1":
            In to_text(lst) và "Tổng: " + len(lst) + " khách"
        Ngược lại nếu lua_chon_xem == "2":
            Đọc vi_tri_str
            Kiểm tra số nguyên và 1 <= vi_tri <= len(lst)
            Nếu hợp lệ: in tối đa 3 dòng từ vi_tri
            Ngược lại: in thông báo lỗi + giới hạn hiện tại
        Ngược lại:
            In "Lựa chọn không hợp lệ."
    Ngược lại nếu menu_chinh == "2":
        Đọc ma_kh
        Kiểm tra định dạng mã & trùng mã trước
        Nếu hợp lệ: append(ma_kh) -> in xác nhận kèm vị trí
    Ngược lại nếu menu_chinh == "3":
        Đọc ma_kh
        Kiểm tra định dạng mã & trùng mã trước
        Đọc vi_tri_str
        Kiểm tra số nguyên và 1 <= vi_tri <= len(lst) + 1
        Nếu hợp lệ: insert_at(vi_tri, ma_kh) -> in xác nhận
    Ngược lại nếu menu_chinh == "4":
        Nếu len(lst) == 0:
            In thông báo danh sách trống
        Ngược lại:
            Đọc vi_tri_str
            Kiểm tra số nguyên và 1 <= vi_tri <= len(lst)
            Nếu hợp lệ: remove_at(vi_tri) -> in xác nhận kèm mã bị hủy
    Ngược lại nếu menu_chinh == "5":
        In lời chào kết thúc và break
    Ngược lại:
        In "Lựa chọn không hợp lệ."
```

---

## 2. Sơ đồ con trỏ (`head`, `tail`, `next`)

### A. Chèn vào vị trí 1 (Đầu danh sách)
Giả sử danh sách ban đầu: `head -> [KH101] -> [KH102] -> None`, `tail -> [KH102]`. Chèn `[VIP1]` tại vị trí `1`:

```text
Trước:
head ──► [KH101] ──► [KH102] ──► None
                        ▲
                       tail

Sau (chèn VIP1 ở vị trí 1):
head ──► [VIP1] ──► [KH101] ──► [KH102] ──► None
                                    ▲
                                   tail
```
- **Node đổi `next`:** `VIP1.next = KH101` (`head` cũ). `KH101.next` và `KH102.next` giữ nguyên.
- **Khi nào đổi `head`:** Luôn đổi `head = VIP1` khi chèn vào vị trí `1` (nếu rỗng ban đầu thì `head = tail = VIP1`).
- **Khi nào đổi `tail`:** Chỉ đổi `tail = VIP1` nếu danh sách ban đầu rỗng (`head is None`).

---

### B. Chèn vào vị trí giữa (Ví dụ vị trí `k = 2`, giữa `KH101` và `KH102`)
```text
Trước:
head ──► [KH101] ──► [KH102] ──► [KH103] ──► None
                                     ▲
                                    tail

Bước 1 & 2 (tạo VIP2, nối VIP2.next = KH102, rồi KH101.next = VIP2):
head ──► [KH101] ──► [VIP2] ──► [KH102] ──► [KH103] ──► None
                                                  ▲
                                                 tail
```
- **Node đổi `next`:** `VIP2.next = prev.next` (`KH102`), sau đó `prev.next = VIP2` (`KH101.next = VIP2`).
- **Khi nào đổi `head`:** Không đổi.
- **Khi nào đổi `tail`:** Không đổi.

---

### C. Chèn vào vị trí cuối (`n + 1`, ví dụ vị trí `4` sau `KH103`)
```text
Trước:
head ──► [KH101] ──► [KH102] ──► [KH103] ──► None
                                     ▲
                                    tail

Sau (chèn VIP3 ở vị trí n + 1):
head ──► [KH101] ──► [KH102] ──► [KH103] ──► [VIP3] ──► None
                                                 ▲
                                                tail
```
- **Node đổi `next`:** `tail.next = VIP3` (`KH103.next = VIP3`), `VIP3.next = None`.
- **Khi nào đổi `head`:** Chỉ khi danh sách rỗng ban đầu.
- **Khi nào đổi `tail`:** Luôn cập nhật `tail = VIP3`.

---

### D. Hủy ở vị trí cuối (`n`, ví dụ hủy `KH103` khi `tail` đang trỏ `KH103`)
```text
Trước:
head ──► [KH101] ──► [KH102] ──► [KH103] ──► None
                                     ▲
                                    tail

Sau (hủy vị trí cuối):
head ──► [KH101] ──► [KH102] ──► None
                        ▲
                       tail
```
- **Node đổi `next`:** Node đứng ngay trước `tail` (`KH102`) đổi `prev.next = None` (ngắt liên kết tới `KH103`).
- **Khi nào đổi `head`:** Chỉ khi danh sách chỉ có đúng 1 phần tử (`head == tail`), khi đó `head = None` và `tail = None`.
- **Khi nào đổi `tail`:** Luôn cập nhật `tail = prev` (node liền trước node cuối).

---

## 3. Số bước duyệt & Độ phức tạp thuật toán (Big-O)

Với danh sách liên kết đơn có `n` phần tử và thao tác ở vị trí `k` (1-based):

- **Số node phải đi qua khi chèn tại vị trí `k`:**
  - `k = 1`: `0` bước duyệt (nối trực tiếp vào `head`).
  - `k = n + 1` (nhờ có `tail`): `0` bước duyệt (nối trực tiếp `tail.next`).
  - `1 < k <= n`: đi qua `k - 1` node để tới node ngay trước vị trí `k` (trường hợp xấu nhất `O(n)`).
- **Số node phải đi qua khi hủy tại vị trí `k`:**
  - `k = 1`: `0` bước duyệt (`head = head.next`).
  - `1 < k <= n`: đi qua `k - 1` node để tới node đứng trước vị trí `k` (với danh sách liên kết đơn không có `prev`, hủy cuối `k = n` vẫn phải duyệt `n - 1` bước để tìm node trước `tail` rồi cập nhật `tail`).

### Bảng so sánh độ phức tạp

| Thao tác | Danh sách liên kết đơn (`head`, `tail`) | Python `list` (mảng động) |
| :--- | :---: | :---: |
| `get(k)` (truy cập vị trí thứ `k`) | $O(n)$ (xấu nhất), $O(k)$ | $O(1)$ |
| `insert_at(k, val)` | $O(1)$ nếu đầu (`k=1`) hoặc cuối (`k=n+1`); $O(n)$ tổng quát | $O(1)$ nếu cuối (`append`); $O(n)$ nếu đầu/giữa |
| `remove_at(k)` | $O(1)$ nếu đầu (`k=1`); $O(n)$ nếu giữa/cuối | $O(1)$ nếu cuối (`pop()`); $O(n)$ nếu đầu/giữa |
| `page(start, size=3)` | $O(n)$ (duyệt tới `start` rồi lấy tối đa 3 node) | $O(1)$ slice (nếu chỉ tính cắt) / $O(n)$ nếu duyệt |

### So sánh chèn ở vị trí 1: Linked List vs Python `list`
- **Danh sách liên kết đơn (có `head`):** Chỉ cấp phát 1 `Node` mới, gán `new_node.next = self.head` và `self.head = new_node`. Tốn **$O(1)$ thời gian**, **không phải dịch chuyển** các phần tử phía sau.
- **Python `list` (`lst.insert(0, item)`):** Phải **dịch chuyển toàn bộ `n` phần tử hiện có sang phải 1 ô nhớ** để nhường chỗ ở chỉ số `0` (và có thể cấp phát lại vùng nhớ mảng nếu vượt capacity). Tốn **$O(n)$ thời gian** dịch chuyển phần tử.
