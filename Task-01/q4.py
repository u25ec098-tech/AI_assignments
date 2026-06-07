while True:
    string = input("Please enter a number: ")
    try:

        number = float(string) 
        break
    
    except ValueError:
        print("Invalid input. Please enter a number.")

square = number * number;

print(f"Square of given number is: {square}")