# Phân tích và thiết kế: đối chiếu lời giải ở kho J&T Express

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chọn menu | chuỗi `1`–`5` | Chạy chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Chạy thử một lô | 0–30 số nguyên 1–1000; để trống là lô rỗng | `Lô <list>: vét cạn <a> \| bản nhanh <b> \| bản viết lại <c>` | `Lỗi: Khối lượng phải là số nguyên từ 1 đến 1000: <chữ>`; `Lỗi: Một lô có tối đa 30 kiện`. Lô dưới 2 kiện in `None` (bẫy 5). Lô `5 5 3` cho đúng 5 (bẫy 1). |
| 2, 3. Đối chiếu | hạt giống 0–9999, số lô 1–5000 | `... sai <k> lô, lô sai đầu tiên là lô <i>: <list>` hoặc `... khớp cả <r> lô` | `Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999`; `Lỗi: Số lô phải là số nguyên từ 1 đến 5000` |
| 4. Đổi khối lượng lớn nhất | số nguyên 1–1000 | `Các lô sinh ra có khối lượng từ 1 đến <m>` | `Lỗi: Khối lượng lớn nhất phải là số nguyên từ 1 đến 1000`; giá trị cũ được giữ |
| 5. Thoát | không có | `Tạm biệt!` | không có |

Bẫy 2 (tái lập): dùng `random.Random(seed)` riêng nên cùng đầu vào cho cùng kết quả.
Bẫy 3 (phạm vi rộng): bản nhanh có thể "khớp cả" dù vẫn lỗi.
Bẫy 4 (hàm sửa dữ liệu): truyền bản sao, báo ra lô gốc.

## 2. Luồng chương trình

```
max_value = 3
lặp:
    in menu, đọc lựa chọn
    nếu 1: parse_weights -> in kết quả ba bản
    nếu 2 hoặc 3: đọc hạt giống, số lô -> compare
        rng = Random(seed)
        với mỗi lô i từ 1 đến rounds:
            case = random_case(rng)
            nếu fast(bản sao) khác brute(bản sao): đếm, nhớ lô sai đầu tiên
    nếu 4: đọc và đổi max_value
    nếu 5: thoát vòng lặp
    khác: báo lựa chọn không hợp lệ
    nếu có ValueError: in "Lỗi: <thông báo>", quay lại menu
in "Tạm biệt!"
```

## 3. Chạy tay second_fast trên lô 5 5 3

| Kiện | first | second | Nhánh đã chạy |
|---|---|---|---|
| 5 (khởi tạo) | 5 | None | gán `weights[0]` |
| 5 | 5 | None | vào `elif` vì `second is None`, nhưng `value != first` sai nên bỏ qua |
| 3 | 5 | 3 | vào `elif`, `3 != 5` nên gán `second = 3` |

Kết quả là 3, trong khi đáp án đúng là 5.

Dòng mã làm sai: `if value != first:`. Dòng này loại kiện nặng bằng kiện nặng nhất, trong khi đề yêu cầu lấy chính khối lượng đó.

## 4. Thiết kế second_new

- Lô dưới 2 kiện trả `None`.
- Khởi đầu `first = 0`, `second = 0`, vì mọi khối lượng đều từ 1 trở lên.
- Với mỗi kiện:
  - `value >= first`: `second = first`, `first = value`. Kiện **bằng** khối lượng lớn nhất đi vào nhánh này.
  - ngược lại, `value > second`: `second = value`.
- Trả `second`. Duyệt một lượt O(n), bộ nhớ phụ O(1), không sửa `weights`.

## 5. Hạt giống và phạm vi giá trị

**Hạt giống:** cùng hạt giống thì bộ sinh cho ra cùng dãy số, nên lô sai tìm được có thể chạy lại để sửa lỗi và xác nhận đã sửa đúng.

**Phạm vi nhỏ:** lỗi chỉ lộ khi khối lượng lớn nhất xuất hiện từ hai lần trở lên. Với giá trị 1 đến 3, các kiện trùng nhau rất thường xuyên. Với 1 đến 1000, lô tối đa 6 kiện hiếm khi trùng đúng ở giá trị lớn nhất.

Kết quả đối chiếu bản nhanh:

| Hạt giống | Số lô | Phạm vi | Bản nhanh sai mấy lô | Lô sai đầu tiên |
|---|---|---|---|---|
| 24 | 200 | 1 đến 3 | 59 | lô 3: [3, 1, 3, 1, 3] |
| 24 | 200 | 1 đến 1000 | 0 | không có |
| 2026 | 200 | 1 đến 3 | 64 | lô 3: [1, 1, 3, 3, 3] |
| 2026 | 200 | 1 đến 1000 | 0 | không có |

Bản viết lại `second_new` khớp cả 200 lô trong cả bốn lần chạy trên.
