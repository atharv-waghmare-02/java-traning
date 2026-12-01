class Calculator:
    
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    
    def add(self):
        print(self.a + self.b)

    def subtract(self):
        print(self.a - self.b)

    def multiply(self):
        print(self.a * self.b)

    def divide(self):
        if self.add != 0:
            print(self.a / self.b)
        else:
            print("Error: Division by zero is not allowed.")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
calc = Calculator(a, b)
calc.add()
calc.subtract()
calc.multiply()
calc.divide()
