"""Sinh mã xác thực theo bộ đếm cho thiết bị thanh toán MoMo tại cửa hàng (mô hình đơn giản hóa)."""

MIN_MOD = 1
MAX_MOD = 1_000_000


def _normalize_mod(seed, mod):
    """Chuẩn hóa cơ số theo mod khi mod >= 1."""
    if mod == 1:
        return 0
    return seed % mod


def otp_value_v1(seed, counter, mod):
    """Giải pháp 1: Lũy thừa nhị phân đệ quy có lấy dư ở từng bước.

    Ý tưởng: Chia đôi số mũ counter mỗi lần gọi đệ quy; kết hợp kết quả nhánh con
    và nhân thêm cơ số nếu counter lẻ, luôn lấy dư theo mod để số trung gian nhỏ.
    Độ phức tạp thời gian: O(log(counter)).
    Độ phức tạp không gian (call stack): O(log(counter)).
    """
    if counter < 0:
        raise ValueError("Bộ đếm không hợp lệ.")
    if mod < MIN_MOD or mod > MAX_MOD:
        raise ValueError("Cấu hình thiết bị không hợp lệ.")
    if mod == 1:
        return 0
    if counter == 0:
        return 1

    base = seed % mod
    half = otp_value_v1(base, counter // 2, mod)
    squared = (half * half) % mod

    if counter % 2 == 1:
        return (squared * base) % mod
    return squared


def otp_value_v2(seed, counter, mod):
    """Giải pháp 2: Lũy thừa nhị phân lặp có lấy dư ở từng bước.

    Ý tưởng: Duyệt từng bit của counter từ thấp đến cao; nhân tích lũy result
    với base khi bit hiện tại bằng 1, đồng thời bình phương base qua mỗi vòng lặp,
    mọi phép nhân đều lấy dư theo mod.
    Độ phức tạp thời gian: O(log(counter)).
    Độ phức tạp không gian phụ: O(1).
    """
    if counter < 0:
        raise ValueError("Bộ đếm không hợp lệ.")
    if mod < MIN_MOD or mod > MAX_MOD:
        raise ValueError("Cấu hình thiết bị không hợp lệ.")
    if mod == 1:
        return 0

    result = 1
    base = seed % mod
    current_counter = counter

    while current_counter > 0:
        if current_counter % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        current_counter //= 2

    return result


def otp_message(seed, counter, mod):
    """Mã hiển thị 6 chữ số trên thiết bị, dùng giải pháp đã chọn."""
    if counter < 0:
        return "Bộ đếm không hợp lệ."
    if mod < MIN_MOD or mod > MAX_MOD:
        return "Cấu hình thiết bị không hợp lệ."

    value = otp_value_v2(seed, counter, mod)
    return f"Mã xác thực lần {counter}: {value:06d}"


if __name__ == "__main__":
    print(otp_message(7, 3, 1000000))
    print(otp_message(123457, 10, 999983))
    print(otp_message(123457, 0, 999983))
    print(otp_message(5, 4, 1))
    print(otp_message(123457, -1, 999983))
    print(otp_message(123457, 5000, 999983))
    print(otp_message(123457, 1000000000, 999983))