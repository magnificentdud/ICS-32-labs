# lab1.py

# Starter code for lab 1 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.
# Please see the README in this repository for the requirements of this lab exercise

def main():
    while True:
        operand_1 = int(input("Enter your first operand:"))
        operand_2 = int(input("Enter your second operand:"))
        operator = input("Enter your desired operator (+, -,x):")

        def addition(x,y):
            return x+y

        def subtraction(x,y):
            return x-y

        def multiplication(x,y):
            return x*y

        print("The result of your calculation is: ", end="")

        if operator == "+":
            print(addition(operand_1, operand_2))
        elif operator == "-":
            print(subtraction(operand_1, operand_2))
        elif operator == "x":
            print(multiplication(operand_1, operand_2))

        continue_calculation = input("Do you want to continue calculating? (y/n):")

        if continue_calculation == "n":
            print("Goodbye!")
            break   


if __name__ == '__main__':

    main()




# Woochan Jung
# woochanj@uci.edu
# 43487350
