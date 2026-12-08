numbers = (14, 7, 22, 9, 31, 16, 5, 40, 11)

even_count = 0
odd_count = 0
even_sum = 0
odd_sum = 0

for number in numbers:
    if number % 2 == 0:
        even_count += 1
        even_sum += number
    else:
        odd_count += 1
        odd_sum += number

print("Juft sonlar soni:", even_count)
print("Toq sonlar soni:", odd_count)
print("Juft sonlar yig'indisi:", even_sum)
print("Toq sonlar yig'indisi:", odd_sum)
