"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    gio = text.strip()
    hop_le = len(gio) == 5 and gio[2] == ":" and gio[:2].isdigit() and gio[3:].isdigit()
    if not hop_le:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hour = int(gio[:2])
    minute = int(gio[3:])
    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return gio


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for show in shows:
        if show[0].upper() == code:
            return show
    raise ValueError(f"Không có suất {code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = code.strip().upper()
    # Mã suất phải có và chưa tồn tại, so sánh không phân biệt hoa thường.
    for show in shows:
        if show[0].upper() == code:
            raise ValueError(f"Mã suất trống hoặc đã có: {code}")
    if code == "":
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")

    film = film.strip()
    if film == "":
        raise ValueError("Tên phim không được để trống")

    gio = check_time(time_text)

    seats_text = seats_text.strip()
    if not seats_text.isdigit():
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    seats = int(seats_text)
    if not 0 <= seats <= 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([code, film, gio, seats])
    return code


def _dung_truoc(a, b, mode):
    """Suất a đứng trước suất b không theo cách xếp mode (điểm cùng khóa: mã nhỏ trước)."""
    if mode == "gio":
        if a[2] != b[2]:
            return a[2] < b[2]
    else:
        if a[3] != b[3]:
            return a[3] > b[3]
    return a[0].upper() < b[0].upper()


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Chế độ sắp xếp không hợp lệ")

    ket_qua = [show[:] for show in shows]   # bản chép, không sửa lịch gốc
    n = len(ket_qua)
    luot = 0
    for i in range(n - 1):
        luot += 1
        da_doi = False
        for j in range(n - 1 - i):
            if _dung_truoc(ket_qua[j + 1], ket_qua[j], mode):
                ket_qua[j], ket_qua[j + 1] = ket_qua[j + 1], ket_qua[j]
                da_doi = True
        if not da_doi:
            break                     # lượt không đổi chỗ nào: đã xếp xong
    return ket_qua, luot


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    qty_text = qty_text.strip()
    if not qty_text.isdigit():
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_text)
    if not 1 <= qty <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    show = find_show(shows, code)
    if show[3] < qty:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
