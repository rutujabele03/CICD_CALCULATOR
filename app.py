from calculator import add,subtract,multiply,divide

def main():
    print("Calculator : ")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    option = int(input("Choose the number(1-4) : "))
    a = float(input("Enter first number: "))
    b = float(input("Enter second number : "))
    
    if option == 1:
        print(f"Addition of {a} and {b} : ",add(a,b))
    elif option == 2:
        print(f"Substraction of {a} and {b} : ",subtract(a,b))
    elif option == 3:
        print(f"Multiplication of {a} and {b} : ",multiply(a,b))
    elif option == 4:
        print(f"Division of {a} and {b} : ",divide(a,b))
    else:
        print("Invalid option!! Choose between 1 to 4")
        
if __name__ == "__main__":
    main()
    
    