"""
rsa.py

Matemática Discreta - IMAT
ICAI, Universidad Pontificia Comillas

Grupo: GP04A
Integrantes:
    - Antonio Díaz Ballesteros
    - Jose Antonio Aquerreta Malumbres

Descripción:
Librería para la realización de cifrado y descifrado usando el algoritmo RSA.
"""
from modular import *
from typing import Tuple,List
import random


def generar_claves(min_primo:int,max_primo:int)-> Tuple[int,int,int]:
    """Toma dos primos entre min_primo (incluido) y max_primo (excluido) y devuelve
    n,e,d
    donde (n,e) es la clave pública y d la clave privada para RSA

    Args:
        min_primo (int): Límite inferior para los primo p1 y p2 usados en la clave
        max_primo (int): Límite superior para los primo p1 y p2 usados en la clave
    
    Returns:
        n (int): Módulo para RSA, formado por el producto de dos primos p1 y p2 tales que
            min_primo<=p1, p2 < max_primo
        e (int): Exponente de la clave pública para RSA con módulo n=p1*p2
        d (int): Exponente de la clave privada para RSA con módulo n

    Raises:
        ValueError: Si no es posible encontrar una pareja de primos distintos p1,p2 entre min_primo y max_primo
    """
    comprobar_valores(min_primo=min_primo, max_primo=max_primo)

    p1, p2 = dos_primos_distintos(min_primo, max_primo)

    n = p1 * p2
    phi_n = (p1-1)*(p2-1)

    e = None
    for _ in range(1000):       #con 1000 repeticiones deberia ser suficiente para encontrar un entero e válido, este valor de 1000 siempre se puede agrandar
        posible_e = random.randrange(3, phi_n)      #tomo un valor entre 3 y phi_n-1 aleatoriamente y voy a mirar si ese valor puede ser el valor de e

        if coprimos(posible_e, phi_n) and (posible_e * posible_e) % phi_n != 1:     #la segunda condicion es para que no de la casualidad de que el inverso de e sea el mismo e y entonces d=e...
            e = posible_e
            break

    if e is None:
        raise ValueError("No se ha podido encontrar un exponente e válido")

    d = inversa_mod_p(e, phi_n)

    #clave_publica = (n, e)
    #clave_privada = d
    
    return n, e, d


def dos_primos_distintos(min_primo:int, max_primo:int)->Tuple[int,int]:
    """Funcion auxiliar que devuelve dos primos distintos aleatorios en [min_primo, max_primo).
    Si el rango es pequeño se listan todos los primos; si es grande (primos de muchas cifras) se prueban
    enteros aleatorios hasta dar con un primo, porque listar todos los primos del rango seria inviable.

    Raises:
        ValueError: Si no hay dos primos distintos en el rango.
    """
    if max_primo - min_primo <= 100000:     #en este caso se listan todos los primos y se eligen dos distintos al azar
        lista = lista_primos(min_primo, max_primo)
        if len(lista) < 2:
            raise ValueError("No es posible encontrar una pareja de primos distintos p1,p2 entre min_primo y max_primo")
        return tuple(random.sample(lista, 2))       #sample garantiza que se elijan dos distintos

    primos = []
    intentos = 0
    while len(primos) < 2:      #en este caso, en el que el rango es muy grande, no listamos todos los primeros y cogemos dos al azar, sino que directamente vamos probando enteros aleatorios del intervalo hasta dar con do primos distintos
        candidato = random.randrange(min_primo, max_primo)      
        if es_primo(candidato) and candidato not in primos:
            primos.append(candidato)
        intentos += 1
        if intentos > 1000000:
            raise ValueError("No es posible encontrar una pareja de primos distintos p1,p2 entre min_primo y max_primo")
    return primos[0], primos[1]


def aplicar_padding(m:int,digitos_padding:int)->int:
    """Dado un mensaje y un número de dígitos de padding, añade
    digitos_padding cifras aleatorias a la derecha del mensaje
    
    Args:
        m (int): Mensaje sin padding
        digitos_padding (int): Número no negativo de cifras de padding
    
    Returns:
        int: entero formado por los dígitos de m seguidos de digitos_padding cifras aleatorias.

    Raises: None

    Example:
        aplicar_padding(24,2)=2419
        aplicar_padding(24,2)=2403
        aplicar_padding(24,3)=24718
        aplicar_padding(24,3)=24845
        aplicar_padding(24,0)=24
    """
    comprobar_valores(m=m, digitos_padding=digitos_padding)
    
    m_con_padding = str(m)
    for _ in range(digitos_padding):
        m_con_padding += str(random.randint(0,9))

    return int(m_con_padding)



def eliminar_padding(m:int,digitos_padding:int)->int:
    """Dado un mensaje con padding de digitos_padding cifras al
    final del mismo, elimina dichas cifras aleatorias y devuelve
    el resto de cifras del mensaje

    Args:
        m (int): Mensaje con padding
        digitos_padding (int): Número no negativo de cifras de padding
    
    Returns:
        int: entero resultante de eliminar las últimas digitos_padding cifras de m.

    Raises: None
    
    Example:
        eliminar_padding(2454,1)=245
        eliminar_padding(2454,2)=24
        eliminar_padding(2454,3)=2
        eliminar_padding(2432,2)=24
        eliminar_padding(2432,0)=2432
    """
    comprobar_valores(m=m, digitos_padding=digitos_padding)

    if digitos_padding >= len(str(m)):          #si hay mas digitos de padding que de mensaje, el resultado sería 0
        return 0

    m_sin_padding = str(m)
    for _ in range(digitos_padding):
        m_sin_padding = m_sin_padding[:-1]

    return int(m_sin_padding)


def cifrar_rsa(m:int,n:int,e:int,digitos_padding:int)->int:
    """Dado un mensaje m entero, un módulo y exponente que formen parte
    de una clave pública de RSA, con m<n*10^{-digitos_padding}, y un número
    de dígitos de padding, aplica el padding al mensaje y lo cifra
    usando RSA con módulo n y exponente e.
    
    Args:
        m (int): Mensaje original claro (sin padding)
        n (int): Módulo de la clave pública de RSA
        e (int): Exponente de la clave pública de RSA
        digitos_padding (int): Número no negativo de cifras de padding
    
    Returns:
        int: entero resultante de agregar el padding a m y aplicar RSA.

    Raises: ValueError("El mensaje con padding debe ser menor que n")
    """
    comprobar_valores(m=m, n=n, e=e, digitos_padding=digitos_padding)
    
    
    if (m + 1) * 10**digitos_padding > n:       #condicion del docstring
        raise ValueError("El mensaje con padding debe ser menor que n")

    m_padding = aplicar_padding(m, digitos_padding)
    c = potencia_mod_p(m_padding, e, n)

    return c


def descifrar_rsa(c:int,n:int,d:int,digitos_padding:int)->int:
    """Dado un cifrado c entero que haya sido cifrado con RSA usando
    digitos_padding cifras de padding al final del mensaje y el 
    módulo y exponente privado, n y d que formen la clave privada de RSA cuya pareja se
    utilizó para cifrar c, descifra c y elimina el padding, devolviendo
    el mensaje original.

    Args:
        c (int): Mensaje original claro (sin padding)
        n (int): Módulo de la clave pública de RSA usado para cifrar
        d (int): Exponente de la clave privada de RSA cuya pareja se utilizó para cifrar c
        digitos_padding (int): Número no negativo de cifras de padding usados para cifrar c
    
    Returns:
        int: entero resultante de descifrar c usando RSA con módulo m y exponente e y después eliminar el padding al resultado.

    Raises: ValueError("El cifrado debe estar entre 0 y n-1")
    """
    if c < 0 or c >= n:
        raise ValueError("El cifrado debe estar entre 0 y n-1")

    m_descifrado_con_padding = potencia_mod_p(c, d, n)
    m_descifrado = eliminar_padding(m_descifrado_con_padding, digitos_padding)
    return m_descifrado


def codificar_cadena(s:str)->List[int]:
    """Convierte una cadena de caracteres a la lista de
    enteros que representa el valor unicode cada uno de sus caracteres.

    Args:
        s (str): cadena en texto plano

    Returns:
        int: lista de enteros que representan el código unicode de cada carácter de la cadena s.

    Raises: None.

    Example:
        codificar_cadena("¡Hola mundo!")=[161, 72, 111, 108, 97, 32, 109, 117, 110, 100, 111, 33]
    """
    cadena_codificada = []
    for caracter in s:
        cadena_codificada.append(ord(caracter))

    return cadena_codificada




def decodificar_cadena(m:List[int])->str:
    """Convierte una lista de enteros que representen caracteres unicode
    en la cadena que representan.
    
    Args:
        m (List[int]): lista de enteros que representan los códigos unicode de una cadena de caracteres.
    
    Returns:
        str: cadena que representan

    Raises:
        ValueError: Si alguno de los enteros no representa un caracter unicode válido.
    
    Example:
        decodificar_cadena([161, 72, 111, 108, 97, 32, 109, 117, 110, 100, 111, 33])="¡Hola mundo!"
    """
    cadena_decodificada = ""
    for caracter in m:
        try:
            cadena_decodificada += chr(caracter)
        except (ValueError, OverflowError):
            raise ValueError(f"{caracter} no representa un carácter unicode válido")
        
    return cadena_decodificada


def cifrar_cadena_rsa(s:str,n:int,e:int,digitos_padding:int)->List[int]:
    """Cifra carácter a carácter una cadena de caracteres usando RSA con clave pública (n,e)
    y digitos_padding cifras de padding al final del mensaje y devuelve la lista de enteros
    que representan el mensaje cifrado correspondiente.
    Args:
        s (str): texto claro
        n (int): módulo para RSA
        e (int): clave pública para RSA
        digitos_padding (int): número no negativo de dígitos de padding que deben usarse para el cifrado del mensaje.
    
    Returns:
        List[int]: lista de enteros que representa el mensaje cifrado con RSA para la clave dada.

    Raises: None
    """
    comprobar_valores(n=n, e=e, digitos_padding=digitos_padding)

    cadena_codificada = codificar_cadena(s)
    cadena_cifrada = []

    for caracter in cadena_codificada:
        caracter_cifrado = cifrar_rsa(caracter, n, e, digitos_padding)
        cadena_cifrada.append(caracter_cifrado)

    return cadena_cifrada


def descifrar_cadena_rsa(cList:List[int],n:int,d:int,digitos_padding:int)->str:
    """Dado un mensaje cifrado con RSA usando la clave pública cuya clave privada asociada es (n,d)
    y digitos_padding cifras de padding al final del mensaje, devuelve la cadena original.
    Args:
        cList (List[int]): lista de enteros que representan el mensaje cifrado
        n (int): módulo para RSA
        d (int): clave privada para RSA
        digitos_padding (int): número no negativo de dígitos de padding usados para el cifrado de cList.
    
    Returns:
        str: cadena que representa el texto claro correspondiente al mensaje cifrado cList.

    Raises:
        ValueError: Si, tras decodificar, alguno de los enteros del mensaje no representa un caracter unicode válido.    
    """
    comprobar_valores(n=n, d=d, digitos_padding=digitos_padding)
    
    cadena_descifrada = []

    for caracter in cList:
        caracter_desifrado = descifrar_rsa(caracter, n, d, digitos_padding)
        cadena_descifrada.append(caracter_desifrado)

    cadena_decodificada = decodificar_cadena(cadena_descifrada)

    return cadena_decodificada


def romper_clave(n:int,e:int)->int:
    """A partir de una clave pública válida (n,e), recupera la clave privada d tal que
    de = 1 (mod phi(n)).
    
    Args:
        n (int): módulo para RSA
        e (int): clave pública para RSA
    
    Returns:
        int: clave privada d

    Raises:
        ValueError: Si no existe ninguna clave privada d compatible con la clave pública (n,e).
    """

    """
    Calculamos phi(n) con euler(n), que factoriza n (división por primos pequeños y rho de Pollard),
    y d es el inverso de e módulo phi(n). Sirve para cualquier n, pero solo es viable si sus factores son pequeños."""
    phi_n = euler(n)
    try:
        d = inversa_mod_p(e, phi_n)
    except IncompatibleEquationError:
        raise ValueError("No existe ninguna clave privada d compatible con (n, e)")


    return d


def ataque_texto_elegido(cList:List[int],n:int,e:int)->str:
    """Ejecuta un ataque de texto claro elegido sobre un mensaje que ha sido cifrado
    con RSA plano sin usar padding a partir de su clave pública.

    Args:
        cList (List[int]): lista de enteros que representan el mensaje cifrado
        n (int): módulo para RSA
        e (int): clave pública para RSA
    
    Returns:
        str: texto plano descifrado para el mensaje cifrado cList

    Raises:
        ValueError: Si el mensaje no se corresponde con ningún texto plano que haya sido codificado con RSA sin padding.
    """

    """
    En qué consiste esta funcion y como funciona:

    como sabemos que no se aplica padding, el mensaje cifrado tiene una debilidad: RSA sin padding siempre cifra un caracter
    de la misma manera (por ejemplo si se cifra la A como 123, siempre que se cifre la A con las mismas claves y sin padding
    dará el mismo 123...)

    de esto nos podemos aprovechar tal y como explico debajo para ir descifrando el mensaje caracter a caracter

    el ataque que vamos a realizar es el siguiente:
        - tenemos n y e
        - vamos tomando los valores ord(...) de las diferentes letras, numeros, simbolos etc
        - para cada uno de ellos, lo ciframos mediante la clave publica
        - y con ese valor cifrado, vamos comparándolo con cada uno de los valores del mensaje cifrado:
            si coincide con alguno: ya hemos descifrado ese caracter! y seguimos con los demás
    
    de esta manera logramos descifrar el mensaje sin necesidad de calcular d, que resultaria muy costoso (si hay que factorizar n)
    """
    aun_no_descifrados = set(cList)         #set para identificar rápido si un codigo cifrado que obtengamos esta en el mensaje que queremos descifrar o no (más que nada para ganar en rendimiento; y porque asi si esta un signo mas de una vez solo lo guardamos una unica vez)
    diccionario = {}

    ### quizas si los mensajes solo usan letras o numeros y signos basicos se le pueden pasar en un str y solo sacar el diccionario con ellos para que se a más rápido
    for codigo in range(0x110000):
        if not(0xD800 <= codigo <= 0xDFFF):

            codigo_cifrado = cifrar_rsa(codigo, n, e, 0)        #calculo el valor cifrado de ese signo

            if codigo_cifrado in aun_no_descifrados:
                diccionario[codigo_cifrado] = codigo            #asigno al codigo cifrado cual es el signo correspondiente no cifrado
                aun_no_descifrados.remove(codigo_cifrado)       #me quito de los pendientes el codigo que acabamos de descifrar
        
        if len(aun_no_descifrados) == 0:                        #ya no queda ningún codigo del que obtener su version no cifrada
            break

    cadena_descifrada = ""

    for caracter_cifrado in cList:          #vamos recorriendo el mensaje y gracias el diccionario sustituyendo los valores cifrados por sus correspondientes descifrados
        if caracter_cifrado not in diccionario:     #si hay algun caracter no descifrado, habra fallado el ataque
            raise ValueError("No se ha encontrado el carácter original")
        
        caracter_descifrado = diccionario[caracter_cifrado]     #obtenemos el valor descifrado del caracter y lo añadimos al mensaje descifrado
        cadena_descifrada += chr(caracter_descifrado)

    return cadena_descifrada

def ataque_con_padding(cList:List[int], n:int, e:int, max_padding:int = 8) -> Tuple[str, int]:
    """OPCIONAL: descifra un texto cifrado con RSA con padding SIN conocer la clave privada ni el número de cifras de padding.

    Args:
        cList (List[int]): lista de enteros que representan el mensaje cifrado (carácter a carácter, con padding)
        n (int): módulo de la clave pública (producto de dos primos, que pueden tener 10 o más cifras)
        e (int): exponente de la clave pública
        max_padding (int): número máximo de cifras de padding que se probarán

    Returns:
        Tuple[str, int]: (texto descifrado, número de cifras de padding detectado)

    Raises:
        ValueError: Si no se puede romper la clave o no se identifica un padding que dé un texto razonable.

    ESTRATEGIA:
        1. El padding NO protege contra la factorización: rompemos la clave con romper_clave (que usa rho de Pollard) y obtenemos d.
        2. Con d calculamos x = c^d mod n para cada c, pero las cifras de padding k son desconocidas.
        3. Probamos k = 0, 1, 2, ... y para cada uno quitamos las k últimas cifras de todos los x y decodificamos.
           Con un k equivocado salen caracteres absurdos: si k es menor que el real, los códigos se hacen enormes (p.ej. 97 -> 970..979);
           si es mayor, se quedan en 0..12 (son los caracteres de control). Nos quedamos con el k cuyo texto tenga más caracteres "normales"
           (imprimibles y de código < 256, es decir, texto latino con ñ, tildes, ¡, ¿...).
    """
    d = romper_clave(n, e)

    #c^d mod n solo se calcula una vez por caracter; despues solo hay que ir quitando cifras para cada k
    descifrados_con_padding = []        #guardas cada caracter "descifrado" pero con padding en la lista
    for c in cList:
        descifrados_con_padding.append(potencia_mod_p(c, d, n))

    mejor_texto = None
    mejor_k = 0
    mejor_puntuacion = -1

    for k in range(max_padding + 1):        #voy probando los diferentes valores de padding posibles hasta el maximo indicado
        codigos = [eliminar_padding(x, k) for x in descifrados_con_padding]     #para el valor de k que toca, le quito esa cantidad de digitos de padding a cada codigo descifrado

        puntuacion = 0      #numero de caracteres que "parecen normales" con este k
        texto = ""
        #voy recorriendo los caracteres y cuento cuantos de ellos son "normales", le atribuyo una puntuación en base a eso para quedarnos con el k que garantice una mejor puntuacion y entonces a priori un mejor descifrado del texto. Se van actualizando los mejoresvalores cada vez
        for codigo in codigos:
            if codigo < 256 and chr(codigo) in "\n\t" or (32 <= codigo < 256 and chr(codigo).isprintable()):        #esta linea permite quedarnos unicamente con los valores que correspondan a caracteres habituales y correctos de signos, letras, numeros etc
                puntuacion += 1
            if 0 <= codigo <= 0x10FFFF and not (0xD800 <= codigo <= 0xDFFF):
                texto += chr(codigo)        #lo voy escribiendo en el texto 
            else:   
                texto += "?"        #desconozco el caracter

        if puntuacion > mejor_puntuacion:       #con empate nos quedamos con el k menor
            mejor_puntuacion = puntuacion
            mejor_texto = texto
            mejor_k = k

    if mejor_texto is None or mejor_puntuacion < 0.9 * len(cList):      #en esta caso ha fracasado el descifrado, o no se ha descifrado nada con los valores de k probados o menos del 90% que hemos puesto como limite de descifrados
        raise ValueError("No se ha podido identificar un padding que dé un texto legible")

    return mejor_texto, mejor_k


def comprobar_valores(**valores):
    """Esta es una función auxiliar que comprueba que los valores recibidos sean válidos.
    Sirve para evitar que estemos haciendo comprobaciones permanentemente en todas las funciones, simplemente se comprueba que los valores
    sean correctos con esta funcion.

    Raises:
        ValueError: Si alguno de los valores no cumple las condiciones.
    """

    for nombre, valor in valores.items():

        if nombre in ("m", "c", "n", "e", "d",
                      "min_primo", "max_primo", "digitos_padding"):

            if type(valor) != int:
                raise ValueError(f"{nombre} debe ser un entero")

        if nombre in ("m", "c", "digitos_padding") and valor < 0:
            raise ValueError(f"{nombre} no puede ser negativo")

        if nombre == "n" and valor <= 1:
            raise ValueError("n debe ser mayor que 1")

        if nombre in ("e", "d") and valor <= 0:
            raise ValueError(f"{nombre} debe ser positivo")

        if nombre in ("min_primo", "max_primo") and valor < 2:
            raise ValueError(f"{nombre} debe ser al menos 2")

    if "min_primo" in valores and "max_primo" in valores:
        if valores["min_primo"] >= valores["max_primo"]:
            raise ValueError("min_primo debe ser menor que max_primo")
