"""
modular.py

Matemática Discreta - IMAT
ICAI, Universidad Pontificia Comillas

Grupo: GP04A
Integrantes:
    - Antonio Díaz Ballesteros
    - Jose Antonio Aquerreta Malumbres

Descripción:
Librería para la realización de cálculos y resolución de problemas de aritmética modular.
"""

from typing import Tuple, List, Dict

import math

class IncompatibleEquationError(Exception):
    pass

class No_son_primos_error(IncompatibleEquationError):
    pass

def miller_rabin(n:int)->bool:
    """Test de primalidad de Miller-Rabin (n impar, n > 3). Se utiliza como funcion auxiliar de es_primo para gestionar el caso en el que n es muy grande
    
    La explicación de por qué funciona este sistema etc se encuentra en la memoria"""
    #escribimos n-1 = 2^s * d con d impar
    d = n - 1
    s = 0
    while d % 2 == 0:    #esto se hace tomando d=n-1 y lo vamos dividiendo por 2 hasta que ya no le quede ningun factor 2 (queda d impar)
        d //= 2
        s += 1

    #vamos a ir probando diferentes bases, es importante tener en cuenta que estas bases no hacen que el test sea infalible para números arbitrariamente grandes. Para garantizarlo hay que utilizar un conjunto de bases adecuado al valor máximo que pueda tomar n
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if a % n == 0:      #a es divisible entre n, no podemos utilizarla porque habiamos visto que a no puede ser multiplo de n
            continue
        x = potencia_mod_p(a, d, n)     #calculamos x (primera vez) reutilizando al funcion de modular
        
        if x == 1 or x == n - 1:        #Si obtenemos 1 o n-1, esta base no demuestra que el número sea compuesto.
            continue
        for _ in range(s - 1):      #calculamos las s-1 veces que faltan el elevar al cuadrado
            x = x * x % n       #elevar al cuadrado modulo n
            if x == n - 1:      #Si encontramos n-1, hemos encontrado lo que buscábamos, y no hace falta seguir.... pero no se ha demostrado aun que n sea compuesto
                break
        else:       #el else se ejecuta solamente si el bucle termina sin ejecutar ningún break, es decir, si nunca encontramos n-1
            return False        # si se pasa el bucle completo, sin hallar n-1, entonces n es compuesto
    return True         #solo si ninguna base ha logrado demostrar que n sea compuesto, devolvemos True porque "probablemente" sea primo


def es_primo(n:int)->bool:
    """ Reciba un entero n y devuelva verdadero si es un número primo y falso en caso contrario

    Args:
        n (int): Entero
    
    Returns:
        true si el entero es un número primo.
        false en caso contrario.

    Raises: None
    
    Examples:
        es_primo(5)=True
        es_primo(4)=False
    """
    

    #CASOS BASE: trato el caso en que n sea n<=2 o sea par desde el principio (el caso n<=0 ya lo trato desde imatlab)
    if n <= 1 :
        return False
    elif n == 2 or n==3 :
        return True
    elif n % 2 == 0 or n % 3 == 0 :    #todo numero par no es primo, y lo mismo con lo múltiplos de 3, asi en el bucle siguiente me la complejidad a O(sqrt(n)/2) más aun quitando todos los casos en los que 2 o 3 son multiplos de n
        return False

    #para n grandes (mayores que 1M) ver si es primo probando divisores es demasiado lento (O(sqrt(n))): así que usamos Miller-Rabin para ese caso
    if n > 1_000_000:
        return miller_rabin(n)
    
    #buscamos divisores impares de n
    divisor = 5
    while divisor * divisor <= n:    #para mejorar la eficiencia, recorremos los posibles divisores saltandonos 4 de cada 6 divisores (ya que de cada 6 numeros 4 son divisibles por 2 o 3: de 2,3,4,5,6,7 nos quedamos con 5,7 etc ) y llegamos hasta la raiz de n (mas allá se 'repiten' los divisores)
        if n%divisor==0 or n % (divisor+2) == 0:    #solo los 2 unicos numeros que pueden ser primos en cada ciclo de 6
            return False    #haciendo el return directamente se corta el programa en cuanto encontremos un divisor, lo que lo hace mas eficiente

        divisor += 6

    return True


def factor_rho(n:int)->int:
    """ Devuelve un divisor (que no sea 1 o el propio n) de un entero compuesto n usando el algoritmo rho de Pollard.
        En nuestro caso en el que n=p1*p2 devuelve un p1 primo

    Args:
        n (int): Entero compuesto (mayor que 3).

    Returns:
        int: Divisor d de n con 1 < d < n.

    Raises:
        ValueError: Si n es primo o menor que 4 (no hay divisor que no sea 1 o el propio numero), o si no se logra factorizar.

    Examples:
        factor_rho(8051) = 83 (o 97)

    Explicacion basica del algoritmo

    """
    if n < 4 or es_primo(n):
        raise ValueError(f"{n} es primo o demasiado pequeño para factorizarlo")
    if n % 2 == 0:
        return 2

    for c in range(1, 100):      #si con un c falla (sale d == n) se prueba con otro c
        x = 2
        y = 2
        d = 1
        while d == 1:       #repetimos mientras el d sea 1 (los dos numerosx, y son coprimos entre sí), cuando deje de serlo (es decir, cuando haya un divisor comun a ambos), si el mcd d es n, no nos vale y probamos otra c; y si es otro valor 1<d<n entonces devolvemos d!! 

            x = (x*x + c) % n               #la tortuga avanza 1 paso

            y = (y*y + c) % n               #la liebre avanza 2 pasos
            y = (y*y + c) % n

            d = math.gcd(abs(x - y), n)     #utilizamos math.gcd en vez de mcd: de modular porque se llama cientos de miles de veces y asi es mucho más rápido
        if d != n:
            return d

    raise ValueError(f"No se ha podido factorizar {n}")



def lista_primos(a,b)-> List[int]:
    """ Recibe dos enteros a y b y devuelva la lista de números primos en el intervalo [a, b)

    Args:
        a (int): Elemento inicial del intervalo (incluido)
        b (int): Elemento final del intervalo (no incluido)
    
    Returns:
        List[int]: lista ordenada de primos mayores o iguales que a y menores que b.

    Raises: None
    
    Examples:
        lista_primos(1,11)=[2,3,5,7]
    """
    primos = [num for num in range(a, b) if es_primo(num)]  #guardamos los números primos entre los dos limites dados
    return primos


def factorizar(n:int)->Dict[int,int]:
    """ Recibe  un entero n y devuelve un diccionario cuyas claves son los primos que dividen a n y sus valores los
    correspondientes exponentes en la descomposición en producto de factores primos de n.
    Args:
        n (int): Entero que se desea factorizar.
    
    Returns:
        Dict[int,int]: Diccionario en el que las claves son primos positivos p_i que dividen a n y, para cada p_i,
            su valor asociado es el máximo exponente e_i tal que p_i^(e_i) divide a n. Si n=0, devuelve un diccionario vacío.

    Raises: None

    Examples:
        factorizar(12)={2: 2, 3: 1}
        factorizar(0)={}
    """
    factorizacion = {}

    if n in (0, 1, -1):
        return factorizacion

    actual = abs(n)     #para los números negativos nos quedamos con el valor absoluto
    
    divisor = 2

    while divisor <= 10_000 and divisor * divisor <= actual:

        if actual % divisor == 0:       #si divisor divide a actual
            exponente = 0

            while actual % divisor == 0:        #dividimos todas las veces que se pueda por ese divisor y guardamos. divisor y su respectivo exponente en el diccionario
                exponente += 1
                actual = actual // divisor
            factorizacion[divisor] = exponente


        if divisor == 2:    #como ya me he quitado todos los divisores pares, solo debo ir recorriendo los potenciales divisores impares
            divisor = 3
        else:
            divisor += 2

    #lo que quede sin factorizar solo tiene factores mayores que 10000: lo separamos con rho de Pollard
    if actual < 10_000**2:      #caso habitual: lo que queda es 1 o un primo
        if actual > 1:
            factorizacion[actual] = 1
        return factorizacion

    pendientes = [actual]
    while pendientes:
        m = pendientes.pop()
        if es_primo(m):
            factorizacion[m] = factorizacion.get(m, 0) + 1
        else:
            d = factor_rho(m)
            pendientes += [d, m // d]

    return dict(sorted(factorizacion.items()))




def mcd(a:int,b:int)->int:
    """ Calcula el máximo común divisor de dos enteros a y b.
    Args:
        a (int): Primer entero.
        b (int): Segundo entero.
    
    Returns:
        int: devuelve el máximo común divisor de a y b

    Raises: None

    Examples:
        mcd(10,15)=5
    """
    # lo hacemos aplicando el algoritmo de Euclides

    num1, num2 = abs(a), abs(b)
    while num2 != 0:
        num1, num2 = num2, num1 % num2

    return num1



def bezout(n:int, m:int) -> Tuple[int,int,int]:
    """ Calcula el máximo común divisor d de dos enteros a y b junto con dos enteros x e y tales que
            d=ax+by

    Args:
        a (int): Primer entero.
        b (int): Segundo entero.
    
    Returns: (d,x,y)
        d (int): Máximo común divisor.
        x (int): Coeficiente de a.
        y (int): Coeficiente de b.

    Raises: None

    Examples:
        bezout(6,10)=(2,2,-1)
    """
    x_previo, x = 1, 0
    y_previo, y = 0, 1
    r_previo, r = n, m

    while r != 0:
        q = r_previo // r   #calculamos el cociente de la division
        r_previo, r = r, r_previo - q * r       #r_previo tomara el valor del r de antes y calculamos un nuevo r con el cociente de la division actual
        x_previo, x = x, x_previo - q * x       #actualizamos los valores de x_previo e y_previo y se calculan los nuevos valores de x y de y
        y_previo, y = y, y_previo - q * y

    #al final del algoritmo de euclides, cuando se logra tener un resto nulo, el mcd(n,m) será el r previo, y los valores de x0 y de y0 seran x_previo e y_previo
    # r_previo = n * x_previo + m * y_previo

    #ojo que como queremos un mcd positivo, si fuese negativo se multiplica toda la ecuacion por -1 y listo
    if r_previo < 0:
        r_previo = -r_previo
        x_previo = -x_previo
        y_previo = -y_previo

    return (r_previo, x_previo, y_previo)



def mcd_n(nlist:List[int])->int:
    """ Dados una lista de enteros, devuelve el máximo divisor común a todos ellos.
    Args:
        nList (List[int]): Lista de enteros.        
    
    Returns:
        int: devuelve el máximo entero que divide a todos los enteros de la lista.

    Raises: None

    Examples:
        mcd([4,10,14])=2
    """
    #Opcional
    
    #simplemente vamos acumulando el mcd de cada dos numeros n hasta recorrerlos todos

    if len(nlist) == 0:
        raise ValueError("La lista no puede estar vacía")

    resultado = abs(nlist[0])       #porque el mcd es siempre positivo
    for num in nlist[1:]:
        resultado = mcd(resultado, num)

    return resultado


def bezout_n(nlist:List[int])->Tuple[int,List[int]]:
    #Opcional
    """ Dada una lista de enteros [a_1,...,a_n], devuelve el máximo divisor común d a todos ellos y una
    lista de coeficientes [x_1,...,x_n] tal que
        d=a_1*x_1+...a_n*x_n

    Args:
        nList (List[int]): Lista de enteros.        
    
    Returns: (d,X)
        d (int): Máximo entero que divide a todos los enteros de la lista.
        X (List[int]): Lista de coeficientes [x_1,...,x_n].

    Raises: None

    Examples
        bezout_n([4,10,14])=(2,[-2,1,0])
    """

    if len(nlist) == 0:
            raise ValueError("La lista no puede estar vacía")

    if len(nlist) == 1:     #si solo recibo un coeficiente a*x = d, necesariamente d=abs(1), luego ax=a, y a es positivo x vale 1 y si no -1
        d = abs(nlist[0])
        if nlist[0] >=0:
            x = 1
        else:
            x = -1

        return (d, [x])

    d, x1, x2 = bezout(nlist[0], nlist[1])
    coefs = [x1, x2]

    for i in range(2, len(nlist)):
        a = nlist[i]

        # donde d_nuevo es ya el mcd acumulado del resultado anterior d con el nuevo numero a que incorporamos
        # d_nuevo = d * u + a * v
        #como ya teniamos d = a1 * x1 + a2 * x2 , siendo x1 y x2 los coefs antiguos
        # si sustituimos ese d en la primera ecuacion queda d_nuevo = (a1*x1 + a2*x2) * u + a * v = a1*x1*u + a2*x2*u + a*v 
        # d_nuevo = a1*x1*u + a2*x2*u + a*v 
        #si observamos bien la formula vemos que los coeficientes antiguos se han multiplicado por u y el nuevo coeficiente de a es v
        #esta es exactamente la idea que programamos iterando por n_list

        d_nuevo, u, v = bezout(d, a)
        for j in range(0, len(coefs)):
            coefs[j] = coefs[j] * u

        coefs.append(v)
        d = d_nuevo     #actualizamos para la siguiente iteracion

    return (d, coefs)



def coprimos(n:int,m:int)->bool:
    """ Determina si dos enteros son coprimos.
    Args:
        a (int): Primer entero.
        b (int): Segundo entero.
    
    Returns:
        bool: Verdadero si son coprimos y falso si no.

    Raises: None

    Examples:
        coprimos(14,20)=False
        coprimos(14,15)=True
    """
    return mcd(n, m) == 1


def potencia_mod_p(base:int, exp:int, p:int) -> int:
    """ Calcula potencias módulo p.

    Args:
        base (int): Base de la potencia.
        exp (int): Exponente al que se eleva la base.
        p (int): Módulo.
    
    Returns:
        int: Resto de dividir base^exp módulo p.

    Raises:
        ZeroDivisionError: Si el módulo es 0 o si la base y el exponente
        son ambos 0 al mismo tiempo.

    Examples:
        potencia_mod_p(2,3,7)=1
    """
    if p == 0 or (base == 0 and exp == 0):
        raise ZeroDivisionError("módulo 0 o 0^0 indefinido")
    p = abs(p)
    if p==1:
        return 0        #el resto al dividir por 1 es siempre 0

    if exp < 0:
       base = inversa_mod_p(base, p)   # lanzará IncompatibleEquationError si no es invertible
       exp = -exp   #convertimos a positivo

    base = base % p     #tomamos desde el principio la base mas reducida posible, haciendo la congruencia de la base por p

    ### si aqui hiciesemos simplemente el calculo de base^exp y luego ir dividiendo por p hasta llegar a un resto r, 0<=r<p, seria super ineficiente y lent, asi que necesitamos otro procedimiento
    ## hemos investigado que hay un truco para mejorar el numero de multiplicaciones que se hacen por 'exponenciacion rápida'
    ## la idea es que si tienes un número n=base^exp, si exp es par n=(base^2)^(exp/2), entonces calculas base^2 modulo p y vuelves a evaluar la exponenciacion rapida habiendote quitado ya un montón de multiplicaciones
    ## y si n=base^exp, si exp es impar n=(base^(exp-1))*base, dejandote ya un  base^exp que es par (aplicas el caso 1) multiplicado por base
    # asi se resuelve mas eficientemente (menos operaciones) que calculandolo por fuerza bruta...
    resultado = 1

    while exp > 0:      #voy reduciendo el exponente al minimo con el truco descrito arriba, mientras actualizo la base; resultado me permite guardar la constante que multiplicará a base^exp al final del bucle
        if exp % 2 == 0:    # si el exponente es par
            base = (base*base) % p
            exp = exp // 2
        else:               # si el exponente es impar
            resultado = (base*resultado) % p    #tomamos el modulo para guardar el valor mas pequeño siempre
            exp = exp -1

    # al final tenemos la constante que multiplica resultado, una base simplificada y un exponente que vale 0, como base^0 =1, solo hay que devolver resultado!!

    return resultado 


        


def inversa_mod_p(n:int,p:int)->int:
    """ Calcula la inversa de un número n módulo p.

    Args:
        n (int): Número que se desea invertir
        p (int): Módulo.
    
    Returns:
        int: Entero x entre 0 y p-1 tal que n*x es congruente con 1 módulo p.

    Raises:
        ZeroDivisionError: Si el módulo es 0 o si n no es invertible módulo p.
    
    Examples:
        inversa_mod_p(2,7)=4
    """
    # recordemos que para que haya inverso, se tiene que poder escribir n*x + p*y = 1 <=> n*x congruente 1 [p] 
    # segun bezout n*x + p*y = 1 tiene solucion SOLO si  mcd(n,x) ., en otro caso, no tiene solucion
    # por lo tanto inversa_mod_n va a devolver el valor de x0 que nos da la funcion bezout
    if p == 0:
        raise ZeroDivisionError("El módulo no puede ser cero")
    p = abs(p)

    d, x, y = bezout(n, p)
    if d != 1:
        raise IncompatibleEquationError(f"{n} no es invertible módulo {p}: mcd({n},{p})={d}")

    return x % p        #queremos una inversa positiva...


def euler(n:int)->int:
    """ Calcula la función phi de Euler de un entero positivo n, es decir, cuenta cuántos enteros positivos
    menores o iguales que n son coprimos con n.

    Args:
        n (int): Número entero positivo.
    
    Returns:
        int: Función phi de Euler de n.

    Raises: None

    Examples:
        euler(7)=6
        euler(15)=8
    """
    if n <= 0:
        raise ValueError("n debe ser un entero positivo.")

    factorizacion = factorizar(n)

    resultado = 1

    for primo, exp in factorizacion.items():    #aplicando la formula de clase 
        resultado = resultado * (primo-1) * primo**(exp-1)

    return resultado



def legendre(n:int,p:int)->int:
    """ Dado un entero n y un número primo p, calcula el símbolo de Legendre de n módulo p.

    Args:
        n (int): Número entero.
        p (int): Número primo.
    
    Returns:
        int: Símbolo de Legendre de Euler de n módulo p:
            0 si es múltiplo de p
            1 si es un cuadrado perfecto (distinto de 0), módulo p
            -1 en caso contrario.

    Raises:
        ZeroDivisionError: Si el módulo p es 0.

    Examples:
        legendre(2,5)=-1
        legendre(2,7)=1
        legendre(10,5)=0
    
    EXPLICACIÓN: 
        Investigando en internet hemos descubierto que, el símbolo de legendre se puede calcular de forma muy eficiente utilizando 
        el Criterio de Euler: (n/p) ≡ n^((p-1)/2) (mod p). por lo que si calculamos esa expresion como (n/p) ≡ a ella, si el resultado da 0, devolvemos 0
        
        Según nuestras búsquedas, esta operación matemática solo puede dar tres resultados que corresponden con los tres resultados de legendre:
        - 0: si n es múltiplo de p (n ≡ 0 mod p).
        - 1: si n es un cuadrado módulo p (existe algún k tal que k^2 ≡ n mod p).
        - -1: en caso contrario (n no es un cuadrado módulo p).
        
        Así que utilizamos la funcion previa de potencia_mod_p para calcular la formula y en funcion de los 3 resultados que puede dar la formula, devolvemos lo que toque
    """
    #ver EXPLICACION en docstring de la función
    if p == 0:
        raise ZeroDivisionError("El módulo no puede ser cero")
    p = abs(p)
    if p == 2:      #caso particular porque si p=2 estamos mod(2) y modulo 2 tanto el valor 0 como el valor 1 son cuadrados, verifican 0 ≡ 0**2 (mod 2), 1 ≡1**2 (mod 2)
        return n%2

    #lo primero es simplificar la base n modulo p para facilitar las cuentas
    n = n%p
    if n == 0:  #si n es congruente a 0 modulo p se devuelve 0 directamente 
        return 0

    #calculamos el resultado de la formula con potencia_mod_p
    resultado = potencia_mod_p(n, (p-1)//2 ,p)

    if resultado == p-1:    # p-1 ≡ -1 [p] estamos en el tercer caso
        return -1

    return 1    #si no es ninguno de los otros dos casos posibles segun la fórmula, ha de ser el tercero


def resolver_sistema_congruencias(alist:List[int],blist:List[int],plist:List[int])->Tuple[int,int]:
    """ Dadas tres listas de números enteros [a_1,...,a_n], [b_1,...,b_n] y [p_1,...,p_n], resuelve el sistema de congruencias
    
    a_i * x = b_i (mod p_i)   i=1,...,n
    
    devolviendo un entero r y un módulo m tales que las soluciones del sistema corresponden a todos los enteros
    x congruentes con r módulo m.

    Args:
        alist (List[int]): Lista de coeficientes de la variable x, [a_1,...,a_n].
        blist (List[int]): Lista de términos independientes [b_1,...,b_n].
        plist (List[int]): Lista de módulos [p_1,...,p_n]
    
    Returns: (r,m)
        r (int): Entero entre 0 y m-1.
        m (int): Entero positivo, módulo de la solución.

    Raises:
        IncompatibleEquationError: Si no es posible resolver el sistema.

    Examples:
        resolver_sistema_congruencias([2],[3],[5]])=(4,5)
        resolver_sistema_congruencias([2],[4],[6])=(2,3)
        resolver_sistema_congruencias([1,4],[1,7],[3,11])=(10,33)
    """
    #el caso general con los modulos no necesariamente coprimos entre sí ya recoge el caso coprimos como caso particular
    return resolver_sistema_n_congruencias_general(alist, blist, plist)

def resolver_dos_ecuaciones(r1:int, m1:int, r2:int, m2: int) -> Tuple[int, int]:
    """Combina dos congruencias x ≡ r1 (mod m1) y x ≡ r2 (mod m2).
    Devuelve una nueva tupla (r_nueva, m_nueva) o lanza ValueError si no hay solución.
    Se resuelve "a mano" no aplicando el TCR porque los modulos no son o no tienen por que ser coprimos entre sí en este caso.

    Cómo lo vamos a resolver:
    Si tenemos dos ecuaciones x ≡ r1 (mod m1) y x ≡ r2 (mod m2) que forman un sistema, por teoria despejamos x de la primera x = r1+m1*k y la insertamos en la segunda.
    Llegamos así a r1 + m1*k ≡ r2 (mod m2)
    Luego m1*k ≡ r2 - r1 (mod m2) : SOLO tiene solucion si mcd(m1, m2) divide a r2-r1, si no es incompatible por Bezout
    Simplificamos la ecuacion por el d=mcd(m1, m2)
    queda m1_simpli*k ≡ diff_simpli (mod m2_simpli) donde simpli denota que se ha dividido por d y ya son coprimos m1_simpli y m2_simpli así que podemos calcular el inverso
    k ≡ diff_simpli * inv(m1_simpli)  mod (m2_simpli) ---->>> k= diff_simpli * inv(m1_simpli) + q*m2_simpli
    solo queda sustituir k en la ecuacion original y obtenemos la solucion
    x = r1 + m1 * k
    x = r1 + m1 * (diff_simpli * inv(m1_simpli) + q*m2_simpli)
    x = r1 + m1 * diff_simpli * inv(m1_simpli) + m1 * m2_simpli *q 

    x ≡ r1 + m1 * diff_simpli * inv(m1_simpli)  (MOD m1 * m2_simpli)

    solo queda pasar eso a código
    """
    d = mcd(m1, m2)
    diff = r2 - r1

    if diff % d != 0:       #si el mcd(m1, m2) no divide a la diferencia de restos, por bezout no hay solucion
        raise IncompatibleEquationError("El sistema es incompatible, no tiene solución.")

    #simplificar la ecuacion primera por el mcd, dividiéndola por él
    m1_simpli = m1 // d
    m2_simpli = m2 // d
    diff_simpli = diff // d

    inverso = inversa_mod_p(m1_simpli, m2_simpli)

    k = diff_simpli * inverso % m2_simpli       #simplificando modulo m2_simpli

    x = (r1 + m1 * k ) % (m1 * m2_simpli)       #simplificando modulo m1 * m2_simpli
    MOD = m1 * m2_simpli

    return (x, MOD)

def resolver_sistema_n_congruencias_general(alist: List[int], blist: List[int], plist: List[int]) -> Tuple[int, int]:
    """
    Resuelve un sistema compuesto por n congruencias de la forma a_k * x ≡ b_k (mod p_k)
    No tienen por qué ser todos los modulos p_k coprimos entre sí."""


    if not (len(alist)==len(blist)==len(plist)):
            raise IncompatibleEquationError("Todas las listas deben tener la misma longitud.")
    if len(alist) == 0:
            raise ValueError("El sistema debe tener al menos una ecuación para poderse resolver")
    #antes de ir llamando a la funcion resolver_dos_concurrencias n-1 veces, necesitamos convertir las ecuaciones que nos vienen de la forma 
    # a_k * x ≡ b_k (mod p_k)   a ecuaciones de la forma x ≡ r1 (mod p1) donde p1=p_k y r1 = b_k * inv(a_k); para ello es necesario que 
    # mcd(a_k, p_k) divida a b_k (bezout)
    plist = [abs(p) for p in plist]     #se toman los modulos positivos

    nuevos_b = []
    nuevos_p = []
    i = 0

    while i < len(alist):
        a, b, p = alist[i], blist[i], plist[i]
        #para poder hallar el inverso y simplificar es necesario el mcd divida a b
        d = mcd(a,p)
        if b%d != 0:
            raise IncompatibleEquationError(f"El máximo común divisor {d} no divide a {b}, por lo que no se puede aplicar el inverso.")

        a_simpli = a // d
        b_simpli = b // d
        p_simpli = p // d

        inverso_a = inversa_mod_p(a_simpli, p_simpli)
        nuevo_b = (b_simpli*inverso_a)%p_simpli      #dividimos (a los dos lados) por el inverso y simplificamos con el modulo
        nuevos_b.append(nuevo_b)
        nuevos_p.append(p_simpli)

        i+=1


    #ahora que tenemos los valores de b_k y p_k en las listas nuevos_b y plist correspondientes a las n ecuaciones de la forma x≡b_k (mod p_k), llamamos n-1 veces a la función esolver_dos_concurrencias para obtener el resultado
    r_actual = nuevos_b[0]
    m_actual = nuevos_p[0]

    for i in range(1, len(nuevos_b)):
        r_actual, m_actual = resolver_dos_ecuaciones(r_actual, m_actual, nuevos_b[i], nuevos_p[i])

    return (r_actual, m_actual)

def multiplicar_binomios(b1, b2, w2, p):
    """
    Función auxiliar para multiplicar binomios
    b1 = A + Bw
    b2 = C + Dw

    b1 * b2 = (A + Bw) * (C + Dw) = A*C + A*D*w + B*C*w + B*D*w**2 = (A*C + B*D*w2) + (A*D + B*C)*w -> real = A*C + B*D*w2; imag=A*D + B*C
    """
    A, B = b1
    C, D = b2
    # (AC + BD * w2) mod p
    real = (A*C + B*D*w2) %p
    # (AD + BC) mod p
    imag = (A*D +B*C) %p

    return (real, imag)

def potencia_binomio(base, exp, w2, p):
    """
    Funcion auxiliar para calcular las potencias de binomios, usamos exponenciacion rápida"""
    resultado = (1, 0)      #1+0*w, situacion inicial

    #aplicamos la exponenciacion rápida que ya habiamos explicado mas arriba en potencia_mod_p
    while exp > 0:
        if exp % 2 == 0:        #si el exponente es par
            base =  multiplicar_binomios(base, base, w2, p)
            exp = exp // 2
        else:                   # si el exponente es impar
            resultado = multiplicar_binomios(resultado, base, w2, p)
            exp -= 1

    return resultado



def raiz_mod_p(n:int,p:int)->int:
    """ Encuentra, si existe, una raíz cuadrada para un entero n módulo un número primo p.

    Args:
        n (int): Entero del que se desea hallar la raíz.
        p (int): Módulo. Se asume que es un número primo.
    
    Returns:
        int: Entero x entre 0 y p-1 tal que x^2 = n (mod p).

    Raises:
        IncompatibleEquationError: Si no es posible hallar dicha raíz.

    Examples:
        raiz_mod_p(2,7)=3
    """
    #Opcional
    """
    Cómo lo vamos a resolver:
    Informandonos sobre el metodo de Cipolla etc, hemos aprendido como se hallan raices en congruencias.
    Lo primero es calcular el símbolo de Legendre con legendre(n,p): 
        -si da 0, la unica raiz sera 0
        -si da -1 el número n no tiene raices modulo p ->NE
        -si da 1, continuamos y habrá dos raices distintas
    
        Después el siguiente paso es encontrar un entero a, tal que w2 = a^2 - n no sea un cuadrado módulo n -> es decir que el valor de su símbolo de Legendre(w2, n) sea -1

        Posteriormente, y trabajando con binomios de la forma A+Bw, calcularemos (a+w)**((p+1)/2) siguiendo el procedimiento, y el coeficiente real será la raiz x
        La segunda raíz será p-x
    """
    p = abs(p)
    n = n % p
    if n == 0 or p==2:
        return n        #0 es raiz directamente... y ademas para p=2 x**2=x
    
    simbolo_legendre = legendre(n, p)
    if simbolo_legendre == -1:
        raise IncompatibleEquationError(f"{n} no es un cuadrado módulo {p}")

    #paso 2, encontrar el entero a acorde a lo descrito en el docstring

    a = 0
    w2 = 0

    for a in range(200):         #vamos dando valores a a hasta hallar un valor que satisfaga la condicion Legendre(w2, p) sea -1 ; 200 iteraciones deberian ser suficientes...
        w2 = (a**2 - n)%p
        if legendre(w2, p) == -1:      
            break
    else:
        raise No_son_primos_error(f"{p} no parece un número primo")

    # paso 3, ahora que ya tenemos a, y por lo tanto tambien w, ya que w2 = a^2 - n; tenemos que calcular (a+w)**((p+1)/2), pero ojo porque trabajaremos
    # con w que funciona como la parte "imaginaria" de binomios de la forma A+Bw, por lo que trabajaremos así con binomios -> ver las funciones que hemos creado
    # para multiplicar los coeficientes de los binomios (simplemente desarrollar la multiplicacion) y hacer sus exponentes (aplicar la misma exponenciacion de antes pero ahora con binomios en lugar de enteros)

    # por aplicacion del metodo : El resultado de calcular la potencia (a+w)**((p+1)/2) siempre tendrá la parte con ω igual a cero, 
    # y la parte real nos dará directamente nuestra raíz x

    exp = ((p+1)//2)
    parte_real, parte_imag = potencia_binomio((a, 1), exp, w2, p)      #(a, 1) representa a+w

    #las raices son  raiz1=coeficiente real y raiz2=p-raiz1 , reducidas modulo p
    raiz1 = parte_real %p
    if raiz1 * raiz1 % p != n: 
        raise IncompatibleEquationError()
    return raiz1
    

def ecuacion_cuadratica(a:int,b:int,c:int,p:int)->Tuple[int,int]:
    """ Halla, si es posible, las dos posibles soluciones de la ecuación cuadrática ax^2+bx+c=0 (mod p).
    Devuelve una tupla con las dos raíces (distintas o una misma raíz repetida en caso de ser doble).

    Args:
        a (int): Coeficiente de x^2.
        b (int): Coeficiente de x.
        c (int): Término independiente.
        p (int): Módulo. Se asume que es un número primo.
    
    Returns: (x1,x2)
        x1 (int): Primera solución. Entero entre 0 y p-1.
        x2 (int): Segunda solución. Entero entre 0 y p-1.

    Raises:
        IncompatibleEquationError: Si no es posible resolver la ecuación.

    Examples:
        ecuacion_cuadratica(4,1,3,11)
        ecuacion_cuadratica(4,1,5,11)=(3, 5)
        ecuacion_cuadratica(1,2,1,11)=(10,10)
    """
    #Opcional
    """
    se asume que a !=0 ya que si es así estaríamos en una ecuacion lineal que ya hemos visto antes

    Cómo lo vamos a resolver:
    Vamos a resolverlo aplicando la formula clásica de las ecuaciones cuadráticas ax**2 + bx +c ≡ 0 (mod p), con ciertas adaptaciones para las congruencias.

        -calculamos el discriminante delta = b**2-4*a*c, y sacamos sus raices con la funcion previa raiz_mod_n
        -y finalmente aplicamos la formula clásica x≡ (-b+-raiz(delta))/(2a) - sabiendo que el /2a se hace con el inverso modulo p de 2a
    """

    #lo primero, simplificar la ecuacion
    p = abs(p)
    a = a % p
    b = b % p
    c = c % p

    
    if a == 0:
        raise IncompatibleEquationError("a ≡ 0 (mod p): la ecuación no es cuadrática")

    #ojo, si p=2 estamos en modulo 2, 2a no es invertible, como estamos modulo 2 lo podemos demostrar probando solamente x=0 y x=1 (son los unicos valores posibles de x modulo 2)
    if p == 2:
        sol = []
        for x in [0, 1]:
            if (a*(x**2)+b*x+c)%2 == 0: #si es congruente a 0 guardo la solucion
                sol.append(x)
        if not sol:     #si ni o ni 1 resuelven la ecuacion cuadratica modulo 2
            raise IncompatibleEquationError("La ecuacion no tiene soluciones.")
        return (sol[0], sol[-1])    #si hay dos soluciones devuelve las dos y si solo hay 1 devuelve la misma dos veces

    #ahora ya el caso general
    delta = (b**(2)-4*a*c) %p

    raices_de_delta = raiz_mod_p(delta, p)      #devuelve una raiz del delta
    inverso_2a = inversa_mod_p((2*a)%p, p)

    x1 = (-b + raices_de_delta) * inverso_2a % p
    x2= (-b - raices_de_delta) * inverso_2a % p

    return (min(x1, x2), max(x1, x2))       #si es doble devuelve dos veces la misma
