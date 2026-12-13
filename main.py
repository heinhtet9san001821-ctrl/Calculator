#Implemented by Hein Htet San, Htoo Kaung Kyaw, Kyi Phyu Khin
print("Welcome to our calculator program")
num1=int(input("Enter the first number :"))
num2=int(input("Enter the second number: "))
print("We define 1 for addition, 2 for subtraction, 3 for multiplication and 4 for division")
operator=input("Enter the wish: ")


def addition(num1,num2):
    return num1+num2

def subtraction(num1,num2):
    result=num1-num2
    print("Result:",result)
def multiplication(num1,num2):
    result=num1*num2
    print("Result:",result)
    
if operator =="1":
    addition(num1,num2)
elif operator =="2":
    subtraction(num1,num2)
elif operator=="3":
    multiplication(num1,num2)
else:
    print("Invalid operator")

