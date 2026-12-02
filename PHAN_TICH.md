# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | Chọn cách xem (`str`: `"1"`, `"2"`, `"3"`); với cách `2` và `3` nhập thêm số lượng `k` (`str` đổi sang `int > 0`) | Cách `1`: in toàn bộ hành khách đánh số từ 1 kèm dòng `Tổng: <n> hành khách`. Cách `2`: in `k` hành khách đầu (`k > n` in tất cả). Cách `3`: in `k` hành khách cuối giữ nguyên thứ tự (`k > n` in tất cả) | `k` không phải số nguyên dương (`0`, `-1`, `2.5`, chữ, rỗng): `Lỗi: Số hành khách phải là số nguyên dương`. Chọn cách xem ngoài `1..3`: `Lựa chọn không hợp lệ.` |
| 2 | Mã đặt chỗ (`str`), họ tên (`str`), hành lý ký gửi kg (`str` đổi sang `int` trong `0..40`) | Chèn hành khách vào đúng vị trí để danh sách vẫn tăng dần (kể cả đầu hoặc cuối danh sách) và in `Đã check-in <MÃ> ở vị trí <i>/<n>.` | Mã sai định dạng: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`. Mã trùng: `Lỗi: Mã đặt chỗ <MÃ> đã check-in`. Họ tên trống: `Lỗi: Họ tên không được để trống`. Hành lý không phải số nguyên `0..40`: `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg`. Danh sách giữ nguyên khi lỗi |
| 3 (2 cách tìm) | Chọn cách tìm (`str`: `"1"` tuần tự, `"2"` dừng sớm), mã đặt chỗ (`str`, cho phép gõ thường/thừa khoảng trắng) | Có hành khách: `<Cách tìm>: <MÃ> \| <Họ tên> \| <kg> kg (so sánh <số> mã).` Không có: `<Cách tìm>: không có <MÃ> (so sánh <số> mã).` | Chọn cách tìm ngoài `1..2`: `Lựa chọn không hợp lệ.` Mã sai định dạng: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số` |
| 4 | Không có dữ liệu nhập | In `Tổng hành lý: <tổng> kg. Vượt 20 kg: <số người> hành khách.` (tính bằng bộ nhớ phụ `O(1)`) | Danh sách rỗng trả về tổng `0 kg` và `0 hành khách` vượt 20 kg |
| Menu chính, menu phụ | Lựa chọn menu chính (`str`: `"1"`..`"5"`), lựa chọn menu phụ (`str`) | Chuyển đến chức năng tương ứng; chọn `"5"` in `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` rồi kết thúc vòng lặp | Menu chính ngoài `"1"`..`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Menu phụ sai: `Lựa chọn không hợp lệ.` Chương trình không dừng vì lỗi |

## 2. Luồng chương trình

```text
Khởi tạo passengers = make_passengers()

Lặp vô hạn:
    Hiển thị menu chính (1..5)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()

    Nếu choice == "1":
        Hiển thị menu phụ (1: Toàn bộ, 2: k người đầu, 3: k người cuối)
        Đọc sub_choice
        Nếu sub_choice == "1":
            In danh sách passengers và dòng "Tổng: <n> hành khách"
        Ngược lại nếu sub_choice là "2" hoặc "3":
            Đọc k_text -> gọi parse_count(k_text)
            Nếu lỗi -> in "Lỗi: <thông báo>"
            Ngược lại -> gọi first_k hoặc last_k rồi in danh sách kết quả
        Ngược lại:
            In "Lựa chọn không hợp lệ."

    Ngược lại nếu choice == "2":
        Đọc code_text, name, kg_text
        Gọi check_in(passengers, code_text, name, kg_text):
            - Chuẩn hóa và kiểm tra định dạng mã (normalize_code)
            - Kiểm tra trùng mã (find_early_stop)
            - Kiểm tra họ tên không trống và hành lý là số nguyên 0..40
            - Tìm vị trí đầu tiên có mã lớn hơn rồi chèn vào đúng chỗ
        Nếu lỗi -> in "Lỗi: <thông báo>" (danh sách giữ nguyên)
        Ngược lại -> in "Đã check-in <MÃ> ở vị trí <i>/<n>."

    Ngược lại nếu choice == "3":
        Hiển thị menu phụ (1: Tìm tuần tự, 2: Tìm có dừng sớm)
        Đọc sub_choice; nếu không thuộc {"1", "2"} -> in "Lựa chọn không hợp lệ." và quay lại menu chính
        Đọc code_text -> gọi normalize_code(code_text); nếu lỗi -> in "Lỗi: <thông báo>"
        Gọi find_linear (chọn 1) hoặc find_early_stop (chọn 2)
        In kết quả tìm thấy hoặc "không có <MÃ>" kèm "(so sánh <số> mã)."

    Ngược lại nếu choice == "4":
        Gọi baggage_stats(passengers) -> nhận (total_kg, over_limit_count)
        In "Tổng hành lý: <total_kg> kg. Vượt 20 kg: <over_limit_count> hành khách."

    Ngược lại nếu choice == "5":
        In "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!"
        Thoát vòng lặp

    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Số lần so sánh của hai cách tìm

Trên 6 hành khách mẫu (`AB123`, `BK207`, `CK310`, `DN452`, `HV518`, `QT609`):

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

Nhận xét và Big-O:
- **Khi nào dừng sớm có lợi:** Khi mã cần tìm **không có trong danh sách** và nhỏ hơn một mã đứng trước phần tử cuối. Càng nhỏ (nằm gần đầu theo thứ tự bảng chữ cái) càng tiết kiệm nhiều bước: với `AA000` chỉ cần so sánh 1 lần (`AB123 > AA000` là dừng ngay), với `CA000` chỉ cần 3 lần (`CK310 > CA000`) thay vì duyệt hết cả 6 hành khách.
- **Khi nào dừng sớm không có lợi:**
  - Khi mã **có trong danh sách** (ví dụ `DN452`): cả hai cách đều dừng ngay khi tìm thấy nên số lần so sánh bằng nhau (cùng 4 lần).
  - Khi mã **không có trong danh sách và lớn hơn mọi mã hiện có** (ví dụ `ZZ999`): dừng sớm vẫn phải đi qua toàn bộ danh sách tới phần tử cuối (cùng 6 lần).
- **Độ phức tạp Big-O xấu nhất:** Cả tìm tuần tự và tìm có dừng sớm đều có thời gian trường hợp xấu nhất là `O(n)` (khi mã ở cuối danh sách hoặc không có và lớn hơn mọi mã) và bộ nhớ phụ là `O(1)`.

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

- **Chi phí check-in giữ thứ tự (theo `n` hành khách hiện có):**
  - *Kiểm tra trùng và tìm vị trí chèn:* Duyệt từ đầu danh sách đến khi gặp mã lớn hơn hoặc bằng mã mới. Trung bình duyệt khoảng `n / 2` phần tử, xấu nhất duyệt toàn bộ `n` phần tử -> `O(n)` bước.
  - *Chèn vào list (`passengers.insert(pos, item)`):* Vì list lưu liên tiếp trong bộ nhớ, chèn tại vị trí `pos` cần dịch `n - pos` phần tử phía sau sang phải 1 vị trí. Xấu nhất là chèn ở đầu danh sách (`pos = 0`, mã nhỏ hơn mọi mã) phải dịch toàn bộ `n` phần tử -> `O(n)` bước; tốt nhất là chèn ở cuối (`pos = n`) tốn `O(1)` bước dịch chuyển nhưng khâu duyệt tìm vị trí vẫn tốn `n` bước.
  - *Tổng hợp:* Cả tìm vị trí và chèn cộng lại có chi phí thời gian là `O(n)` theo `n` (kể cả khi dùng tìm kiếm nhị phân để tìm vị trí trong `O(log n)`, thao tác `insert` trên list vẫn là `O(n)`).
- **Vì sao chức năng 4 (`baggage_stats`) chỉ cần bộ nhớ phụ `O(1)`:**
  - Hàm chỉ khởi tạo cố định 2 biến số nguyên là `total_kg = 0` và `over_limit_count = 0`, sau đó duyệt qua từng hành khách đúng một lượt để cộng dồn `passenger[2]` vào `total_kg` và tăng `over_limit_count` nếu `passenger[2] > 20`.
  - Không tạo thêm list phụ (như list các hành khách vượt 20 kg hay list chứa số kg) và không sao chép danh sách gốc, nên lượng bộ nhớ phụ luôn là hằng số dù danh sách có bao nhiêu hành khách -> bộ nhớ phụ `O(1)` (thời gian `O(n)`).
