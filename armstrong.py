import time
line = "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"

# Armstrong Number Checker
print("===== ARMSTRONG NUMBER CHECKER =====")
print(line)

# TODO 1: Ask for a number with input() and save it in number.
#         Keep it as text. Do not use int() here.
num = input("Enter a number: ")
time.sleep(1)

# TODO 2: Count the digits.
#   2a: Save len(number) in digit_count.
#   2b: Print "Number of digits: " and the count, using an f-string.
digit_count = len(num)
print(f'Number of digits: {digit_count}')

total = 0

# TODO 3: Loop through each digit in number.
#   3a: Make power = int(digit) ** digit_count
#   3b: Print "<digit> to the power <digit_count> = <power>"
#   3c: Add power to total using +=
for digit in num:
    power = int(digit) ** digit_count
    print(f'{digit} to the power {digit_count} = {power}')
    total += power


# TODO 4: Show the result.
#   4a: Print "Sum of the powers = <total>"
#   4b: If total equals int(number), print "<number> is an Armstrong number."
#       Otherwise print "<number> is not an Armstrong number."
print(f'Sum of the powers = {total}')
if total == int(num):
    print(f'{num} is an Armstrong number.')
else:
    print(f'{num} is not an Armstrong number.')

time.sleep(1)
print()


# EXTRA

print(line)
print("===== CHRISTMAS TREE =====")
star = int(input("Enter a number of rows: "))
time.sleep(1)

for i in range(1, star + 1):

    for space in range(star - i):
        print(" ", end="")

    for j in range(2 * i - 1):
        if i == 1 and j == 0:
            print("✦", end="")
        else:
            print("*", end="")
    print()

trunk_width = 3
trunk_spaces = star - (trunk_width // 2) - 1

for t in range (trunk_spaces):
    print(" ", end="")
for w in range(trunk_width):
    print("|", end="")
print()