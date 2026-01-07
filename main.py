"""
Main entry point for the Python application.
"""


def greet(name: str = "World") -> str:
    """Greet a person by name."""
    return f"Hello, {name}!"


def main():
    """Main function to run the application."""
    print(greet("Graphite Learner"))
    print("Welcome to your Python project!")


if __name__ == "__main__":
    main()
