"""
imatlab.py

Matemática Discreta - IMAT
ICAI, Universidad Pontificia Comillas

Grupo: GP04A
Integrantes:
    - Antonio Díaz Ballesteros
    - Jose Antonio Aquerreta Malumbres

Descripción:
Sistema interactivo IMAT-LAB de resolución de ecuaciones en aritmética modular.

Interfaz de acceso interactivo o por lotes a la librería modular.py. Si este script se ejecuta sin par´ametros,
lanzar´a la interfaz de usuario para el modo interactivo.
"""

from typing import TextIO, List, Tuple
import ast
import modular as md
import sys


def run_commands(fin:TextIO,fout:TextIO):
    """ Recibe un manejador fin de un fichero de texto ya abierto para lectura y otro de un fichero de salida
    ya abierto para escritura y ejecuta línea por línea los comandos proporcionados por fin, escribiendo los resultados en fout.
    Si fin y fout no corresponden con la entrada y salida estándar, esta función ejecuta el modo de procesamiento
    por lotes de IMAT-LAB para la entrada fin, guardando el resultado en el fichero fout.

    Args:
        fin (TextIO): Fichero de entrada. Manejador de un fichero de texto ya abierto para lectura.
        fout (TextIO): Fichero de salida. Manejador de un fichero de texto ya abierto para escritura.
    
    Returns: None
    
    Raises: None
    
    Examples:
        run_commands(sys.stdin,sys.stdout) lanza el modo interactivo y ejecuta línea por línea los comandos que
            el usuario lanza desde la entrada estándar.
    """
    interactivo = fin is sys.stdin
    while True:
        if interactivo:                  # MODO INTERACTIVO
            fout.write("imatlab> ")     #escribimos en la terminal "imatlab>" para ingresar los comandos
            fout.flush()
        linea = fin.readline().strip()

        # si viene una línea vacía o se ha acabado el fichero
        if not linea:                    
            break

        fout.write(ejecutar_linea(linea, interactivo) + "\n")       #ejecutamos el comando pedido y devolvermos el resultado
        if interactivo:
            fout.flush()


def ejecutar_linea(linea: str, detallado: bool = False) -> str:
    """por otes (detallado=False): 'NE'/'NOP'. por interactivo: mensajes explicativos."""
    try:
        return str(interpretar(linea.replace(";", ",")))  #sustituimos cada ; por , para que los sistemas se puedan analizar

    #los errores posibles que pueden salir y sus explicaciones
    except md.IncompatibleEquationError as e:
        if detallado:
            return (str(e) or "No existe solución")  
        else:
            return "NE"
        
    except ZeroDivisionError:
        if detallado:
            return "El módulo no puede ser cero (o 0^0 indefinido)"
        else:
            return"NE"
        
    except Exception:
        if detallado:
            return "Comando inexistente o argumentos incorrectos"  
        else:
            return "NOP"


    
def interpretar(linea: str):
    """Ejecuta un comando de IMAT-LAB sin usar eval: solo admite llamadas a los
    comandos de mapeo con enteros y listas como argumentos."""
    nodo = ast.parse(linea, mode="eval").body
    if not (isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Name) and not nodo.keywords):
        raise ValueError("Comando no válido")
    argumentos = [leer_argumento(arg) for arg in nodo.args]
    return mapeo[nodo.func.id](*argumentos)


def leer_argumento(nodo):
    """Convierte un nodo del árbol sintáctico en un entero o en una lista."""
    if isinstance(nodo, ast.List):
        return [leer_argumento(elemento) for elemento in nodo.elts]
    if isinstance(nodo, ast.UnaryOp) and isinstance(nodo.op, (ast.USub, ast.UAdd)):
        valor = leer_argumento(nodo.operand)
        son_enteros(valor)
        return -valor if isinstance(nodo.op, ast.USub) else valor
    if isinstance(nodo, ast.Constant) and type(nodo.value) is int:
        return nodo.value
    raise ValueError("Argumento no válido")


def primo(n):
    son_enteros(n)
    if md.es_primo(n):
        return "Sí"
    return "No"

def primos(a,b):
    son_enteros(a,b)
    if a > b:
        return "NE"
    
    lista = md.lista_primos(a, b)
    if len(lista) == 0:
        return "NE"

    if isinstance(lista, list):
        output = ", ".join(map(str, lista))
        return output

def factorizar(n):
    son_enteros(n)
    factorizacion = md.factorizar(n)

    if factorizacion:
        if isinstance(factorizacion, dict):
            output = ", ".join([f"{k}: {v}" for k, v in factorizacion.items()])
            return output
    else:       #si el diccionario factorizacion está vacío, n es 0, 1, -1, luego devolvemos n 
        return str(n)

def mcd(*args):
    """Calcula el mcd de n enteros dados"""
    nums = []
    for arg in args:
        if type(arg) != int:        #todos los argumentos han de ser enteros
            raise ValueError
        nums.append(int(arg))
    return md.mcd_n(nums)

def coprimos(a, b):
    son_enteros(a,b)
    if md.coprimos(a, b):
        return "Sí"
    return "No"

def pow(base, exp, p):
    son_enteros(base,exp,p)
    return md.potencia_mod_p(base, exp, p)

def inv(n,p):
    son_enteros(n,p)
    return md.inversa_mod_p(n, p)


def euler(n):
    son_enteros(n)
    try:
        return md.euler(n)
    except ValueError:
        return "NE"

def legendre(n, p):
    son_enteros(n,p)
    return md.legendre(n,p)

def resolver_sistema(*args):
    #no tiene número fijo de argumentos, depende de las entradas que reciba, pero todas ellas son de forma [a; b; p]
    """Procesa entradas de la forma [a; b; p] y resuelve el sistema de congruencias. """
    alist, blist, plist = [], [], []    #creamos las listas que pasaremos a la funcion de resolucion

    for ecuacion in args:
        if not isinstance(ecuacion, list) or len(ecuacion) != 3:        #las ecuaciones son listas de longitud 3!!
            raise TypeError("Cada ecuación debe tener la forma [a; b; p]")

        son_enteros(*ecuacion)      #comprobar que todos los coeficientes de las ecuaciones sean enteros

        alist.append(int(ecuacion[0]))
        blist.append(int(ecuacion[1]))
        plist.append(int(ecuacion[2]))

    r, M = md.resolver_sistema_n_congruencias_general(alist, blist, plist)
    return f'{r} (mod {M})'


    

def raiz(n, p):
    "Calcular la raiz de n modulo p."
    "Aplica el algoritmo de Cipolla de modular.py "

    son_enteros(n, p)

    n = int(n)
    p = int(p)

    raiz1 = md.raiz_mod_p(n, p)
    if raiz1%p == 0:
        return raiz1
    raiz2 = (p-raiz1)%p
    if raiz1 == raiz2:
        return str(raiz1)
    return f"{min(raiz1, raiz2)}, {max(raiz1, raiz2)}"

def ecCuadratica(a: int, b:int, c:int, p:int)-> Tuple[int, int]:
    son_enteros(a, b, c, p)
    sol1, sol2 = md.ecuacion_cuadratica(a, b, c, p)

    if sol1 == sol2:
        return f'{sol1}'
    else:
        return f'{sol1}, {sol2}'

def son_enteros(*args):
    """
    Funcion auxiliar que comprueba que los argumentos recibidos sean enteros, 
    si no lo son lanza un Type error que dará NOP"""
    for arg in args:
        if type(arg) is not int:
            raise TypeError("Todos los argumentos deben ser enteros")
            
mapeo = {
        "primo": primo,
        "primos": primos,
        "factorizar": factorizar,
        "mcd": mcd,
        "coprimos": coprimos,
        "pow": pow,
        "inv": inv,
        "euler": euler,
        "legendre": legendre,
        "resolverSistema": resolver_sistema,
        "raiz": raiz,
        "ecCuadratica": ecCuadratica,
    }
 

        
if __name__ == "__main__":
    if len(sys.argv) == 3:       # python imatlab.py ejemplosComandos.txt ejemplosSalida.txt  : por lotes
        with open(sys.argv[1], "r") as f_in, open(sys.argv[2], "w", encoding="utf-8") as f_out:
            run_commands(f_in, f_out)
    else:                        # sin parámetros -> interactivo
        run_commands(sys.stdin, sys.stdout)
