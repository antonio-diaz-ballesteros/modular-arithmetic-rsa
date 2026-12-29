# Modular arithmetic and RSA

**English** · [Español](README.es.md)

A modular arithmetic library written from scratch in Python, an RSA cryptosystem built on top of it, and several attacks that break it. Program messages are in Spanish.

> **Educational RSA.** Do not use it to protect real data: it encrypts character by character, uses a non-cryptographic random generator and toy padding, and stores private keys in plain text.

📄 [Project report](docs/report.md)

## Demo

Registering a user:

![](docs/registro.png)

Ana encrypts a message:

![](docs/chat_cifrar.png)

Luis decrypts it:

![](docs/chat_descifrar.png)

## Features

- **Number theory:** primality (Miller-Rabin), factorisation (Pollard's rho), GCD and Bézout, modular powers and inverses, Euler's φ, Legendre symbol, linear congruence systems, square roots (Cipolla) and quadratic equations.
- **IMAT-LAB:** a command interpreter with interactive and batch modes.
- **RSA:** key generation, padding, and a terminal chat between two users.
- **Attacks:** factoring the modulus, chosen plaintext, and recovery of an unknown padding length.

## Usage

Python 3, no external dependencies (`pytest` only for the tests). Run from the repository root.

```text
$ python src/imatlab.py
imatlab> factorizar(600851475143)
71: 1, 839: 1, 1471: 1, 6857: 1
imatlab> resolverSistema([1;1;3],[4;7;11])
10 (mod 33)
imatlab> raiz(2,7)
3, 4
```

Batch mode: `python src/imatlab.py input.txt output.txt`. An empty line ends the program.

To chat, register two users and start it:

```bash
python src/registrarusuario.py
python src/registrarusuario.py
python src/criptochat.py ana luis
```

Primes between 100000 and 200000 with 3 padding digits work well for a demo.

## Structure

| File | Contents |
|---|---|
| `src/modular.py` | Number theory library |
| `src/imatlab.py` | Command interpreter |
| `src/rsa.py` | RSA and attacks |
| `src/registrarusuario.py` | Key generation per user |
| `src/criptochat.py` | Encrypted chat |
| `tests/` | `python -m pytest tests` |

## Authorship

Discrete Mathematics coursework (B.Sc. in Mathematical Engineering and AI, Comillas ICAI), done in pairs by **Antonio Díaz Ballesteros**, author of most of the code, and Roi Aquerreta Malumbres.
