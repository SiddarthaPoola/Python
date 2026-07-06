try:
    a = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Done")
    #Exception handling is a programming mechanism used to handle runtime errors gracefully, preventing an application from crashing and allowing developer to manage errors Effectively.