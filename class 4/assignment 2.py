numbers = []

while True:
    number = input("Enter a number (press Enter to quit): ")

    if number == "":
        break

    numbers.append(float(number))

numbers.sort(reverse=True)

print("Five greatest numbers:")

for number in numbers[:5]:
    print(number)
