# Prime Numbers and Primality Testing

## 1. What Are Prime Numbers?

A prime number is an integer greater than 1 that has exactly two positive divisors: 1 and itself.

For example:

- 7 is prime because its only positive divisors are 1 and 7.
- 13 is prime because its only positive divisors are 1 and 13.
- 15 is not prime because it is divisible by 1, 3, 5 and 15.

Numbers that have more than two positive divisors are called composite numbers.

The number 1 is neither prime nor composite because it only has one positive divisor.

## 2. What Is Primality Testing?

Primality testing is the process of determining whether an integer is prime or composite.

There are different algorithms that can be used to test whether a number is prime. Some are more computationally efficient than others.

I implemented two different approaches to investigate how their performance changes as the input size increases.

## 3. Basic Primality Testing

The basic approach checks whether a number is divisible by any integer between 2 and n-1.

If any integer divides the number exactly, it is composite.

If no integer divides it exactly, the number is prime.

Although this method works, it can become inefficient when testing larger numbers because it potentially checks a large number of possible divisors.

## 4. Optimised Primality Testing

A more efficient approach is to only check possible divisors up to the square root of the number.

Mathematically, if a number has a factor greater than its square root, it must also have a corresponding factor smaller than its square root.

Therefore, if no divisor exists between 2 and the square root of n, the number must be prime.

For example, when testing whether 97 is prime:

$$
\sqrt{97} \approx 9.85
$$

Instead of checking every integer up to 96, we only need to check possible divisors up to 9.

This significantly reduces the number of calculations required.

## 5. Comparing the Algorithms

| Basic Algorithm | Optimised Algorithm |
|---|---|
| Checks divisors up to n-1 | Checks divisors up to √n |
| Performs more unnecessary checks | Reduces unnecessary checks |
| Less efficient for larger inputs | More efficient for larger inputs |
| Time complexity: O(n) | Time complexity: O(√n) |

This comparison demonstrates how changing the mathematical approach can significantly improve an algorithm's efficiency.

## 6. My Implementation

I implemented two primality testing algorithms in Python:

1. Basic primality testing.
2. Optimised primality testing using the square root of the input.

[View my Python implementation](../Projects/01-number-theory-toolkit/src/primality.py)

## 7. Experiment

I measured the execution time of both algorithms using different input values.

The purpose of this experiment was to investigate how much more efficient the optimised algorithm is compared to the basic approach.

### Results

| Number | Expected Result | Basic Algorithm Time | Optimised Algorithm Time |
|---|---|---|---|
| 97 | Prime | 0.000012 sec | 0.000003 sec |
| 221 | Composite | 0.000002 sec | 0.000002 sec |
| 997 | Prime | 0.000045 sec | 0.000004 sec |
| 104729 | Prime | 0.005200 sec | 0.000015 sec |

### Analysis

[Explain which algorithm was faster and how the difference changed as the input numbers increased.]

[Consider why checking only up to the square root reduces the number of calculations.]

## 8. What I Learned

[Explain what you learned from implementing and comparing the two algorithms.]

Consider:
- Why checking up to the square root is sufficient.
- How the optimised algorithm reduces computational work.
- What this experiment taught you about algorithm efficiency.

## 9. Relevance to Cryptography

Prime numbers are fundamental to modern public-key cryptography, particularly RSA.

RSA relies on the mathematical properties of large prime numbers.

Two large prime numbers can be multiplied together relatively efficiently. However, recovering the original prime factors from their product becomes extremely difficult when the numbers are sufficiently large.

This is known as the integer factorisation problem.

My next step is to investigate prime factorisation and understand why it is computationally difficult compared to multiplication.

## 10. Questions for Further Research

- Why is prime factorisation computationally difficult?
- How large are the prime numbers used in modern RSA?
- How does RSA use two prime numbers to generate public and private keys?
- Are there more efficient primality testing algorithms than the ones I implemented?
- How does computational complexity affect cryptographic security?