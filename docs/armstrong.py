def is_armstrong(number):
    digits = len(str(number))
    temp = number
    total = 0

    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp //= 10

    return total == number


def main():
    number = int(input("Enter a number: "))

    if is_armstrong(number):
        print("Armstrong Number")
    else:
        print("Not Armstrong Number")


if __name__ == "__main__":
    main()