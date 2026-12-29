"""Tests de la librería, el intérprete de comandos y RSA."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import imatlab  # noqa: E402
import modular  # noqa: E402
import rsa  # noqa: E402


def test_factorizar():
    random.seed(0)
    casos = [random.randrange(2, 10**12) for _ in range(200)]
    casos += [10007**2, 10007**3 * 4, 1000003 * 1000033]
    for n in casos:
        factores = modular.factorizar(n)
        assert math.prod(p**e for p, e in factores.items()) == n
        assert all(modular.es_primo(p) for p in factores)
        assert list(factores) == sorted(factores)


def test_raiz_contra_fuerza_bruta():
    for p in (2, 3, 5, 7, 11, 13, 101):
        for n in range(p):
            raices = [str(x) for x in range(p) if x * x % p == n]
            assert imatlab.ejecutar_linea(f"raiz({n},{p})") == (", ".join(raices) or "NE")


def test_comandos():
    assert imatlab.ejecutar_linea("primo(7)") == "Sí"
    assert imatlab.ejecutar_linea("factorizar(-12)") == "2: 2, 3: 1"
    assert imatlab.ejecutar_linea("resolverSistema([2;3;5])") == "4 (mod 5)"


def test_interprete_rechaza_codigo():
    for linea in ("().__class__", "primo(2+3)", "primo(True)", "abs(1)", "primo(n=5)", "primo("):
        assert imatlab.ejecutar_linea(linea) == "NOP"


def test_rsa():
    random.seed(1)
    texto = "¡Hola, mundo! ñ €"
    n, e, d = rsa.generar_claves(10**9, 10**10)
    for cifras in (0, 3):
        cifrado = rsa.cifrar_cadena_rsa(texto, n, e, cifras)
        assert rsa.descifrar_cadena_rsa(cifrado, n, d, cifras) == texto
    assert rsa.romper_clave(n, e) == d
    assert rsa.ataque_texto_elegido(rsa.cifrar_cadena_rsa(texto, n, e, 0), n, e) == texto
    assert rsa.ataque_con_padding(rsa.cifrar_cadena_rsa(texto, n, e, 2), n, e) == (texto, 2)
