"""Tra cứu mã sản phẩm trong kho trang sức PNJ: danh sách luôn xếp theo mã, tra và thêm bằng tìm kiếm nhị phân tự viết."""

def make_stock():
    """Có sẵn. Dữ liệu mẫu: list các cặp (mã sản phẩm, tên) đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]

def check_code(code):
    """Mã dạng PNJ và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    code = code.strip().upper()
    if len(code) == 7 and code.startswith("PNJ") and code[3:].isdigit():
        return code
    raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")

def find_item(items, code):
    """Tìm kiếm nhị phân theo mã trên items đã xếp; trả (vị trí hoặc None, số lần xét items[mid])."""
    lo, hi = 0, len(items) - 1
    count = 0
    while lo <= hi:
        count += 1
        mid = (lo + hi) // 2
        mid_code = items[mid][0]
        if mid_code == code:
            return mid, count
        elif mid_code < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return None, count

def insert_position(items, code):
    """Vị trí đầu tiên i có items[i][0] >= code."""
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid][0] < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return lo

def add_item(items, code, name):
    """Thêm sản phẩm vào đúng chỗ để items vẫn xếp theo mã; trả (mã chuẩn hóa, vị trí đã chèn)."""
    code = check_code(code)
    name = name.strip()
    if not (1 <= len(name) <= 30):
        raise ValueError("Tên sản phẩm phải có từ 1 đến 30 ký tự")
    
    pos, _ = find_item(items, code)
    if pos is not None:
        raise ValueError(f"Mã sản phẩm đã có: {code}")
    
    idx = insert_position(items, code)
    items.insert(idx, (code, name))
    return code, idx