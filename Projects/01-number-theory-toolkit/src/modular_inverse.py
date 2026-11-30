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

    if old_r < 0:
        old_r, old_x, old_y = -old_r, -old_x, -old_y

    return old_r, old_x, old_y


def mod_inverse(a, m):
    """Return the inverse of a modulo m, or None if it doesn't exist."""
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        return None
    return x % m


def main():
    a = int(input("Enter a number a: "))
    m = int(input("Enter a modulus m: "))

    if m <= 0:
        print("The modulus must be a positive integer.")
        return

    g, x, y = extended_gcd(a, m)
    print(f"GCD({a}, {m}) = {g}")

    if g == 1:
        inv = x % m
        print(f"{a} and {m} are coprime, so an inverse exists.")
        print(f"The inverse of {a} mod {m} is {inv}.")
        print(f"Check: ({a} * {inv}) mod {m} = {(a * inv) % m}")
    else:
        print(f"{a} and {m} are not coprime (their GCD is {g}, not 1).")
        print(f"No modular inverse of {a} mod {m} exists.")


if __name__ == "__main__":
    main()