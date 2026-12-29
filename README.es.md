# Aritmética modular y RSA

[English](README.md) · **Español**

Una librería de aritmética modular escrita desde cero en Python, un sistema RSA construido sobre ella y varios ataques que lo rompen.

> **RSA didáctico.** No lo uses para proteger datos reales: cifra carácter a carácter, usa un generador aleatorio no criptográfico y un relleno de juguete, y guarda las claves privadas en texto plano.

📄 [Memoria del proyecto](docs/memoria.md)

## Demostración

Registro de un usuario:

![](docs/registro.png)

Ana cifra un mensaje:

![](docs/chat_cifrar.png)

Luis lo descifra:

![](docs/chat_descifrar.png)

## Qué incluye

- **Teoría de números:** primalidad (Miller-Rabin), factorización (rho de Pollard), mcd y Bézout, potencias e inversos modulares, φ de Euler, símbolo de Legendre, sistemas de congruencias, raíces cuadradas (Cipolla) y ecuaciones cuadráticas.
- **IMAT-LAB:** intérprete de comandos con modo interactivo y por lotes.
- **RSA:** generación de claves, relleno y un chat de terminal entre dos usuarios.
- **Ataques:** factorización del módulo, texto elegido y recuperación de un relleno desconocido.

## Uso

Python 3, sin dependencias externas (`pytest` solo para los tests). Ejecutar desde la raíz del repositorio.

```text
$ python src/imatlab.py
imatlab> factorizar(600851475143)
71: 1, 839: 1, 1471: 1, 6857: 1
imatlab> resolverSistema([1;1;3],[4;7;11])
10 (mod 33)
imatlab> raiz(2,7)
3, 4
```

Modo por lotes: `python src/imatlab.py entrada.txt salida.txt`. Una línea vacía termina el programa.

Para usar el chat, registra dos usuarios y arráncalo:

```bash
python src/registrarusuario.py
python src/registrarusuario.py
python src/criptochat.py ana luis
```

Para una demo van bien primos entre 100000 y 200000 con 3 cifras de relleno.

## Estructura

| Fichero | Contenido |
|---|---|
| `src/modular.py` | Librería de teoría de números |
| `src/imatlab.py` | Intérprete de comandos |
| `src/rsa.py` | RSA y ataques |
| `src/registrarusuario.py` | Claves de cada usuario |
| `src/criptochat.py` | Chat cifrado |
| `tests/` | `python -m pytest tests` |

## Autoría

Práctica de Matemática Discreta (iMAT, Comillas ICAI), realizada en pareja por **Antonio Díaz Ballesteros**, autor de la mayor parte del código, y Roi Aquerreta Malumbres.
