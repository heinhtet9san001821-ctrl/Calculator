#Implemented by Hein Htet San, Htoo Kaung Kyaw, Kyi Phyu Khin
print("Welcome to our calculator program")
num1=int(input("Enter the first number :"))
num2=int(input("Enter the second number: "))
print("We define 1 for addition, 2 for subtraction, 3 for multiplication and 4 for division")
operator=input("Enter the wish: ")


def addition(num1,num2):
    return num1+num2

def subtraction():
    result=num1-num2
    print("Result:",result)

def division(num1,num2):
    return num1/num2
    
if operator =="1":
    addition(num1,num2)
elif operator =="2":
    subtraction()
elif operator =="4":
    division(num1,num2)
else:
    print("Invalid operator")
    