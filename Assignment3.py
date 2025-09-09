###Task1
def factorial(n):
    if n < 2:
        return 1
    else:
        return n * (factorial(n-1))
result= factorial(5)
print("Factorial of 5 is:", result)

###Task2

'''n=int(input("Enter your number:"))
import math
print(math.sqrt(n))
print(math.log(n))
print(math.sin(n))'''