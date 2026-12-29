# Aritmética modular y RSA: memoria

[English](report.md) · **Español**

Antonio Díaz Ballesteros y Roi Aquerreta Malumbres · Matemática Discreta, iMAT (ICAI) · Grupo GP04A

## 1. Diseño

`modular.py` hace las matemáticas y no sabe nada de comandos ni ficheros. `imatlab.py` y `rsa.py` la reutilizan, y los programas de usuario se apoyan en `rsa.py`. Cuando un problema no tiene solución se lanza `IncompatibleEquationError`, que IMAT-LAB traduce a `NE` o a un mensaje explicativo. Un comando mal escrito da `NOP`. Los comandos se analizan con `ast`, sin ejecutar código arbitrario.

## 2. Algoritmos

| Problema | Método | Idea clave |
|---|---|---|
| Primalidad (n ≤ 10⁶) | División por 6k ± 1 hasta √n | Un compuesto tiene un divisor ≤ √n |
| Primalidad (n > 10⁶) | Miller-Rabin con 13 bases | Determinista por debajo de 3,3·10²⁴; por encima, probabilístico |
| Factorización | División hasta 10 000 y rho de Pollard | Rho busca x, y congruentes módulo un factor desconocido |
| mcd e inversos | Euclides extendido | Identidad de Bézout |
| Potencias | Exponenciación rápida | Número logarítmico de multiplicaciones |
| Legendre | Criterio de Euler | n^((p−1)/2) mod p |
| Sistemas de congruencias | Combinación de dos en dos | Admite módulos no coprimos; exige compatibilidad módulo su mcd |
| Raíces módulo p | Cipolla | Potencia en una extensión cuadrática |

## 3. RSA

Se eligen dos primos p y q, n = pq, φ(n) = (p−1)(q−1), e coprimo con φ(n) y d = e⁻¹ mod φ(n). Cifrar es c = mᵉ mod n y descifrar, m = cᵈ mod n. Antes de cifrar cada carácter se le añaden cifras aleatorias.

## 4. Ataques

- **Factorizar n:** con sus factores se calcula φ(n) y d. Solo es viable si los factores son pequeños.
- **Texto elegido:** sin relleno, un carácter se cifra siempre igual. Basta cifrar el alfabeto con la clave pública y comparar.
- **Relleno desconocido:** se rompe la clave y se prueban longitudes de relleno hasta obtener texto legible. Es una heurística para texto latino.

## 5. Conclusión

El relleno de la práctica impide la comparación directa, pero no protege si n se puede factorizar. La seguridad de RSA depende del tamaño de las claves y de un relleno bien diseñado.

## Uso de IA

Claude se usó para preparar la publicación: revisión, intérprete con `ast`, factorización híbrida, reorganización, tests y estos documentos.
