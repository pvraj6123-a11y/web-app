def rectangle_area(l, w):
    return l * w


def circle_area(r):
    pi = 3.141592653589793
    return pi * r * r


def triangle_area(b, h):
    return 0.5 * b * h


def main():
    shapes = ["rectangle", "circle", "triangle"]

    print("Choose a shape to calculate area:")
    for i, shape in enumerate(shapes, start=1):
        print(f"{i}. {shape}")

    choice = input("Enter choice (1/2/3 or name): ").strip().lower()

    if choice in {"1", "rectangle"}:
        l = float(input("Enter length: "))
        w = float(input("Enter width: "))
        print(f"Rectangle area = {rectangle_area(l, w)}")
    elif choice in {"2", "circle"}:
        r = float(input("Enter radius: "))
        print(f"Circle area = {circle_area(r)}")
    elif choice in {"3", "triangle"}:
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        print(f"Triangle area = {triangle_area(b, h)}")
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
