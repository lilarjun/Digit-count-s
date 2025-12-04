user_input = int(input("Hello user, today I will tell you how many digits are in your number"))
while user_input < 0:
    user_input = int(input("Please enter a non-negative number"))
digit_count = 0
if user_input == 0:
    digit_count = 1
else:
    while user_input > 0:
        user_input //= 10
        digit_count += 1
print("Your number has", digit_count, "digits")