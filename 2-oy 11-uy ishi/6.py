numbers_list = []
for i in range(6):
    numbers_list.append(int(input(f"{i + 1}-sonni kiriting: ")))

numbers = tuple(numbers_list)

even_sum = 0
for number in numbers:
    if number % 2 == 0:
        even_sum += number

print("Kiritilgan sonlar:", numbers)
print("Juft sonlar yig'indisi:", even_sum)
