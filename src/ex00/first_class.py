class Must_Read:
    with open("data.csv", "r") as f:
        print(f.read(), end="")


def main():
    Must_Read


if __name__ == "__main__":
    main()
