class Calculator:
    def __init__(self, a=None, b=None):
        self.a = a
        self.b = b
        self.history = []

    def add(self):
        result = self.a + self.b
        self.history.append(f"the addition of {self.a} and {self.b} is {result}")
        return result

    def sub(self):
        result = self.a - self.b
        self.history.append(f"the subtraction of {self.a} and {self.b} is {result}")
        return result

    def mul(self):
        result = self.a * self.b
        self.history.append(f"the multiplication of {self.a} and {self.b} is {result}")
        return result

    def div(self):
        result = self.a / self.b
        self.history.append(f"the division of {self.a} and {self.b} is {result}")
        return result

    def cube(self):
        result = self.a ** 3
        self.history.append(f"the cube of {self.a} is {result}")
        return result

    def square(self):
        result = self.a ** 2
        self.history.append(f"the square of {self.a} is {result}")
        return result

    def square_root(self):
        result = self.a ** 0.5
        self.history.append(f"the square root of {self.a} is {result}")
        return result

    def show_history(self):
        if not self.history:
            print("No history yet\n")
        else:
            print("\nCalculation history:")
            for entry in self.history:
                print(entry)
            print("\n")

    def get_last_result(self):
        """Extracts numeric result from the last history entry."""
        if not self.history:
            return None
        try:
            return float(self.history[-1].split(" ")[-1])
        except ValueError:
            return None


obj = Calculator()

while True:
    print('''Select an operation:
    1. Addition
    2. Subtract
    3. Multiply
    4. Divide
    5. Cube
    6. Square
    7. Square Root
    8. History
    9. Perform an operation on previous result
    10. Exit
    ''')

    choice = int(input("Enter your choice: "))

    if choice == 10:
        print("Goodbye!")
        break

    elif choice == 8:
        obj.show_history()
        continue

    elif choice in [1, 2, 3, 4]:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        obj.a, obj.b = a, b

    elif choice in [5, 6, 7]:
        a = float(input("Enter a number: "))
        obj.a = a

    elif choice == 9:
        last_result = obj.get_last_result()
        if last_result is None:
            print("No previous result found!\n")
            continue

        print(f"Last result was: {last_result}")
        print('''Select operation with previous result:
        1. Add
        2. Subtract
        3. Multiply
        4. Divide
        ''')
        sub_choice = int(input("Enter your choice: "))
        new_num = float(input("Enter new number: "))

        obj.a, obj.b = last_result, new_num

        if sub_choice == 1:
            print("Result:", obj.add())
        elif sub_choice == 2:
            print("Result:", obj.sub())
        elif sub_choice == 3:
            print("Result:", obj.mul())
        elif sub_choice == 4:
            print("Result:", obj.div())
        else:
            print("Invalid operation choice!")
        continue

    else:
        print("Invalid choice\n")
        continue

    # Perform normal operation
    if choice == 1:
        print("Result:", obj.add())
    elif choice == 2:
        print("Result:", obj.sub())
    elif choice == 3:
        print("Result:", obj.mul())
    elif choice == 4:
        print("Result:", obj.div())
    elif choice == 5:
        print("Result:", obj.cube())
    elif choice == 6:
        print("Result:", obj.square())
    elif choice == 7:
        print("Result:", obj.square_root())
