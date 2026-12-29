"""
registrarusuario.py

Matemática Discreta - IMAT
ICAI, Universidad Pontificia Comillas

Grupo: GP04A
Integrantes:
    - Antonio Díaz Ballesteros
    - Jose Antonio Aquerreta Malumbres

Descripción:
Permite el correcto registro de nuevos usuarios para criptochat
"""
from rsa import comprobar_valores, generar_claves
from pathlib import Path        #para poder utilizar la ruta para crear la carpeta de usuarios si no existiese ya

RUTA_USUARIOS = Path(__file__).resolve().parent / "Usuarios"

def pedir_entero(mensaje, minimo):
    """Pide un entero por teclado hasta que sea válido (>= minimo)."""
    while True:
        try:
            valor = int(input(mensaje).strip())
            if valor >= minimo:

                return valor
            print(f"Error: el valor debe ser un entero >= {minimo}")
        except ValueError:
            print("Error: debes introducir un número entero")


def solicitar_datos():

    #obtenemos el nombre del usuario
    nombre = input("Introduce tu nombre: ").strip()
    while nombre == "" or any(c in nombre for c in '/\\:*?"<>|'):     #un nombre vacio o con estos caracteres raros daria un nombre de fichero invalido
        nombre = input("Nombre no válido (no puede estar vacío ni contener / \\ : * ? \" < > |). Introduce tu nombre: ").strip()

    min_primo = pedir_entero("Introduce el valor min_primo: mínimo del rango de primos: ", 2)       #el minimo debe ser mayor que 2 porque antes no hay ningun primo
    max_primo = pedir_entero(f"Introduce el valor max_primo: máximo del rango de primos (debe ser un entero mayor que min_primo={min_primo}): ", min_primo + 1) #el máximo tiene que ser mayor que el minimo...
    digitos_padding = pedir_entero("Introduce el valor digitos_padding: ", 0)

    # n > min_primo^2, y para cifrar un caracter de codigo c hace falta (c+1)*10^padding <= n
    max_caracter = min_primo * min_primo // 10**digitos_padding - 1
    if max_caracter < 0x10FFFF:
        print(f"AVISO: con estos valores solo se podrán cifrar caracteres con código Unicode hasta {max(max_caracter, 0)} (n puede ser pequeño para el padding elegido).")


    return nombre, min_primo, max_primo, digitos_padding


def crear_ficheros(nombre, min_primo, max_primo, digitos_padding):
    try:
        comprobar_valores(min_primo=min_primo, max_primo=max_primo, digitos_padding=digitos_padding)        #comprobar antes de nada que los valores estan ok
        #calculo unos valores de las claves publica y privada del usuario
        n, e, d = generar_claves(min_primo, max_primo)
    except ValueError as error:
        print(f"No se han podido generar las claves: {error}")
        return False
    
    #las dos rutas que vamos a utilizar
    ruta_pub = RUTA_USUARIOS / f"pub_{nombre}.txt"
    ruta_priv = RUTA_USUARIOS / f"priv_{nombre}.txt"

    # Crea todas las carpetas del camino si no existen. Si existen, no hace nada, en este caso crearía la carpeta Usuarios, si no existe
    ruta_pub.parent.mkdir(parents=True, exist_ok=True)
    
    with open(ruta_pub, "w") as f_pub:
        f_pub.write(f'{n}\n')
        f_pub.write(f'{e}\n')
        f_pub.write(f'{digitos_padding}\n')

    with open(ruta_priv, "w") as f_priv:
        f_priv.write(f'{d}\n')

    print(f'OK, {nombre}, Hemos creado tus dos ficheros correctamente')



def crear_usuario():
    nombre, min_primo, max_primo, digitos_padding = solicitar_datos()
    crear_ficheros(nombre, min_primo, max_primo, digitos_padding)

if __name__ == "__main__":

    try:
        crear_usuario()
    except (EOFError, KeyboardInterrupt):
        print("\nHas salido del programa.")
    