numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
even = []
odd = []

for index, number in enumerate(numbers):
    if (number % 2 == 0):
        even.append(numbers[index])

    else:
        odd.append(numbers[index])

print("Even Numbers: ")
for number in even:
    print(f"{number} ", end= "")

print("\n")

print("Odd Numbers:")
for number in odd:
    print(f"{number} ", end = "")


