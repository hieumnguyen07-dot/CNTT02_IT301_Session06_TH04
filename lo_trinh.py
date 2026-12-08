"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    return SAMPLE[:]


def check_name(name):
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    n = len(route)
    max_pos = n + 1
    if pos < 1 or pos > max_pos:
        raise ValueError(f"Vị trí phải từ 1 đến {max_pos}")

    clean_name = check_name(name)
    target_idx = pos - 1
    route.append(None)
    shifts = 0
    for idx in range(n - 1, target_idx - 1, -1):
        route[idx + 1] = route[idx]
        shifts += 1

    route[target_idx] = clean_name
    return shifts


def remove_stop(route, pos):
    n = len(route)
    if n == 0 or pos < 1 or pos > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    target_idx = pos - 1
    removed_name = route[target_idx]

    shifts = 0
    for idx in range(target_idx + 1, n):
        route[idx - 1] = route[idx]
        shifts += 1

    route.pop()
    return removed_name, shifts


def reverse_range(route, i, j):
    left = i
    right = j
    swaps = 0
    while left < right:
        temp = route[left]
        route[left] = route[right]
        route[right] = temp
        left += 1
        right -= 1
        swaps += 1
    return swaps


def reverse_route(route):
    n = len(route)
    if n <= 1:
        return 0
    return reverse_range(route, 0, n - 1)


def rotate_route(route, k):
    n = len(route)
    if k < 1 or k > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    if n <= 1 or k == 1:
        return 0

    swaps = 0
    swaps += reverse_range(route, 0, k - 2)
    swaps += reverse_range(route, k - 1, n - 1)
    swaps += reverse_range(route, 0, n - 1)
    return swaps
