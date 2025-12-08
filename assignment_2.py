number = int(input("enter your number :"))
if number % 2 == 0:
    print(f"{number} is even number")
else:
    print(f"{number}is odd number")

total = 0
for p in range (0, 50):
    total = total + p
print(F"sum of 1 to 50 is {total}")