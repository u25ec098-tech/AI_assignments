numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

max = numbers[1]
min = numbers[1]
sum = 0

for number in numbers:
    if (number > max):
        max = number

for number in numbers:
    if (number < min):
        min = number

for number in numbers:
    sum += number

avg = sum / len(numbers)

print(f"Max : {max}")
print(f"Min : {min}")
print(f"Sum : {sum}")
print(f"Avg : {avg}")