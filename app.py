from coding.add import addition 
from coding.sub import subtraction

def main():
    n1 = int(input("Enter The First Number : "))
    n2 = int(input("Enter The Second Number : "))

    operation = int(input("1. Addition\n2. Subtraction\n")) 

    if operation == 1:
        print(f"{n1} + {n2} = {addition(n1, n2)}")
    elif operation == 2:
        print(f"{n1} - {n2} = {subtraction(n1, n2)}")
    else:
        print(f"Invalid Input") 
        
if __name__ == "__main__":
    main() 