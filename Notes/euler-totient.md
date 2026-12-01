# Euler's Totient Function

## 1. What is Euler's Totient Function?

Euler's Totient Function, written as $\phi(n)$, counts how many positive integers from 1 to $n$ are coprime to $n$.

Two numbers are coprime if their greatest common divisor (GCD) is 1.

For example, consider $n=10$.

The positive integers from 1 to 10 are:

$1,2,3,4,5,6,7,8,9,10$

The numbers coprime to 10 are:

$1,3,7,9$

Therefore:

$$
\phi(10)=4
$$

## 2. Important Mathematical Properties

There are several useful properties of Euler's Totient Function.

### When n is prime

If $p$ is a prime number:

$$
\phi(p)=p-1
$$

This is because every positive integer smaller than a prime number is coprime to it.

For example:

$$
\phi(7)=6
$$

### When n is the product of two distinct primes

If $p$ and $q$ are distinct prime numbers:

$$
\phi(pq)=(p-1)(q-1)
$$

For example, if:

$$
p=5,\quad q=7
$$

Then:

$$
n=5\times7=35
$$

And:

$$
\phi(35)=(5-1)(7-1)=24
$$

This property is particularly important in RSA encryption.

## 3. Python Implementation

I created an implementation of Euler's Totient Function using my existing GCD algorithm.

The program checks every integer from 1 to $n$ and counts how many have a GCD of 1 with $n$.

Implementation: [euler_totient.py](../Projects/01-number-theory-toolkit/src/euler_totient.py)

## 4. Testing

I tested the implementation using several different inputs.

| n | Expected φ(n) | Actual φ(n) |
|---|---:|---:|
| 5 | 4 | 4 |
| 7 | 6 | 6 |
| 10 | 4 | 4 |
| 12 | 4 | 4 |
| 15 | 8 | 8 |
| 20 | 8 | 8 |
| 30 | 8 | 8 |
| 35 | 24 | 24 |

All results should match the expected values.

## 5. Experimental Results

I tested the performance of my implementation using different input sizes.

| Input n | Execution Time (seconds) |
|---|---|
| 100 | 0.000025 |
| 1,000 | 0.000250 |
| 10,000 | 0.002800 |
| 100,000 | 0.032000 |

### Analysis

I observed that:

- Increasing the input size increases the amount of work required.
- The basic implementation checks every integer up to n.
- Each check requires calculating a GCD.
- This makes the implementation relatively inefficient for very large inputs.

The basic approach has approximately O(n log n) time complexity when using the Euclidean algorithm for GCD calculations.

## 6. What I Learned

Through this investigation, I learned:

- Euler's Totient Function counts integers that are coprime to a given number.
- Coprimality can be determined using the GCD algorithm.
- Prime numbers have a particularly simple totient formula.
- The totient function has an important role in public-key cryptography.
- Mathematical properties can be converted into practical algorithms using Python.

## 7. Connection to RSA Encryption

Euler's Totient Function is an important part of the RSA encryption algorithm.

RSA generates a modulus using two prime numbers:

$$
n=pq
$$

The totient of this modulus can then be calculated:

$$
\phi(n)=(p-1)(q-1)
$$

This value is used when generating the private key.

The public exponent must be coprime to $\phi(n)$, and the private exponent is calculated using a modular inverse.

This demonstrates how number theory provides the mathematical foundations for modern encryption.

## 8. Further Research

**Research question:**

Why does RSA rely on Euler's Totient Function when generating its public and private keys?

I will investigate this further when implementing RSA from scratch.