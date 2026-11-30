# Modular Inverses

## 1. What is a Modular Inverse?

A modular inverse is an integer that, when multiplied by another integer, produces a remainder of 1 when divided by a given modulus.

Mathematically, the modular inverse of `a` modulo `m` is a value `x` that satisfies:

$$
ax \equiv 1 \pmod m
$$

The value `x` is known as the modular inverse of `a` modulo `m`.

## 2. How Does It Work?

To find a modular inverse, we need to find a number that produces a remainder of 1 after multiplication and division by the modulus.

### Example

Find the modular inverse of 3 modulo 7.

We need to find an integer `x` satisfying:

$$
3x \equiv 1 \pmod 7
$$

Try multiplying 3 by different integers:

| x | 3 × x | Remainder modulo 7 |
|---|---|---|
| 1 | 3 | 3 |
| 2 | 6 | 6 |
| 3 | 9 | 2 |
| 4 | 12 | 5 |
| 5 | 15 | 1 |

Therefore:

$$
3^{-1} \equiv 5 \pmod 7
$$

This is because:

$$
3 \times 5 = 15
$$

And:

$$
15 \mod 7 = 1
$$

## 3. When Do Modular Inverses Exist?

A modular inverse only exists when the number and modulus are coprime.

This means their greatest common divisor must equal 1:

$$
\gcd(a,m)=1
$$

For example:

- 3 modulo 7 has an inverse because gcd(3,7) = 1.
- 4 modulo 8 does not have an inverse because gcd(4,8) = 4.

If the GCD is greater than 1, there is no integer that can satisfy the modular inverse equation.

## 4. Connection to the Extended Euclidean Algorithm

The Extended Euclidean Algorithm can be used to calculate modular inverses.

Previously, I learned that the algorithm finds coefficients `x` and `y` satisfying:

$$
ax+my=\gcd(a,m)
$$

When `a` and `m` are coprime:

$$
ax+my=1
$$

Rearranging this into modular arithmetic gives:

$$
ax \equiv 1 \pmod m
$$

Therefore, `x` is the modular inverse of `a` modulo `m`.

This means the Extended Euclidean Algorithm provides an efficient method of calculating modular inverses without having to test every possible integer.

## 5. My Implementation

I implemented a modular inverse calculator in Python using the Extended Euclidean Algorithm.

[View my Python implementation](../Projects/01-number-theory-toolkit/src/modular_inverse.py)

The program:
- Takes an integer and a modulus as inputs.
- Checks whether the two numbers are coprime.
- Calculates the modular inverse if one exists.
- Explains when a modular inverse does not exist.

## 6. Testing

I tested my implementation using different values.

| a | Modulus | Expected Inverse |
|---|---|---|
| 3 | 7 | 5 |
| 5 | 11 | 9 |
| 7 | 13 | 2 |
| 4 | 8 | No inverse |
| 6 | 15 | No inverse |

I also verified that each calculated inverse satisfied:

$$
ax \mod m = 1
$$

## 7. What I Learned

Modular inverses are an important part of modular arithmetic because they allow multiplication to be reversed within a modular system.

I learned that modular inverses do not always exist. Their existence depends on whether the original number and modulus are coprime.

I also discovered that the Extended Euclidean Algorithm provides an efficient way of calculating modular inverses by finding the coefficients of a linear combination.

This connects my previous work on GCD and the Extended Euclidean Algorithm to a practical cryptographic application.

Modular inverses are particularly important in RSA, where they are used to calculate the private exponent during key generation.

## 8. Questions for Further Research

- Why does RSA require a modular inverse when generating its private key?
- How does Euler's totient function relate to modular inverses?
- Why is the private exponent in RSA calculated using modular arithmetic?
- Can modular inverses be used in other cryptographic algorithms?