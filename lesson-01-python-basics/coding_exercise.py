"""Coding exercise: user input and f-strings.

Get name and age from user, then display a message.
"""


def get_user_info() -> tuple[str, int]:
    """Get name and age from user input."""
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    return name, age


def display_user_message(name: str, age: int) -> None:
    """Display message with f-strings and show data types."""
    # Display message using f-string
    print(f"Hello {name}, next year you'll be {age + 1} years old!")
    
    # Bonus: print the data types
    print(f"\nData types:")
    print(f"  name type: {type(name)}")
    print(f"  age type: {type(age)}")


def main() -> None:
    """Run the exercise."""
    print("=" * 60)
    print("Coding Exercise: User Input and F-strings")
    print("=" * 60)
    print()
    
    try:
        name, age = get_user_info()
        display_user_message(name, age)
    except ValueError:
        print("Error: Please enter a valid integer for age.")
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")


if __name__ == "__main__":
    main()

