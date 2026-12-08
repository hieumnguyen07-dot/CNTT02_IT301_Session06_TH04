# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

Giả sử lộ trình hiện tại có $n$ điểm dừng.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| **1. Xem lộ trình** | Không nhập thêm (`str` chọn `1`) | Chuỗi dạng `1. A -> 2. B -> ...` (hoặc thông báo lộ trình rỗng nếu $n = 0$) | Lộ trình rỗng khi mới xóa hết: in thông báo lộ trình rỗng, không lỗi dừng chương trình |
| **2. Chèn điểm dừng** | `pos` (`int` từ $1$ đến $n + 1$), `name` (`str` độ dài $1..40$ sau `strip()`) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` | \- `pos` không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>- `pos` ngoài `[1, n + 1]`: `Lỗi: Vị trí phải từ 1 đến <n + 1>`<br>- `name` rỗng hoặc `> 40` ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| **3. Xóa điểm dừng** | `pos` (`int` từ $1$ đến $n$) | `Đã xóa <tên> (dịch <k> điểm).` | \- Lộ trình rỗng ($n = 0$): `Lỗi: Vị trí phải từ 1 đến 0`<br>- `pos` không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>- `pos` ngoài `[1, n]`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| **4. Sắp lại lộ trình (menu phụ)** | Lựa chọn phụ (`str`: `1` hoặc `2`); nếu chọn `2` thì nhập `k` (`int` từ $1$ đến $n$) | \- Chọn `1`: `Đã đảo ngược (<s> lần đổi chỗ).`<br>- Chọn `2`: `Đã xoay (<s> lần đổi chỗ).` | \- Menu phụ sai: `Lựa chọn không hợp lệ.`<br>- `k` không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>- `k` ngoài `[1, n]` hoặc lộ trình rỗng: `Lỗi: Vị trí phải từ 1 đến <n>` |
| **5. Thoát** | `str` chọn `5` | `Chúc tài xế giao hàng thuận lợi!` và thoát vòng lặp | Không có |
| **Menu chính sai** | Chuỗi khác `1..5` (vd: `x`, rỗng, `9`) | Không áp dụng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

---

## 2. Luồng chương trình

1. Khởi tạo `route = make_route()` (5 điểm dừng mẫu).
2. Vào vòng lặp `while True`:
   * Gọi `show_menu()` để hiển thị menu chính.
   * Đọc `choice` từ bàn phím và bỏ khoảng trắng hai đầu.
   * Bọc khối xử lý trong `try ... except ValueError`: nếu có lỗi nghiệp vụ/nhập liệu, in `Lỗi: <thông báo>` và quay lại đầu vòng lặp.
   * Nếu `choice == "1"`: in các điểm dừng đánh số từ $1$ nối với nhau bằng `->`.
   * Nếu `choice == "2"`: đọc `pos` bằng `read_pos(...)`, đọc `name`, gọi `insert_stop(route, pos, name)` rồi in số điểm đã dịch.
   * Nếu `choice == "3"`: đọc `pos` bằng `read_pos(...)`, gọi `remove_stop(route, pos)` rồi in số điểm đã dịch.
   * Nếu `choice == "4"`: hiển thị menu phụ (`1` đảo ngược, `2` bắt đầu từ điểm thứ `k`):
     * Nếu `1`: gọi `reverse_route(route)`, in số lần đổi chỗ.
     * Nếu `2`: đọc `k` bằng `read_pos(...)`, gọi `rotate_route(route, k)`, in số lần đổi chỗ.
     * Khác `1`, `2`: in `Lựa chọn không hợp lệ.`.
   * Nếu `choice == "5"`: in lời chào kết thúc và `break`.
   * Khác `1..5`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

---

## 3. Số điểm phải dịch

Gọi $n$ là số phần tử hiện có trong lộ trình trước khi thao tác (với thao tác chèn, vị trí hợp lệ là $1$ đến $n + 1$, vị trí "cuối" là $n + 1$).

| Thao tác | Vị trí 1 | Giữa (vị trí $p$, $1 < p \le n$) | Cuối (vị trí $n + 1$ khi chèn; vị trí $n$ khi xóa) | Big-O |
| --- | --- | --- | --- | --- |
| **Chèn** | $n$ | $n - p + 1$ | $0$ | Thời gian: $O(n)$ — Không gian phụ: $O(1)$ |
| **Xóa** | $n - 1$ (hoặc $0$ nếu $n = 0$) | $n - p$ | $0$ | Thời gian: $O(n)$ — Không gian phụ: $O(1)$ |

* **Chiều dịch chuyển (Bẫy 2)**:
  * Khi **chèn** ở chỉ số `target = pos - 1`: thêm một phần tử giữ chỗ ở cuối, sau đó duyệt chỉ số giảm dần từ cuối về `target + 1` (`route[idx] = route[idx - 1]`). Duyệt từ phải sang trái giúp mỗi phần tử được đọc trước khi bị ghi đè.
  * Khi **xóa** ở chỉ số `target = pos - 1`: duyệt chỉ số tăng dần từ `target` đến `n - 2` (`route[idx] = route[idx + 1]`), rồi `pop()` phần tử dư ở cuối. Duyệt từ trái sang phải giúp kéo phần tử sau lên trước mà không làm mất dữ liệu chưa kịp chuyển.

---

## 4. Xoay bằng ba lần đảo

Lộ trình ban đầu ($n = 5$, bắt đầu từ điểm thứ $3$ tức chỉ số `2`, nên đoạn đầu là chỉ số `0..1` và đoạn sau là chỉ số `2..4`):

`["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`

| Bước | Thao tác đảo | Lộ trình sau bước | Số lần đổi chỗ |
| --- | --- | --- | --- |
| **Đảo đoạn đầu** | `reverse_range(route, 0, 1)` | `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` | $1$ |
| **Đảo đoạn sau** | `reverse_range(route, 2, 4)` | `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` | $1$ |
| **Đảo cả list** | `reverse_range(route, 0, 4)` | `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` | $2$ |

Tổng số lần đổi chỗ trong ví dụ này: $1 + 1 + 2 = 4$ lần.

### Vì sao ba lần đảo cho đúng kết quả?

Giả sử lộ trình gồm hai khối liên tiếp $A$ (độ dài $a = k - 1$, gồm các điểm trước điểm thứ $k$) và $B$ (độ dài $b = n - k + 1$, gồm từ điểm thứ $k$ đến hết). Ta muốn biến $AB \rightarrow BA$.

Phép đảo ngược ký hiệu là $(\cdot)^{-1}$, với tính chất $(XY)^{-1} = Y^{-1}X^{-1}$ và $(X^{-1})^{-1} = X$:

1. Đảo $A \rightarrow A^{-1}$ và đảo $B \rightarrow B^{-1}$, ta được $A^{-1}B^{-1}$.
2. Đảo toàn bộ $A^{-1}B^{-1}$: $(A^{-1}B^{-1})^{-1} = (B^{-1})^{-1}(A^{-1})^{-1} = BA$.

Thứ tự tương đối bên trong từng khối $A$ và $B$ được đảo một lần rồi đảo lại lần thứ hai nên trở về đúng thứ tự ban đầu, đồng thời hai khối đổi chỗ cho nhau.

* **Số lần đổi chỗ**: Đảo một đoạn có $m$ phần tử tốn $\lfloor m / 2 \rfloor$ lần hoán đổi. Với $a = k - 1$ và $b = n - k + 1$ ($a + b = n$):

  $$
  \text{Số lần đổi chỗ} = \left\lfloor \frac{a}{2} \right\rfloor + \left\lfloor \frac{b}{2} \right\rfloor + \left\lfloor \frac{n}{2} \right\rfloor \approx n
  $$

  (Chính xác luôn $\le n$; với $n = 200.000$ và $k = 100.001$ thì $a = 100.000 \rightarrow 50.000$, $b = 100.000 \rightarrow 50.000$, cả list $\rightarrow 100.000$, nhưng mỗi lần đổi chỗ chỉ hoán đổi cặp phần tử trong 3 lời gọi: $50.000 + 50.000 + 100.000 = 200.000$ thao tác đổi chỗ phần tử, chạy rất nhanh trong $< 0.1\text{s}$).
* **Bộ nhớ phụ**: Ba lần đảo thực hiện **tại chỗ** chỉ dùng thêm vài biến chỉ số nguyên (`left`, `right`, `swaps`), nên bộ nhớ phụ là $O(1)$ — không cấp phát thêm danh sách $O(n)$ phần tử. Ngược lại, cách cắt lát `route[k-1:] + route[:k-1]` tạo ra hai lát cắt và một list mới kích thước $O(n)$, tốn kém bộ nhớ và thời gian cấp phát khi lộ trình có hàng trăm nghìn điểm dừng.
