from coding.add import addition 
from coding.sub import subtraction
from coding.mul import multiplication
from coding.true_div import true_division
from coding.floor_div import floor_division
from coding.mod import modulus
from coding.exp import exponential

def main():
    n1 = int(input("Enter The First Number : "))
    n2 = int(input("Enter The Second Number : "))

    operation = int(input(
        "1. Addition\n"
        "2. Subtraction\n"
        "3. Multiplication\n"
        "4. True Division\n"
        "5. Floor Division\n"
        "6. Modulus\n"
        "7. Exponential\n"
    ))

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

    elif operation == 6:
        print(f"{n1} % {n2} = {modulus(n1, n2)}")

    elif operation == 7:
        print(f"{n1} ** {n2} = {exponential(n1, n2)}")
    
    else:
        print("Invalid Input")
        
if __name__ == "__main__":
    main() 