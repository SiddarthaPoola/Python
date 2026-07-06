class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    pass

d = Dog()
d.sound()

try:
    a = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")