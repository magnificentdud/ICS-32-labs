#lab2.py

# Starter code for lab 2 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.
# Please see the README in this repository for the requirements of this lab exercise

# Woochan Jung
# woochanj@uci.edu  
# 43487350

def add(a, b):
    return  a + b

def sub(a, b):
    return  a - b

def div(a, b):
    return  a / b

def mul(a, b):
    return  a * b

def run():
    while True:
        a = input("Enter left operand: ")
        try:
            left_operand = int(a)
        except ValueError:
            print("Invalid operand. Please restart and re-enter the left operand.")
            continue

        b = input("Enter right operand: ")
        try:
            right_operand = int(b)
        except ValueError:
            print("Invalid operand. Please restart and re-enter the left operand.")
            continue

        operator = input("What type of calculation would you like to perform (+, -, x, /)? ")

        try:
            if operator == "+":
                result = add(left_operand, right_operand)
            elif operator == "-":
                result = sub(left_operand, right_operand)
            elif operator == "x":
                result = mul(left_operand, right_operand)
            elif operator == "/":
                result = div(left_operand, right_operand)
            else:
                raise ValueError("Unable to perform the desired calculation, please try again.")
            
        except ZeroDivisionError:
            print("Error: Division by zero. Please restart and re-enter the left operand.")
            continue
        
        except ValueError as error:
            print(error)
            continue

        print(result)

        if input("Run another calculation (y/n)? ") != "y":
            break


if __name__ == "__main__":
    print("Welcome to PyCalc!")
    run()
