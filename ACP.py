def power8(number):
    if number <= 0:
        return False
    return (number & (number - 1)) == 0

n = int(input("Enter your number: "))
if power8(n):
    print("The number is a power of 8.")
else:
    print("The number is not a power of 8.")