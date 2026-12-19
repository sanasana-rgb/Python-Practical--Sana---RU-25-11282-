import math

while True:
    print("\n1. Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Number Pyramid")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number: "))
        prime = True
        for i in range(2, n):
            if n % i == 0:
                prime = False
                break
        print("Prime" if n > 1 and prime else "Not Prime")

    elif ch == 2:
        n = int(input("Enter number: "))
        s = str(n)
        total = sum(int(i) ** len(s) for i in s)
        print("Armstrong" if total == n else "Not Armstrong")
        print("Palindrome" if s == s[::-1] else "Not Palindrome")

    elif ch == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd != 0 else 0
        print("GCD =", gcd)
        print("LCM =", lcm)

    elif ch == 4:
        n = int(input("Enter rows: "))
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 5:
        break

    else:
        print("Invalid choice")
        continue
