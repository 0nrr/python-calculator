# ANSI color codes for terminal output

red = "\033[91m"
green = "\033[92m"
yellow = "\033[93m"
blue = "\033[94m"
reset = "\033[0m"   # Reset to default color

def calculator():
    # Main calculator function that contains all operations and the main loop

    def add(n1, n2):
        # Returns the sum of two numbers
        return n1 + n2

    def subtract(n1, n2):
        # Returns the difference between two numbers
        return n1 - n2

    def multiply(n1, n2):
        # Returns the product of two numbers
        return n1 * n2

    def divide(n1, n2):
        # Returns the division of two numbers
        return n1 / n2
    
    # Keep the calculator running until user exits
    while True:

        # Display available operations to the user
        print(f"{blue}Select operation.{reset}")
        print(f"{yellow}1.Add{reset}")
        print(f"{yellow}2.Subtract{reset}")
        print(f"{yellow}3.Multiply{reset}")
        print(f"{yellow}4.Divide{reset}")

        # Get user choice
        gg = input("Enter choice(1/2/3/4): ")

        if gg == "1":
            n1 = input("Enter number one: ")
            n2 = input("Enter number two: ")

            if "." in n1 and "." in n2:
                print(f"{green}The result is: {add(float(n1), float(n2))}{reset}")

            else:
                print(f"{green}The result is: {add(int(n1), int(n2))}{reset}")

        elif gg == "2":
            n1 = input("Enter number one: ")
            n2 = input("Enter number two: ")
            if "." in n1 and "." in n2:
                print(f"{green}The result is: {subtract(float(n1), float(n2)):.2f}{reset}")
            else:
                print(f"{green}The result is: {subtract(int(n1), int(n2))}{reset}")

        elif gg == "3":
            n1 = input("Enter number one: ")
            n2 = input("Enter number two: ")
            if "." in n1 and "." in n2:
                print(f"{green}The result is: {multiply(float(n1), float(n2))}{reset}")
            else:
                print(f"{green}The result is: {multiply(int(n1), int(n2))}{reset}")

        elif gg == "4":
            n1 = input("Enter number one: ")
            n2 = input("Enter number two: ")
            if "." in n1 and "." in n2:
                print(f"{green}The result is: {divide(float(n1), float(n2))}{reset}")
            else:
                print(f"{green}The result is: {divide(int(n1), int(n2))}{reset}")
        else:
            print(f"{red}Invalid choice! Please select 1, 2, 3, or 4{reset}")

# Run the calculator
calculator()