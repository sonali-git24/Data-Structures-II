def power4(number):
    if number <= 0:
        return False
    # Keep dividing the number by 4 while it's divisible
    while number % 4 == 0:
        number = number // 4
    return number == 1

n = int(input("Enter a number: "))
if power4(n):
    print("\nThe number is a power of 4")
else:
    print("\nThe number is not a power of 4")
