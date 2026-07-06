def decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@decorator
def hello():
    print("Hello")

hello()


num = int(input("Enter number: "))

fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial is:", fact)