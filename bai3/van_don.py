
def make_parcels():
    return [
        {"code": "JT8402193752", "receiver": "Nguyen Van A"},
        {"code": "JT5120064380", "receiver": "Tran Van B"},
        {"code": "JT1234567897", "receiver": "Le Van C"}
    ]


def clean(text):
    if text == "":
        return ""

    char = text[0]

    if char.isspace() or char == "-":
        return clean(text[1:])

    return char.upper() + clean(text[1:])


def normalize(text):
    code = clean(text)

    if (
        len(code) != 12
        or code[:2] != "JT"
        or not code[2:].isdigit()
    ):
        raise ValueError(
            "Mã vận đơn phải gồm JT và 10 chữ số"
        )

    return code


def luhn_sum(digits, double_next):
    if digits == "":
        return 0

    digit = int(digits[-1])

    if double_next:
        digit *= 2

        if digit > 9:
            digit -= 9

    return digit + luhn_sum(
        digits[:-1],
        not double_next
    )


def check_digit(first_nine):
    if (
        not isinstance(first_nine, str)
        or len(first_nine) != 9
        or not first_nine.isdigit()
    ):
        return None

    total = luhn_sum(first_nine, True)

    return (10 - total % 10) % 10


def is_valid(code):
    code = normalize(code)

    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    if len(codes) == 0:
        return []

    code = clean(codes[0])

    try:
        code = normalize(code)

        if not is_valid(code):
            return [code] + invalid_codes(codes[1:])

        return invalid_codes(codes[1:])

    except ValueError:
        return [code] + invalid_codes(codes[1:])


def receive(parcels, code, receiver):
    code = normalize(code)

    if not is_valid(code):
        raise ValueError(
            "Mã vận đơn sai chữ số kiểm tra"
        )

    receiver = receiver.strip()

    if receiver == "":
        raise ValueError(
            "Người nhận không được để trống"
        )

    def find_duplicate(index):
        if index >= len(parcels):
            return False

        if normalize(parcels[index]["code"]) == code:
            return True

        return find_duplicate(index + 1)

    if find_duplicate(0):
        raise ValueError(
            f"Mã {code} đã được nhận"
        )

    parcels.append({
        "code": code,
        "receiver": receiver
    })

    return [code, receiver]
