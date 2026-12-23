# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

Dữ liệu một suất là list `[mã suất, tên phim, giờ HH:MM, số ghế trống]`. Mã suất không phân biệt hoa thường; giờ là chuỗi `HH:MM`. `sort_shows` trả **list mới** nên lịch gốc không bị đổi thứ tự.

| Chức năng / hàm | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem suất chiếu — `sort_shows(shows, mode)` | `shows`: list các suất; `mode`: `"gio"` hoặc `"ghe"` (menu phụ nhập `1` hoặc `2`) | Trả `(list mới đã xếp, số lượt)`. Mode `"gio"`: giờ tăng dần; mode `"ghe"`: ghế trống giảm dần; cùng khóa thì mã nhỏ hơn đứng trước. Giao diện in từng suất `mã \| giờ \| tên phim \| <số> ghế trống` (0 ghế in `Hết vé`) và `(xếp xong sau <k> lượt)` | `sort_shows` trả `([], 0)` với list rỗng; lịch đã xếp chỉ tốn 1 lượt, lịch lệch một cặp tốn 2 lượt (Bẫy 2); không sửa `shows` (Bẫy 5). Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| `check_time(text)` | `text: str` | Trả giờ đã bỏ khoảng trắng hai đầu, dạng `HH:MM` từ `08:00` đến `23:59` | `07:59`, `24:00`, `9:15`, `09:60`, `09-15`, chữ, rỗng: `ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")` (Bẫy 3) |
| Thêm suất — `add_show(shows, code, film, time_text, seats_text)` | `code`, `film`, `time_text`, `seats_text`: đều là `str` | Chuẩn hóa mã, kiểm tra dữ liệu, thêm `[mã, tên phim, giờ, số ghế]` vào cuối `shows`; trả mã đã chuẩn hóa. Giao diện in `Đã thêm suất <mã>` | Kiểm tra theo thứ tự: mã rỗng hoặc trùng → `Mã suất trống hoặc đã có: <mã>`; tên phim rỗng → `Tên phim không được để trống`; giờ sai → lỗi giờ như trên; ghế không phải số nguyên 0–200 → `Số ghế phải là số nguyên từ 0 đến 200`. Không thêm suất nếu có lỗi |
| Đặt vé — `book(shows, code, qty_text)` | `code`: `str`; `qty_text`: `str` | Kiểm tra số vé 1–10, tìm suất (không phân biệt hoa thường), nếu còn đủ ghế thì trừ ghế; trả số ghế còn lại. Giao diện in `Đặt vé thành công. Còn <số> ghế` | Số vé không phải số nguyên 1–10: `Số vé phải từ 1 đến 10`; mã không có: `Không có suất <mã>`; không đủ ghế: `Suất <mã> chỉ còn <k> ghế`. Lỗi không đổi số ghế (Bẫy 4) |
| `find_show(shows, code)` | `shows`, `code: str` | Trả list suất có mã `code` (so sánh sau khi bỏ khoảng trắng và viết hoa) | Không tìm thấy: `ValueError("Không có suất <mã>")` |
| Thoát — lựa chọn `4` | Lựa chọn menu `"4"` | In `Tạm biệt!` và kết thúc | Không có |
| Menu chính | Lựa chọn `str` từ bàn phím | `1` xem, `2` thêm, `3` đặt vé, `4` thoát | Lựa chọn khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Mọi lỗi nghiệp vụ được `main.py` bắt bằng `ValueError` và in theo mẫu `Lỗi: <thông báo>`. Các hàm trong `suat_chieu.py` chỉ trả kết quả hoặc ném `ValueError`, không gọi `input()`/`print()`.

## 2. Luồng chương trình (cả menu phụ)

```text
shows = make_shows()
lặp:
    in menu chính
    đọc lựa chọn 1-4
    nếu 1:
        in "1. Theo giờ chiếu", "2. Theo ghế trống"
        đọc lựa chọn menu phụ
        nếu 1: (ds, so_luot) = sort_shows(shows, "gio")
        nếu 2: (ds, so_luot) = sort_shows(shows, "ghe")
        nếu khác 1,2:
            in "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2."
            quay lại menu chính
        với mỗi suất trong ds: in mã | giờ | tên phim | số ghế trống (0 ghế: Hết vé)
        in "(xếp xong sau <so_luot> lượt)"
    nếu 2:
        đọc mã suất, tên phim, giờ chiếu, số ghế trống
        gọi add_show(...)
        nếu lỗi: in "Lỗi: ..." ; nếu thành công: in "Đã thêm suất <mã>"
    nếu 3:
        đọc mã suất, số vé
        gọi book(...)
        nếu lỗi: in "Lỗi: ..." ; nếu thành công: in "Đặt vé thành công. Còn <số> ghế"
    nếu 4:
        in "Tạm biệt!"; dừng
    nếu khác:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Luồng dữ liệu:

```text
make_shows() -> shows (thứ tự nhập, không sửa khi xem)
sort_shows(shows, mode):
    chép shows thành list mới
    Bubble sort có cờ dừng sớm
    trả (list mới, số lượt)
add_show(): chuẩn hóa + kiểm tra -> thêm vào shows
book(): kiểm tra số vé -> tìm suất -> trừ ghế nếu đủ
```

## 3. Hàm so sánh cho hai cách xếp

Một suất được ký hiệu `s = [mã, tên phim, giờ, ghế]`. Mã đưa về chữ hoa khi so sánh.

- **Theo giờ (`mode = "gio"`):** `a` đứng trước `b` nếu `a.giờ < b.giờ`; nếu giờ bằng nhau thì `a.mã < b.mã` (so chuỗi).
- **Theo ghế trống (`mode = "ghe"`):** `a` đứng trước `b` nếu `a.ghế > b.ghế`; nếu ghế bằng nhau thì `a.mã < b.mã`.

Mã giả:

```text
hàm dung_truoc(a, b, mode):
    nếu mode == "gio":
        nếu a.giờ != b.giờ: trả a.giờ < b.giờ
    ngược lại (mode == "ghe"):
        nếu a.ghế != b.ghế: trả a.ghế > b.ghế
    trả a.mã.upper() < b.mã.upper()
```

Ví dụ Bẫy 1: `S1` và `S5` cùng 42 ghế trống. Khi xếp theo ghế, hai suất có cùng khóa nên `"S1" < "S5"`, vì vậy `S1` đứng trước `S5`.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật

```text
hàm sort_shows(shows, mode):
    nếu mode không phải "gio" hoặc "ghe": báo lỗi
    a = chép sâu shows thành list mới
    n = len(a)
    lượt = 0
    với i = 0 .. n-2:
        lượt += 1
        cờ_đã_đổi = False
        với j = 0 .. n-2-i:
            nếu dung_truoc(a[j+1], a[j], mode):
                đổi chỗ a[j], a[j+1]
                cờ_đã_đổi = True
        nếu cờ_đã_đổi == False:
            dừng       # cả lượt không có đổi chỗ nào => đã xếp xong
    trả (a, lượt)
```

Điểm cần chú ý:

- Luôn chép `shows` trước khi xếp để không làm đổi thứ tự lịch gốc (Bẫy 5).
- Cờ `cờ_đã_đổi` chỉ được đặt lại thành `False` ở đầu mỗi lượt; nếu sau một lượt vẫn `False` thì chắc chắn mảng đã xếp và dừng sớm (Bẫy 2).
- Mỗi lượt sau chỉ cần xét tới `n - 2 - i` vì phần cuối đã là các suất lớn nhất.
- Không dùng `sort()` hay `sorted()`; chỉ đổi chỗ bằng hoán vị thủ công.

### 4.2. Lưu đồ

```mermaid
flowchart TD
    S([Bắt đầu sort_shows]) --> M{mode hợp lệ?}
    M -- Không --> E([Báo lỗi])
    M -- Có --> C[Chép shows thành list mới a]
    C --> I[i = 0]
    I --> C1{i <= n-2?}
    C1 -- Không --> R([Trả a và số lượt])
    C1 -- Có --> P["lượt += 1, cờ = False, j = 0"]
    P --> C2{"j <= n-2-i?"}
    C2 -- Không --> F{cờ == False?}
    F -- Đúng --> R
    F -- Sai --> N[i += 1]
    N --> C1
    C2 -- Có --> C3{a[j+1] đứng trước a[j]?}
    C3 -- Đúng --> SW["Đổi chỗ a[j] và a[j+1], cờ = True"]
    C3 -- Sai --> J[j += 1]
    SW --> J
    J --> C2
```

### 4.3. Chạy tay xếp theo giờ trên 5 suất mẫu

Thứ tự ban đầu của `make_shows()`:

```text
[S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50]
```

| Lượt | Các so sánh/đổi chỗ chính | List sau lượt | Cờ `đã đổi` |
|---:|---|---|---|
| 1 | `S1(19:30)` lần lượt đổi chỗ với `S2(09:15)`, `S3(14:00)`, `S4(10:45)`; so với `S5(21:50)` thì giữ nguyên | `[S2, S3, S4, S1, S5]` | `True` |
| 2 | Xét phần đầu: `S2 < S3` giữ; `S3(14:00)` và `S4(10:45)` đổi chỗ; sau đó `S3` so với `S1(19:30)` giữ | `[S2, S4, S3, S1, S5]` | `True` |
| 3 | Xét `S2 < S4` giữ; `S4 < S3` giữ; không có cặp nào đổi chỗ | `[S2, S4, S3, S1, S5]` | `False` |

Kết quả in ra:

```text
S2 | 09:15 | Lật Mặt 8 | 120 ghế trống
S4 | 10:45 | Hoạt hình Tí Hon | Hết vé
S3 | 14:00 | Mắt Biếc 2 | 5 ghế trống
S1 | 19:30 | Mắt Biếc 2 | 42 ghế trống
S5 | 21:50 | Lật Mặt 8 | 42 ghế trống
(xếp xong sau 3 lượt)
```

**Vì sao lượt cuối không đổi chỗ mà vẫn phải chạy?** Ở lượt 2, cờ vẫn là `True` vì đã có đổi chỗ `S3`/`S4`; chỉ riêng việc hết lượt 2 chưa chứng minh được phần còn lại đã xếp đúng. Phải chạy trọn lượt 3 và thấy **không có bất kỳ lần đổi chỗ nào** (`cờ = False`) thì thuật toán mới biết chắc đã xếp xong. Vì vậy lượt 3 không làm thay đổi list nhưng vẫn được tính là lượt thứ 3. Với lịch đã xếp sẵn, lượt 1 không đổi chỗ và chương trình dừng ngay sau 1 lượt (Bẫy 2).

Với cách xếp theo ghế trống, kết quả là `[S2, S1, S5, S3, S4]`; `S1` và `S5` cùng 42 ghế nên `S1` đứng trước (Bẫy 1). Số lượt của mẫu này cũng là 3.

Kiểm tra: `python kiem_tra.py` đạt **4/4 mục**; `python main.py` chạy đúng kịch bản phím, kể cả dữ liệu sai và menu sai.
