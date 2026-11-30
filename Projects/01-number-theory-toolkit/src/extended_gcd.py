def extended_gcd(a, b):
    """Return (gcd, x, y) such that a*x + b*y = gcd(a, b)."""
    old_r, r = a, b
    old_x, x = 1, 0
    old_y, y = 0, 1

    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y

    # Normalise so the GCD is non-negative
    if old_r < 0:
        old_r, old_x, old_y = -old_r, -old_x, -old_y

    return old_r, old_x, old_y


def main():
    a = int(input("Enter the first integer: "))
    b = int(input("Enter the second integer: "))

    g, x, y = extended_gcd(a, b)

    print(f"GCD({a}, {b}) = {g}")
    print(f"x = {x}, y = {y}")
    print(f"Check: {a}*({x}) + {b}*({y}) = {a * x + b * y}")


if __name__ == "__main__":
    main()