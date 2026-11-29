correct_pin = "1234"
attempts = 0

while attempts < 3:
    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        print("PIN Verified Successfully")
        break
    else:
        print("Incorrect PIN")
        attempts = attempts + 1

if attempts == 3:
    print("Your account is temporarily locked")