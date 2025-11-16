print("=== Програма для підрахунку букв і цифр  ===")

input_string = input("Введіть рядок символів: ")

count = {"LETTERS": 0, "DIGITS": 0}

for char in input_string:
    if char.isalpha():
        count["LETTERS"] += 1
    elif char.isdigit():
        count["DIGITS"] += 1

print(f"LETTERS {count['LETTERS']}")
print(f"DIGITS {count['DIGITS']}")
