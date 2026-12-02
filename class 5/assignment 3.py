
def calculate_sum(numbers):
    total = 0

    for number in numbers:
        total = total + number

    return total


# Main program
my_list = [10, 20, 30, 40, 50]

result = calculate_sum(my_list)

print("The sum is:", result)
