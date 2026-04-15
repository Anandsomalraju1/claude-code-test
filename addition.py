def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def main():
    print("Python Addition Calculator")
    print("-" * 30)

    try:
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))
        result = add(a, b)
        print(f"Result: {a} + {b} = {result}")
    except ValueError:
        print("Invalid input. Please enter numeric values.")


if __name__ == "__main__":
    main()
