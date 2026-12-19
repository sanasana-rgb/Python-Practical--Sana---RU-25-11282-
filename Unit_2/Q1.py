operations = 0

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def add(a, b=0):
    global operations
    operations += 1
    return a + b

print("Factorial:", factorial(5))
print("Fibonacci:", end=" ")
for i in range(6):
    print(fibonacci(i), end=" ")

print("\nAddition:", add(10, b=20))

nums = list(map(int, input("\nEnter numbers separated by space: ").split()))

clean = list(filter(lambda x: x >= 0, nums))
evens = list(filter(lambda x: x % 2 == 0, clean))
squared = list(map(lambda x: x ** 2, evens))
discounted = list(map(lambda x: x * 0.9, clean))

print("Original:", nums)
print("Without negatives:", clean)
print("Even numbers:", evens)
print("Squared:", squared)
print("After 10% discount:", discounted)
print("Operations:", operations)
