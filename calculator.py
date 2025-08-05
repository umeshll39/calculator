def  add(x, y):
    return x + y 

def  subtract(x, y):
    return x - y

def  multiplication(x, y):
    return x * y

def  divide(x, y):
    if y == 0:
        return "error! cannot divide by zero."
    return x / y

def calculator():
    print("welcome to the CLI calculator")
    print("Select opration:")
    print("1. add")
    print("2. subtract")
    print("3. multiplication")
    print("4. divide")
    print("5. exit")
    while True:
        choice = input("enter your choice (1/2/3/4/5): ")
        
        if choice == '5':
            print("exiting the calculator. Goodbye")
            break
        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("enter first number: "))
                num2 = float(input("enter second number: "))
            except ValueError:
                print("Invalid input! Please enter numeric values.")
                continue
            if choice == '1':
                print("Result:", add(num1, num2))
            elif  choice == '2':
                print("Result:", subtract(num1, num2))
            elif  choice == '3':
                 print("Result:", multiplication(num1, num2)) 
            elif choice == '4':
                print("Result:", divide(num1, num2))
        else:
            print("Invalid choice. Please select from 1 to 5.")

if __name__=="__main__":
    calculator()                          

