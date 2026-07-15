def add(a,b):
    return a+b
def substract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    return a/b
num1=int(input("enter the first number:"))
num2=int(input("enter th second number:"))
print("1.adition")
print("2.subtract")
print("3.multiply")
print("4.division")
choice=int(input("enter your choice"))
if choice==1:
    print("addition=",add(num1,num2))

