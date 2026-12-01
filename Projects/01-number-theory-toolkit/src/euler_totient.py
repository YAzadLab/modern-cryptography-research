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


def gcd(a, b):
    """Thin wrapper: we only need the GCD, not x and y."""
    return extended_gcd(a, b)[0]


def euler_phi(n):
    """Count the integers k in 1..n with gcd(k, n) == 1."""
    if n < 1:
        raise ValueError("n must be a positive integer")
    count = 0
    for k in range(1, n + 1):
        if gcd(k, n) == 1:
            count += 1
    return count


def main():
    n = int(input("Enter a positive integer n: "))
    if n < 1:
        print("n must be a positive integer.")
        return

    coprime = [k for k in range(1, n + 1) if gcd(k, n) == 1]
    print(f"phi({n}) = {euler_phi(n)}")

    if n <= 50:
        print(f"Numbers coprime to {n}: {coprime}")


if __name__ == "__main__":
    main()