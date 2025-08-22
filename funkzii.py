# Напишіть функцію, яка відображає на екран форматований текст, зазначений нижче:

# def text():
#      print("Don't compare yourself with anyone in this world…")
#      print("    if you do so, you are insulting yourself.")
#      print("        Bill Gates")

# text()

# Напишіть функцію, яка приймає два числа як параметр і відображає всі парні числа між ними.

# def even(start, end):
#     print(f"Парні числа від {start} до {end}:")
#     for number in range(start, end + 1):
#         if number % 2 == 0:
#             print(number)

# Напишіть функцію, яка відображає порожній або заповнений квадрат з деякого символу. 

# def square (side_length, symbol, is_filled):
#     if side_length <= 0:
#         print("Довжина сторони має бути більше 0.")
#         return

#     if is_filled:
#         for _ in range(side_length):
#             print(symbol * side_length)
#     else:
#         for i in range(side_length):
#             if i == 0 or i == side_length - 1:
#                 print(symbol * side_length)
#             else:
#                 print(symbol + " " * (side_length - 2) + symbol)

# Напишіть функцію, яка повертає мінімальне з п'яти чисел. Числа передаються як параметри 

def find_minimum_of_five(a, b, c, d, e):
    return min(a, b, c, d, e)
min_number1 = find_minimum_of_five(10, 5, 25, 8, 12)
print(f"Мінімальне число: {min_number1}")
min_number2 = find_minimum_of_five(-3, 0, 7, -1, 4)
print(f"Мінімальне число: {min_number2}")



