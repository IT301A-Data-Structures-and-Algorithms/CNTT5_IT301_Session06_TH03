"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]

# Trạng thái của một đơn
STATUS_NEW = "MOI"
STATUS_CANCELLED = "HUY"


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def normalize_code(text):
    # " pc1005 " -> "PC1005"
    return str(text).strip().upper()


def is_valid_code(code):
    # Mã hợp lệ: đúng 6 ký tự, "PC" + 4 chữ số 0-9 (isascii để loại chữ số Unicode như "١")
    digits = code[2:]
    return len(code) == 6 and code.startswith("PC") and digits.isascii() and digits.isdigit()


def parse_amount(text):
    # Số tiền: số nguyên dương, chỉ gồm chữ số 0-9; sai dạng hoặc bằng 0 trả về None
    text = str(text).strip()
    if text == "" or not text.isascii() or not text.isdigit():
        return None
    amount = int(text)
    if amount <= 0:
        return None
    return amount


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    code = normalize_code(code)
    # Kiểm tra mã trước, rồi mới tới số tiền; lỗi thì danh sách giữ nguyên
    if not is_valid_code(code):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    amount = parse_amount(amount_text)
    if amount is None:
        raise ValueError("Số tiền phải là số nguyên dương")
    new_order = [code, STATUS_NEW, amount]
    orders.append(new_order)  # thêm vào cuối: O(1), không dịch phần tử nào
    return new_order


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    code = normalize_code(code)
    cancelled_count = 0
    # Một lượt: đổi trạng thái tại chỗ, không xóa phần tử nào
    for order in orders:
        if order[0] == code and order[1] == STATUS_NEW:
            order[1] = STATUS_CANCELLED
            cancelled_count += 1
    if cancelled_count == 0:
        # Mã không có, hoặc mọi đơn mã đó đã hủy rồi
        raise ValueError(f"Không có đơn {code} đang chờ")
    return cancelled_count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    write_index = 0   # vị trí sẽ đặt đơn "MOI" tiếp theo
    assign_count = 0  # số lần gán orders[...] = ...
    for read_index in range(len(orders)):
        if orders[read_index][1] == STATUS_NEW:
            # Đơn còn hiệu lực: đưa về vị trí write_index (đổi chỗ để đơn "HUY" bị đẩy ra sau)
            if read_index != write_index:
                orders[write_index], orders[read_index] = orders[read_index], orders[write_index]
                assign_count += 2
            write_index += 1
    # write_index lúc này = số đơn "MOI" = độ dài phần đầu đã dồn
    return write_index, assign_count


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    kept_count, _ = compact(orders)
    removed_count = len(orders) - kept_count
    # Cắt đuôi MỘT lần: phần bị xóa nằm ở cuối nên không phải dịch phần tử nào
    del orders[kept_count:]
    return removed_count


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    total = len(orders)
    if total < 2:
        # Rỗng hoặc một đơn: không có gì để gộp
        return 0
    write_index = 1  # orders[0] luôn được giữ; orders[write_index - 1] là đơn giữ lại gần nhất
    for read_index in range(1, total):
        # Chỉ so với đơn giữ lại ngay trước nó -> chỉ gộp đơn LIỀN NHAU (A, B, A giữ nguyên)
        if orders[read_index][0] != orders[write_index - 1][0]:
            if read_index != write_index:
                orders[write_index] = orders[read_index]
            write_index += 1
    del orders[write_index:]  # cắt đuôi một lần
    return total - write_index


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left_index = 0
    right_index = len(orders) - 1
    # Rỗng (right = -1) hoặc một đơn (left = right = 0): vòng lặp không chạy, danh sách giữ nguyên
    while left_index < right_index:
        orders[left_index], orders[right_index] = orders[right_index], orders[left_index]
        left_index += 1
        right_index -= 1
