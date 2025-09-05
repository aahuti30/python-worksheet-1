a = float(input("Enter the length of first side : "))
b = float(input("Enter the length of second side : "))
c = float(input("Enter the  length of third side : "))

if (a + b > c) and (a + c > b) and (b + c > a):
    print("Yes, a triangle can be formed ")
else:
    print("No, a triangle cant be formed")