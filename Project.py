def add(num1, num2):
    return(num1 + num2)
def subtract(num1, num2):
    return(num1 - num2)
def multiply(num1, num2):
    return(num1 * num2)
def divide(num1, num2):
    return(num1 / num2)

try:
    num1 = float(input("Please enter Number 1: "))
    num2 = float(input("Please enter Number 2: "))
    choice = input("Please enter a Operation: (Add/Subtract/Multiply/Divide): ")
    if choice == "Add":
        result = num1 + num2
        print("The Total is:", result)
    elif choice == "Subtract":
        result = num1 - num2
        print("The Total is:", result)
    elif choice == "Multiply":
            result = num1 * num2
            print("The Total is:", result)
    elif choice == "Divide":
            result = num1 / num2
            print("The Total is:", result)
    else:
         print("Please enter a Valid Operation!")


except ValueError:
    print("Please enter a Integer or Float!")
except ZeroDivisionError:
    print("Please Enter a Second number that is not 0!")