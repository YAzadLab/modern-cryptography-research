import math
import time


def is_prime_basic(n):
    """Algorithm 1: check every divisor from 2 to n-1."""
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True


def is_prime_optimised(n):
    """Algorithm 2: only check divisors up to sqrt(n)."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = math.isqrt(n)
    for d in range(3, limit + 1, 2):
        if n % d == 0:
            return False
    return True


def time_it(func, n):
    start = time.perf_counter()
    result = func(n)
    elapsed = time.perf_counter() - start
    return result, elapsed


def main():
    n = int(input("Enter an integer: "))

    r1, t1 = time_it(is_prime_basic, n)
    r2, t2 = time_it(is_prime_optimised, n)

    print(f"\nAlgorithm 1 (basic):     {n} is {'prime' if r1 else 'not prime'}  ({t1:.6f} s)")
    print(f"Algorithm 2 (optimised): {n} is {'prime' if r2 else 'not prime'}  ({t2:.6f} s)")

    if t2 > 0:
        print(f"Optimised version was about {t1 / t2:.1f}x faster.")


if __name__ == "__main__":
    main()