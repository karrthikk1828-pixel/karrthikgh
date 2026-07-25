def is_palindrome_number(n: int) -> bool:
    s = str(n)
    return s == s[::-1]

def main() -> None:
    try:
        value = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return
    if is_palindrome_number(value):
        print(f"{value} is a palindrome number.")
    else:
        print(f"{value} is not a palindrome number.")

if __name__ == "__main__":
    main()
