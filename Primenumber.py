n = int(input("Enter the number: "))

i = 2
is_prime = True

while i<n:
     if n % i == 0:
        is_prime = False
        break
        i+=1

if n < 2:
    is_prime = False

if is_prime:
    print(n, "is a Prime number")
else:
    print(n, "is NOT a Prime number")