# Extended Euclidean Algorithm

## 1. What is the Extended Euclidean Algorithm?

The Extended Euclidean Algorithm is an extension of the normal Euclidean Algorithm.

While the normal Euclidean Algorithm calculates the greatest common divisor (GCD) of two integers, the extended version also finds two integer coefficients, `x` and `y`, that satisfy the equation:

$$
ax + by = \gcd(a,b)
$$

These coefficients are useful because they allow us to calculate modular inverses, which are important in modern cryptography.

## 2. How Does It Work?

The algorithm uses repeated division, just like the normal Euclidean Algorithm. However, instead of only calculating the remainders, it works backwards through the calculations to express the GCD as a combination of the original two numbers.

### Example

Find the GCD of 48 and 18.

**Step 1: Apply the Euclidean Algorithm**

$$
48 = 18(2) + 12
$$

$$
18 = 12(1) + 6
$$

$$
12 = 6(2) + 0
$$

Therefore:

$$
\gcd(48,18) = 6
$$

**Step 2: Work backwards**

From the second equation:

$$
6 = 18 - 12
$$

From the first equation:

$$
12 = 48 - 18(2)
$$

Substitute:

$$
6 = 18 - (48 - 18(2))
$$

Simplify:

$$
6 = 3(18) - 48
$$

Therefore:

$$
48(-1) + 18(3) = 6
$$

The coefficients are:

$$
x = -1,\quad y = 3
$$

## 3. Difference Between the Two Algorithms

| Euclidean Algorithm | Extended Euclidean Algorithm |
|---|---|
| Calculates the GCD | Calculates the GCD and coefficients |
| Uses repeated division | Uses repeated division and back-substitution |
| Returns one value | Returns three values: GCD, x and y |
| Determines whether two numbers are coprime | Can also calculate modular inverses |

## 4. My Implementation

I implemented the Extended Euclidean Algorithm in Python to calculate the GCD and the coefficients `x` and `y`.

[View my Python implementation](../Projects/01-number-theory-toolkit/src/extended_gcd.py)

## 5. Testing

I tested my implementation using different pairs of integers.

| a | b | Expected GCD |
|---|---|---|
| 48 | 18 | 6 |
| 120 | 35 | 5 |
| 99 | 78 | 3 |
| 240 | 46 | 2 |

I also checked that the returned coefficients satisfied:

$$
ax + by = \gcd(a,b)
$$

## 6. What I Learned

The Extended Euclidean Algorithm builds upon the normal Euclidean Algorithm by finding coefficients that express the GCD as a linear combination of the original numbers.

I learned that the algorithm does not simply calculate the GCD; it also provides information that can be used in other mathematical operations.

One particularly important application is finding modular inverses. These are essential in RSA because they are used during the generation of the private key.

## 7. Questions for Further Research

- What exactly is a modular inverse?
- Why do modular inverses only exist when two numbers are coprime?
- How does the Extended Euclidean Algorithm calculate modular inverses?
- How are modular inverses used in RSA?