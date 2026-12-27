# Exercise 4 (and Solution)
#
# Create a program that asks the user for a number and then prints out a
# list of all the divisors of that number.
# (If you don't know what a divisor is, it is a number that divides
#  evenly into another
#  number. For example, 13 is a
#  divisor of 26 because 26 /
#  13 has no remainder.)


def return_divisors():
    """Returns the divisors of the given number"""
    try:
        user_number = int(input("Enter a number: "))
    except ValueError:
        print("Non numeric input received. Aborting program.... ")
        return
    if user_number == 0:
        print("Zero has no divisors")
    else:
        divisors: list[int] = []
        for num in range(1, int(user_number / 2) + 1):
            if user_number % num == 0:
                divisors.append(num)
        print(divisors)


if __name__ == "__main__":
    return_divisors()
