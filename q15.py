N = int(input("Enter a positive integer N: "))

sumofsquares = sum(i ** 2 for i in range(1, N + 1))
print("Sum of squares:", sumofsquares)