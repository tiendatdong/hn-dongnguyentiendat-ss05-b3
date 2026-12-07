
from van_don import (
    make_parcels,
    normalize,
    is_valid,
    check_digit,
    invalid_codes,
    receive
)


def show_menu():
    print("\n===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    print("\n1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()

    if choice == "1":
        raw_code = input("Mã vận đơn: ")

        try:
            code = normalize(raw_code)

            if is_valid(code):
                print(f"Mã {code} hợp lệ.")
            else:
                print(f"Mã {code} sai chữ số kiểm tra.")

        except ValueError as error:
            print(f"Lỗi: {error}")

    elif choice == "2":
        first_nine = input("9 chữ số đầu: ").strip()
        digit = check_digit(first_nine)

        if digit is None:
            print("Lỗi: Cần đúng 9 chữ số")
        else:
            print(f"Mã đầy đủ: JT{first_nine}{digit}")

    else:
        print("Lựa chọn không hợp lệ.")


def handle_receive(parcels):
    raw_code = input("Mã vận đơn: ")
    receiver = input("Tên người nhận: ")

    try:
        result = receive(parcels, raw_code, receiver)

        print(
            f"Đã nhận {result[0]} cho {result[1]}. "
            f"Có {len(parcels)} đơn."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_batch():
    raw_codes = input(
        "Nhập các mã vận đơn, cách nhau bởi dấu phẩy: "
    )

    if raw_codes.strip() == "":
        print("Hợp lệ 0/0 mã.")
        return

    codes = raw_codes.split(",")

    invalid = invalid_codes(codes)

    total = len(codes)
    valid = total - len(invalid)

    print(f"Hợp lệ {valid}/{total} mã.")

    if invalid:
        print("Mã sai: " + ", ".join(invalid))


def show_parcels_recursive(parcels, index=0):
    if index >= len(parcels):
        return

    parcel = parcels[index]

    receiver = (
        parcel.get("receiver")
        or parcel.get("recipient")
        or ""
    )

    print(
        f"{index + 1}. {parcel['code']} | {receiver}"
    )

    show_parcels_recursive(parcels, index + 1)


def show_parcels(parcels):
    show_parcels_recursive(parcels)


def main():
    parcels = make_parcels()

    try:
        while True:
            show_menu()

            choice = input(
                "Chọn chức năng (1-5): "
            ).strip()

            if choice == "1":
                check_menu()

            elif choice == "2":
                handle_receive(parcels)

            elif choice == "3":
                handle_batch()

            elif choice == "4":
                show_parcels(parcels)

            elif choice == "5":
                print("Đã đóng ca nhận hàng. Tạm biệt!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

    except EOFError:
        return


if __name__ == "__main__":
    main()
