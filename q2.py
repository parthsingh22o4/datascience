def add_numbers(a, b):
    return a + b


def check_list(lst, total):
    middle_index = len(lst) // 2
    middle_value = lst[middle_index]

    if total > middle_value:
        result = set(lst[:middle_index + 1])
        print(result)

    elif total == middle_value:
        result = {middle_index: middle_value}
        print(result)

    else:
        result = tuple(lst[middle_index + 1:])
        print(result)


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

lst = list(map(int, input("Enter list elements separated by space: ").split()))

total = add_numbers(num1, num2)

print("Sum =", total)

check_list(lst, total)