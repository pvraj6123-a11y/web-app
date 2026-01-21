def factorial_recursive(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    if n in (0, 1):
        return 1
    return n * factorial_recursive(n - 1)


def factorial_loop(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci_recursive(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_series_loop(count):
    if count < 0:
        raise ValueError("count must be >= 0")
    series = []
    a, b = 0, 1
    for _ in range(count):
        series.append(a)
        a, b = b, a + b
    return series


def main():
    print("1. Factorial")
    print("2. Fibonacci")
    choice = input("Choose (1/2): ").strip()

    if choice == "1":
        n = int(input("Enter n: "))
        print("Factorial (recursion):", factorial_recursive(n))
        print("Factorial (loop):", factorial_loop(n))
    elif choice == "2":
        count = int(input("Enter how many terms: "))
        if count == 0:
            print([])
            return
        print("Fibonacci series (loop):", fibonacci_series_loop(count))
        n = int(input("Enter n to get nth fibonacci (recursion): "))
        print(f"Fibonacci({n}) (recursion):", fibonacci_recursive(n))
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
