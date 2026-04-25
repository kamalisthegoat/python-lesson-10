num = int(input("enter number: "))
binary = "                                 "

while num > 0:
    binary = str(num % 2) + binary
    num = num // 2

print("the binary version of this number is: ", binary)