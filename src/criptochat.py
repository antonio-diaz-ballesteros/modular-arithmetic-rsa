from rsa import*
from pathlib import Path
import sys

RUTA_GLOBAL = Path(__file__).resolve().parent / "Usuarios"
TITULO = [
    r"  ____ ____  ___ ____ _____ ___   ____ _   _    _  _____",
    r" / ___|  _ \|_ _|  _ \_   _/ _ \ / ___| | | |  / \|_   _|",
    r"| |   | |_) || || |_) || || | | | |   | |_| | / _ \ | |",
    r"| |___|  _ < | ||  __/ | || |_| | |___|  _  |/ ___ \| |",
    r" \____|_| \_\___|_|    |_| \___/ \____|_| |_/_/   \_\_|",
]

def encontrar_claves_publicas(nombre):
    ruta_pub = Path(fr"{RUTA_GLOBAL}/pub_{nombre}.txt")

    with open(ruta_pub, "r") as f_pub:
        n = int(f_pub.readline())
        e = int(f_pub.readline())
        digitos_padding = int(f_pub.readline())

    return n, e, digitos_padding

def encontrar_claves_privadas(nombre):
    ruta_priv = RUTA_GLOBAL / f"priv_{nombre}.txt"

    with open(ruta_priv, "r") as f_priv:
        d = int(f_priv.readline())

    return  d


def gestion_interacciones(nombre1, nombre2, n1, d1, digitos_padding1, n2, e2, digitos_padding2):
    ## función que se encarga del bucle de interacciones C/D/S
    accion = ""

    while accion.strip() != "S":

        accion = input(f'\n\t - ¿Qué acción quieres realizar? (C: CIFRAR; D: DESCIFRAR; S: SALIR): ').strip().upper()

        if accion == "C":
            print(f'\n\t CIFRAR:')

            #obtener el mensaje a cifrar y cifrarlo
            texto_plano_a_enviar = input(f'{nombre1}: Introduce tu mensaje como texto plano: ').strip()
            try:
                texto_cifrado_a_enviar = cifrar_cadena_rsa(texto_plano_a_enviar, n2, e2, digitos_padding2)    #cifro con las claves publicas del segundo usuario para que este lo pueda descifrar
            except ValueError:      #algun caracter (con su padding) es mayor que n: las claves de nombre2 son demasiado pequeñas para ese texto
                print(f"No se ha podido cifrar el mensaje: alguno de sus caracteres es demasiado grande para las claves de {nombre2} (n={n2}, padding={digitos_padding2}).")
                continue
            
            #mostrar el mensaje ya cifrado
            print(f'MENSAJE DE {nombre1} CIFRADO: ', end = '')
            for elem in texto_cifrado_a_enviar:
                print(elem, end = ' ')
            print()
            
        elif accion == "D":
            try:

                print(f'\n\t DESCIFRAR:')
                #obtener el mensaje a descifrar
                texto_cifrado_recibido_str = input(f'{nombre1}: Introduce el mensaje cifrado recibido de {nombre2}: ')
                texto_cifrado_recibido_lista_str = texto_cifrado_recibido_str.strip().split()      #lo convierto a lista

                texto_cifrado_recibido_lista_int = []
                for elem in texto_cifrado_recibido_lista_str:       #convierto la lista de strings en lista de enteros
                    texto_cifrado_recibido_lista_int.append(int(elem))

                texto_descifrado_recibido = descifrar_cadena_rsa(texto_cifrado_recibido_lista_int, n1, d1, digitos_padding1)    #descifro con as claves privadas del primer usuario, ya que el segundo usuario lo habra codificado con las claves publicas del primer usuario, para que lo pueda descifrar
                print(f'MENSAJE DE {nombre2} DESCIFRADO: {texto_descifrado_recibido}')

            except (ValueError, OverflowError):      #si hay algun elemento del mensaje que no es un entero, es un error
                print("No se ha podido descifrar el mensaje. Comprueba que sea válido.")

        elif accion == "S":
            print(f'Has salido del programa.')

        else:
            print(f'La opción introducida {accion} no es válida.')
    



if __name__ == "__main__":

    #obtengo los nombres (desde los argumentos)
    argumentos = sys.argv
    if len(sys.argv) != 3:
        print("error en la llamada al programa, debe tener dos argumentos: python criptochat.py <usuario1> <usuario2>")
        sys.exit(1)

    else:
        nombre1 = argumentos[1]
        nombre2 = argumentos[2]

        try:        #obtener las claves necesarias desde los ficheros de usuarios
            n1, e1, digitos_padding1 = encontrar_claves_publicas(nombre1)
            d1 = encontrar_claves_privadas(nombre1)
            n2, e2, digitos_padding2 = encontrar_claves_publicas(nombre2)

        except (FileNotFoundError, ValueError):
            print("Usuarios introducidos no válidos")
            sys.exit(1)      #detenemos la ejecución si los usuarios no son correctos  

        print("\n".join(TITULO))
        print(f"\n\t Chat cifrado con RSA: {nombre1} -> {nombre2}")

        try:
            gestion_interacciones(nombre1, nombre2, n1, d1, digitos_padding1, n2, e2, digitos_padding2)      #entra en el bucle de interacciones con el usuario
        except (EOFError, KeyboardInterrupt):
            print("\nHas salido del programa.")
