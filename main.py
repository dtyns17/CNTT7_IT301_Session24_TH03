"""Chương trình menu dòng lệnh đối chiếu hai lời giải ở kho J&T Express. Chạy: python main.py"""
from doi_chieu_lo import second_brute, second_fast, second_new, parse_weights, parse_number, compare

MAX_SIZE = 6


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - ĐỐI CHIẾU LỜI GIẢI =====")
    print("1. Chạy thử một lô")
    print("2. Đối chiếu bản nhanh với bản vét cạn")
    print("3. Đối chiếu bản viết lại với bản vét cạn")
    print("4. Đổi khối lượng lớn nhất khi sinh lô")
    print("5. Thoát")


def show_compare(name, func, max_value):
    """Có sẵn. Hỏi hạt giống và số lô, chạy compare, in kết quả."""
    seed = parse_number(input("Hạt giống: "), 0, 9999, "Hạt giống")
    rounds = parse_number(input("Số lô: "), 1, 5000, "Số lô")
    wrong, index, case = compare(func, second_brute, seed, rounds, MAX_SIZE, max_value)
    head = "Hạt giống %d, %d lô, khối lượng 1 đến %d" % (seed, rounds, max_value)
    if wrong == 0:
        print("%s: %s khớp cả %d lô" % (head, name, rounds))
    else:
        print("%s: %s sai %d lô, lô sai đầu tiên là lô %d: %s" % (head, name, wrong, index, case))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    max_value = 3  # khối lượng lớn nhất khi sinh lô

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                weights = parse_weights(input("Khối lượng các kiện (kg): "))
                print("Lô %s: vét cạn %s | bản nhanh %s | bản viết lại %s"
                      % (weights, second_brute(weights), second_fast(weights), second_new(weights)))
            elif choice == "2":
                show_compare("bản nhanh", second_fast, max_value)
            elif choice == "3":
                show_compare("bản viết lại", second_new, max_value)
            elif choice == "4":
                max_value = parse_number(input("Khối lượng lớn nhất: "), 1, 1000, "Khối lượng lớn nhất")
                print("Các lô sinh ra có khối lượng từ 1 đến %d" % max_value)
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi:", error)
        except (EOFError, KeyboardInterrupt):
            # Hết dữ liệu nhập hoặc bấm Ctrl+C: thoát gọn, không in traceback
            print()
            break

    print("Tạm biệt!")


if __name__ == "__main__":
    main()
