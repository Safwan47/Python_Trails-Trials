hr=int(input("Enter hour "))
m=int(input("Enter mins "))
s=int(input("Enter seconds "))
n=input("Enter AM/PM ")

if n not in ("AM","PM") or hr>12 or m>59 or s>59:
    print("Invalid Input")

else:
    if n == "AM":
        if hr==12:
            print(f"Time is: 00:{m:02d}:{s:02d}")
        else:
            print(f"Time is: {hr:02d}:{m:02d}:{s:02d}")

    if n=="PM":
        print(f"Time is: {hr+12}:{m:02d}:{s:02d}")




