SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số.
    Sai báo ValueError"""
    code = text.strip().upper()
    if len(code) != 5:
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    prefix = code[:2]
    suffix = code[2:]
    # Kiểm tra đúng 2 chữ cái tiếng Anh (A-Z) và 3 chữ số (0-9)
    if not (prefix.isascii() and prefix.isalpha() and suffix.isascii() and suffix.isdigit()):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError("Số hành khách phải là số nguyên dương")."""
    raw = text.strip()
    if not (raw and raw.isascii() and raw.isdigit()):
        raise ValueError("Số hành khách phải là số nguyên dương")
    count = int(raw)
    if count <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return count


def first_k(passengers, k):
    """List k hành khách đầu (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k <= 0:
        return []
    return passengers[:k]


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k <= 0:
        return []
    if k >= len(passengers):
        return passengers[:]
    return passengers[-k:]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối. Trả về (hành khách hoặc None, số lần so sánh mã)."""
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == code:
            return passenger, comparisons
    return None, comparisons


def find_early_stop(passengers, code):
    """Tìm từ đầu, dựa vào danh sách đã xếp: gặp mã lớn hơn code thì dừng ngay vì phía sau không thể có.
    Trả về (hành khách hoặc None, số lần so sánh mã; mỗi phần tử xét là một lần)."""
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == code:
            return passenger, comparisons
        # Danh sách đã xếp tăng dần nên gặp mã lớn hơn là dừng ngay
        if passenger[0] > code:
            return None, comparisons
    return None, comparisons


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã; trả về vị trí (đếm từ 1).
    Lỗi (danh sách giữ nguyên): thông báo của normalize_code, "Mã đặt chỗ <MÃ> đã check-in",
    "Họ tên không được để trống", "Hành lý phải là số nguyên từ 0 đến 40 kg"."""
    code = normalize_code(code_text)

    existing, _ = find_early_stop(passengers, code)
    if existing is not None:
        raise ValueError(f"Mã đặt chỗ {code} đã check-in")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Họ tên không được để trống")

    raw_kg = kg_text.strip()
    if not (raw_kg and raw_kg.isascii() and raw_kg.isdigit()):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    baggage_kg = int(raw_kg)
    if baggage_kg < 0 or baggage_kg > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    # Tìm vị trí đầu tiên có mã lớn hơn để chèn giữ thứ tự tăng dần
    insert_index = 0
    while insert_index < len(passengers) and passengers[insert_index][0] < code:
        insert_index += 1

    passengers.insert(insert_index, [code, clean_name, baggage_kg])
    return insert_index + 1


def baggage_stats(passengers):
    """Trả về (tổng kg hành lý, số hành khách có hành lý vượt BAGGAGE_LIMIT kg). Bộ nhớ phụ O(1): không tạo list phụ."""
    total_kg = 0
    over_limit_count = 0
    for passenger in passengers:
        kg = passenger[2]
        total_kg += kg
        if kg > BAGGAGE_LIMIT:
            over_limit_count += 1
    return total_kg, over_limit_count
