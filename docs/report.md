# Modular arithmetic and RSA: report

**English** · [Español](memoria.md)

Antonio Díaz Ballesteros and Roi Aquerreta Malumbres · Discrete Mathematics, Mathematical Engineering and AI (ICAI) · Group GP04A

## 1. Design

`modular.py` does the mathematics and knows nothing about commands or files. `imatlab.py` and `rsa.py` reuse it, and the user programs build on `rsa.py`. A problem with no solution raises `IncompatibleEquationError`, which IMAT-LAB turns into `NE` or an explanatory message. A malformed command gives `NOP`. Commands are parsed with `ast`, so no arbitrary code runs.

## 2. Algorithms

| Problem | Method | Key idea |
|---|---|---|
| Primality (n ≤ 10⁶) | Trial division by 6k ± 1 up to √n | A composite has a divisor ≤ √n |
| Primality (n > 10⁶) | Miller-Rabin with 13 bases | Deterministic below 3.3·10²⁴; probabilistic above |
| Factorisation | Trial division up to 10,000, then Pollard's rho | Rho looks for x, y congruent modulo an unknown factor |
| GCD and inverses | Extended Euclid | Bézout's identity |
| Powers | Fast exponentiation | Logarithmic number of multiplications |
| Legendre | Euler's criterion | n^((p−1)/2) mod p |
| Congruence systems | Pairwise combination | Allows non-coprime moduli; requires agreement modulo their GCD |
| Square roots mod p | Cipolla | Exponentiation in a quadratic extension |

## 3. RSA

Pick two primes p and q, n = pq, φ(n) = (p−1)(q−1), e coprime with φ(n) and d = e⁻¹ mod φ(n). Encryption is c = mᵉ mod n and decryption m = cᵈ mod n. Random digits are appended to each character before encrypting.

## 4. Attacks

- **Factoring n:** its factors give φ(n) and d. Only feasible when the factors are small.
- **Chosen plaintext:** without padding a character always encrypts the same way. Encrypt the alphabet with the public key and compare.
- **Unknown padding:** break the key and try padding lengths until the text is readable. A heuristic for Latin text.

## 5. Conclusion

The coursework padding prevents direct comparison but does not help if n can be factored. RSA's security depends on key size and well-designed padding.

## Use of AI

Claude was used to prepare the publication: review, the `ast` interpreter, hybrid factorisation, reorganisation, tests and these documents.
