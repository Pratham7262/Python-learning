number = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 8, 9, 9]
number2 = []
for num in number:
    if num not in number2:
        number2.append(num)
print("Numbers without duplicates:", number2)