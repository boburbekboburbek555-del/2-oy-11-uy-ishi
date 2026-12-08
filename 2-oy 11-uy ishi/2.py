numbers = (12, 7, 24, 9, 15, 30, 4, 18)

new_numbers = ()
for number in numbers:
    if number > 10:
        new_numbers += (number,)

print(new_numbers)
