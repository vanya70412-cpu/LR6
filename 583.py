print("=== Спільні числа у порядку зростання  ===")

input_str1 = input("Введіть перший список чисел через пропуск: ")
input_str2 = input("Введіть другий список чисел через пропуск: ")

set1 = set(map(int, input_str1.split()))
set2 = set(map(int, input_str2.split()))

common_elements = set1.intersection(set2)

sorted_common_elements = sorted(list(common_elements))

print("Спільні числа:", *sorted_common_elements)
