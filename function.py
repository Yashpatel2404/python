class StarPattern:
    def __init__(self):
        print("welcome to a pattern world")
    def left_triangle(self, rows):
        """
        this function is a call left_triangle
        """
        for i in range(1, rows + 1):
            print("*" * i)

    def right_triangle(self, rows):
        """
        this function is a call right_triangle
        """
        for i in range(1, rows + 1):
            print(" " * (rows - i) + "*" * i)

    def pyramid(self, rows):
        """
        this function is a call pyramid
        """
        for i in range(1, rows + 1):
            print(" " * (rows - i) + "*" * (2 * i - 1))

    def inverted_pyramid(self, rows):
        """
        this function is a call inverted_pyramid
        """
        for i in range(rows, 0, -1):
            print(" " * (rows - i) + "*" * (2 * i - 1))

    def dimond(self, rows):
        """
        this function is a call dimond
        """
        for i in range(1, rows + 1):
            print(" " * (rows - i) + "*" * (2 * i - 1))

        for i in range(rows, 0, -1):
            print(" " * (rows - i) + "*" * (2 * i - 1))


def pattern():
    pattern = StarPattern()
    print("Choose a star pattern:")
    print("1. Left Triangle")
    print("2. Right Triangle")
    print("3. Pyramid")
    print("4. Inverted Pyramid")
    print("5. dimond")

    choice = int(input("Enter your choice (1-5): "))
    rows = int(input("Enter number of rows: "))

    if choice == 1:
        pattern.left_triangle(rows)
    elif choice == 2:
        pattern.right_triangle(rows)
    elif choice == 3:
        pattern.pyramid(rows)
    elif choice == 4:
        pattern.inverted_pyramid(rows)
    elif choice == 5:
        pattern.dimond(rows)
    else:
        print("Invalid choice!")


pattern()
