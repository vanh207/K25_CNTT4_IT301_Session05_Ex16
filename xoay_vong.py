"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""
import sys


def rotate_v1(drivers, k):
    """Giải pháp 1: pop(0) + append.
    Thời gian O(k*n) khi k gần n do dịch các phần tử trong list.
    Không sửa danh sách gốc.
    """
    size = len(drivers)
    if size == 0:
        return []
    result = list(drivers)
    shift = k % size
    for _ in range(shift):
        result.append(result.pop(0))
    return result

def rotate_v2(drivers, k):
    """Giải pháp 2: xoay bằng hai lát cắt.
    Thời gian O(n), bộ nhớ phụ O(n); không sửa danh sách gốc.
    """
    size = len(drivers)
    if size == 0:
        return []
    shift = k % size
    if shift == 0:
        return list(drivers)
    return drivers[shift:] + drivers[:shift]

def next_round_message(drivers, k):
    """Thông báo theo rotate_v2, tối ưu cho dữ liệu lớn."""
    if not drivers:
        return "Chưa có tài xế nào trong hàng."
    rotated = rotate_v2(drivers, k)
    first = rotated[0]
    following = ", ".join(rotated[1:3])
    return f"Sau {k} lượt, tài xế ưu tiên: {first}, tiếp theo: {following}"


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
    print(rotate_v1(drivers,2))    
