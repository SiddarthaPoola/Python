#Swapping Using XOR Operation
a = 10
b = 20

print("Before Swapping")
print("a =", a)
print("b =", b)

# Swapping using XOR
a = a ^ b
b = a ^ b
a = a ^ b

print("After Swapping")
print("a =", a)
print("b =", b)