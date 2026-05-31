#exercise
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(num, "is even")
else:
    print(num, "is odd")
#exercise 2
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
#exercise 3
num = float(input("Enter your score: "))
if num >= 50:
    print("Pass")
else:
    print("Fail")
#exercise 4
age = int(input("Enter your age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")
#exercise 5
num1 = float(input( "Enter first number:"))
num2 = float(input( "Enter second number:"))
if num1 > num2:
   print(num1, "is larger than", num2)
elif num2 > num1:
   print(num2, "is larger than", num1)
else:
    print(num1, "is equal to", num2)
# exercise 6
num = int(input("Enter a number: "))
if num % 5 == 0:
    print(num, "is divisible by 5")
else:
    print(num, "is not divisible by 5")
#exercise 7
purchase_price = float(input("Enter your purchase price: $"))
if purchase_price >= 50:
    print("Free Shipping")
else:
    print("Shipping fee required")

password = input("Enter your password: ")
if password == "python123":
    print("Access Granted")
else:
    print("Access Denied")