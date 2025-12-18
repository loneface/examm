def ceasar_cipher_numbers(numberes: list) -> list:
    natija = []

    for num_str in numbers:
        _str = ""
        for i in num_str:
            digit = int(i)
            new_digit = (digit + 3) % 10
            _str += str(new_digit)
        natija.append(_str)

    return natija

numbers = [
    "37412",
    "9999",
    "12345",
    "0000",
    "56789"
]

print(ceasar_cipher_numbers(numbers))