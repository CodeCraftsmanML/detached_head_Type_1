from coding.add import addition 
from coding.sub import subtraction
from coding.mul import multiplication
from coding.true_div import true_division
from coding.floor_div import floor_division

def main():
    n1 = int(input("Enter The First Number : "))
    n2 = int(input("Enter The Second Number : "))

    operation = int(input("1. Addition\n2. Subtraction\n3. Multiplication\n4. True Division\n5. Floor Division\n")) 

    if operation == 1:
        print(f"{n1} + {n2} = {addition(n1, n2)}")

    elif operation == 2:
        print(f"{n1} - {n2} = {subtraction(n1, n2)}")

    elif operation == 3:
        print(f"{n1} * {n2} = {multiplication(n1, n2)}")

    elif operation == 4:
        print(f"{n1} / {n2} = {true_division(n1, n2)}")

    elif operation == 5:
        print(f"{n1} // {n2} = {floor_division(n1, n2)}")

    else:
        print("Invalid Input")
        
if __name__ == "__main__":
    main() 