class MathOperations:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b
    
    @staticmethod
    def is_even(n):
        return n % 2 == 0

a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))
print(f"{a} + {b} = {MathOperations.add(a, b)}")
print(f"{a} * {b} = {MathOperations.multiply(a, b)}")
print(f"{a} чётное? {MathOperations.is_even(a)}")