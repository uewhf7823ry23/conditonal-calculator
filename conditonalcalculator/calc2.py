"""
Filename: calc2.py
Author: <Ventura-Montecinos, Andrew>
Created: <9/9/2025>
Instructor: Holtslander
"""

print("This is a four-function calculator.\n")
number1=input("Enter first number without commas: \n")
operator=input("Enter operator: \n"
               "Addition: +"
               " Subtraction: -"
               " Multiplication: *"
               " Division: /\n")
number2=input("Enter second number without commas: \n")

number1=int(number1)
number2=int(number2)
if operator=="+":
    print(number1,"+", number2, "=", number1+number2)

elif operator=="-":
    print(number1,"-", number2, "=", number1-number2)
elif operator=="*":
    print(number1,"*", number2, "=", number1*number2)

elif operator=="/":
    print(number1,"/", number2, "=", number1/number2)

elif operator!="+":
    print("Please input one of the four listed operations and try again.")
elif operator!="-":
    print("Please input one of the four listed operations and try again.")
elif operator!= "*":
    print("Please input one of the four listed operations and try again.")
elif operator!= "/":
    print("Please input one of the four listed operations and try again.")
print("Thank you for using this program!")