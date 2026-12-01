# Prime Factorisation

## 1. What Is Prime Factorisation?

Prime factorisation is the process of expressing a composite integer as a product of prime numbers.

For example, the prime factorisation of 60 is:

$$
60 = 2 \times 2 \times 3 \times 5
$$

This can also be written using powers:

$$
60 = 2^2 \times 3 \times 5
$$

The numbers 2, 3 and 5 are the prime factors of 60.

## 2. Fundamental Theorem of Arithmetic

The Fundamental Theorem of Arithmetic states that every integer greater than 1 can be expressed as a product of prime numbers in exactly one way, apart from the order of the factors.

For example:

$$
84 = 2^2 \times 3 \times 7
$$

Regardless of the method used, the prime factorisation of 84 will always produce the same prime factors.

This is an important mathematical property because it means every composite integer has a unique prime factorisation.

## 3. How Does Prime Factorisation Work?

One method of finding the prime factors of a number is trial division.

Trial division repeatedly checks whether a number is divisible by smaller integers.

### Example: Factorising 60

Start with the smallest prime number, 2.

$$
60 \div 2 = 30
$$

Continue dividing by 2:

$$
30 \div 2 = 15
$$

15 is no longer divisible by 2, so move to the next prime number, 3.

$$
15 \div 3 = 5
$$

5 is prime, so the process is complete.

Therefore:

$$
60 = 2^2 \times 3 \times 5
$$

## 4. Trial Division Algorithm

The basic trial division algorithm checks possible divisors until the number has been completely factorised.

Although this approach works, it can become inefficient when dealing with larger numbers because it may perform many unnecessary checks.

## 5. Optimised Trial Division

An optimisation is to only check potential factors up to the square root of the remaining number.

This works because if a composite number has a factor greater than its square root, it must also have a corresponding factor smaller than its square root.

Therefore, if no factor is found up to the square root, the remaining number must itself be prime.

This reduces the number of calculations required compared to checking every possible divisor.

## 6. Comparing the Algorithms

| Basic Trial Division | Optimised Trial Division |
|---|---|
| Checks possible divisors up to the remaining number | Checks possible divisors up to its square root |
| Performs more unnecessary checks | Reduces unnecessary checks |
| Less efficient for larger inputs | More efficient for larger inputs |
| Can take longer as the input increases | Generally requires fewer iterations |

Both algorithms produce the same prime factorisation, but their computational efficiency differs.

## 7. My Implementation

I implemented two prime factorisation algorithms in Python:

1. Basic trial division.
2. Optimised trial division using the square root of the remaining number.

[View my Python implementation](../Projects/01-number-theory-toolkit/src/factorisation.py)

## 8. Experiment

I measured the execution time of both algorithms using different input values.

The purpose of this experiment was to investigate how their performance changes as the numbers become larger.

### Results

| Number | Expected Prime Factorisation | Basic Algorithm Time | Optimised Algorithm Time |
|---|---|---|---|
| 60 | 2² × 3 × 5 | | |
| 120 | 2³ × 3 × 5 | | |
| 315 | 3² × 5 × 7 | | |
| 1024 | 2¹⁰ | | |
| 8051 | 83 × 97 | | |
| 10403 | 101 × 103 | | |

### Analysis

[Explain which algorithm was faster and how the difference changed as the input numbers increased.]

[Consider why checking only up to the square root reduces the number of calculations.]

[Investigate whether the structure of the number, particularly its smallest prime factor, affects the execution time.]

## 9. What I Learned

[Explain what you learned from implementing and comparing the two algorithms.]

Consider:

- Why every composite number has a prime factorisation.
- Why trial division becomes computationally expensive.
- How the square root optimisation improves efficiency.
- Why some numbers are more difficult to factorise than others.

## 10. Relevance to Cryptography

Prime factorisation is particularly important in modern cryptography because it is closely related to the security of RSA.

RSA uses two large prime numbers to generate its public and private keys.

Multiplying two large primes together is relatively straightforward. However, recovering the original prime factors from their product becomes extremely difficult when sufficiently large primes are used.

This is known as the integer factorisation problem.

The difficulty of this problem is one of the mathematical foundations behind RSA's security.

## 11. Questions for Further Research

- Why does the difficulty of factorisation increase as numbers become larger?
- Why are products of two large primes particularly interesting in RSA?
- What is the difference between trial division and more advanced factorisation algorithms?
- How large are the numbers used in modern RSA?
- Could quantum computers make prime factorisation significantly easier?