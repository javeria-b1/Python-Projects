#                               calculator

name = input("Enter your name: ")
project_name = "Calculator"

print("Hello",name,"Welcome to",project_name.title())


number1=int(input("enter number: "))
number2=int(input("enter number: "))

#both must be in float
number1=float(input("enter number: "))
number2=float(input("enter number: "))

#arthematic operations
#addition
print(f"addition{number1+number2}: ")

#subtraction
print(f"subtraction{number2-number1}: ")

#multiplication
print(f"multiplication{number1*number2}: ")

#division
print(f"division{number2/number1}: ")

#power
print(f"power {number1**2}: ")
print(f"power{number2**3}: ")

#floor division
print(f"floor division{number2//number1}: ")

#modulus
print(f"modulus{number2%number1}: ")

#boolean comparision both are equal or not, greater and smaller
print (number1 == number2)
print (number1 > number2)
print (number1 < number2)

#boolean expression to check both must be positive
print((number1>0) and (number2>0))

#atleast one number must be greater then 100
print ((number1>100) or (number2>100))

#number 2 is not zero
print(not (number2==0))

