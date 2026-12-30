import random
import secrets

"Q. Create a number guessing game"

randomNum = random.randint(1, 10)
cout = 0

while True:
    guessNum = int(input("Guess any number 1 to 10: "))
    cout += 1
    if guessNum == randomNum:
        print(f"You guessed it right in {cout}th try")
        break
    elif guessNum < randomNum:
        print("Try higher")
    else:
        print("Try little lower")


"Q. Create a OTP generator System"

otpStr = ""

while len(otpStr) < 6:
    strNum = str(secrets.randbelow(10))
    if strNum not in otpStr:
        otpStr += strNum

print(otpStr)
