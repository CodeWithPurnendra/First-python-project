print("1. Add")
print("2. Substract")
print("3. Multiply")
print("4. Divide")

Choice = input("Enter your choice: ")

num1 = float(input("Enter num1: "))
num2 = float(input("Enter num2: "))
if Choice == "4" and num2 == 0:
    print("please dont enter zero in the divition")


def add(a, b):
    return a + b


if Choice == "1":
    result1 = add(num1, num2)
    print(result1)


def sub(a, b):
    return a - b


if Choice == "2":
    result2 = sub(num1, num2)
    print(result2)


def multi(a, b):
    return a * b


if Choice == "3":
    result3 = multi(num1, num2)
    print(result3)


def divid(a, b):
    return a / b


if Choice == "4":
    result4 = divid(num1, num2)
    print(result4)

