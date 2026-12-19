import math

history = []

class NegativeSqrtError(Exception):
    pass

while True:
    print("\n1.Add  2.Subtract  3.Multiply")
    print("4.Divide  5.Power  6.Square Root")
    print("7.Log  8.Sin  9.Exit")

    ch = int(input("Enter choice: "))

    if ch == 9:
        break

    try:
        if ch == 6:
            a = float(input("Enter number: "))
            if a < 0:
                raise NegativeSqrtError("Negative square root!")
            result = math.sqrt(a)

        elif ch == 7:
            a = float(input("Enter number: "))
            result = math.log(a)

        elif ch == 8:
            a = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(a))

        else:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if ch == 1:
                result = a + b
            elif ch == 2:
                result = a - b
            elif ch == 3:
                result = a * b
            elif ch == 4:
                result = a / b
            elif ch == 5:
                result = a ** b
            else:
                print("Invalid choice")
                continue

    except ValueError:
        print("Invalid input!")

    except ZeroDivisionError:
        print("Cannot divide by zero!")

    except OverflowError:
        print("Number is too large!")

    except NegativeSqrtError as e:
        print(e)

    except Exception as e:
        print("Error:", e)

    else:
        print("Result:", result)
        history.append(result)

    finally:
        print("Calculation completed.")

print("Calculation History:", history)
