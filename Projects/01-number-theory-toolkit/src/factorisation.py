import math
import time


def factorise_basic(n):
    """Algorithm 1: trial division, testing every candidate d until n is fully reduced."""
    factors = []
    d = 2
    while n > 1:
        if n % d == 0:
            factors.append(d)
            n //= d          # keep d, it may divide again
        else:
            d += 1
    return factors


def factorise_optimised(n):
    """Algorithm 2: only test candidates up to sqrt of the remaining number."""
    factors = []

    # Handle 2 separately so the main loop can skip even numbers
    while n % 2 == 0:
        factors.append(2)
        n //= 2

    d = 3
    while d * d <= n:        # sqrt bound is re-evaluated as n shrinks
        if n % d == 0:
            factors.append(d)
            n //= d
        else:
            d += 2
    
    if n > 1:                # whatever is left has no factor <= sqrt, so it is prime
        factors.append(n)
    return factors


def time_it(func, n):
    start = time.perf_counter()
    result = func(n)
    return result, time.perf_counter() - start


def format_factors(n, factors):
    return f"{n} = " + " x ".join(map(str, factors))


def main():
    n = int(input("Enter an integer (2 or greater): "))
    if n < 2:
        print("Please enter an integer of at least 2.")
        return

    f1, t1 = time_it(factorise_basic, n)
    f2, t2 = time_it(factorise_optimised, n)

    print(f"\nAlgorithm 1 (basic):     {format_factors(n, f1)}  ({t1:.6f} s)")
    print(f"Algorithm 2 (optimised): {format_factors(n, f2)}  ({t2:.6f} s)")
    print(f"Results match: {f1 == f2}")

    if t2 > 0:
        print(f"Optimised version was about {t1 / t2:.1f}x faster.")


if __name__ == "__main__":
    main()