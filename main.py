"""A tiny greeting program."""


def main():
    name = input("What is your name? ").strip() or "friend"
    print(f"Hello, {name}!")


if __name__ == "__main__":
    main()
