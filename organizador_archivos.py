import os 
import shutil
from colorama import Fore, Style, init

init(autoreset=True)
PURPLE = Fore.MAGENTA
RED = Fore.RED
CYAN = Fore.CYAN
YELLOW = Fore.YELLOW


def organizador_archivos():
    ruta = "."


    formatos = {
        "Imagenes": [".jpg", ".jpeg", ".png", ".gif"],
        "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
        "Instaladores": [".exe", ".msi"],
        "Comprimidos": [",zip", ".rar"],
    }


    print(f"{RED}============================================")
    print(f"{PURPLE} [  SISTEMA DE ORGANIZACION  AUTOMÁTICA ]")
    print(f"{RED}=============================================\n")

    archivos = os.listdir(ruta)
    encontrados = False


    for archivo in archivos:
        nombre, extension = os.path.splitext(archivo)


        for carpeta, extensiones in formatos.items():
            if extension.lower() in extensiones:
                if not os.path.exists(carpeta):
                    os.makedirs(carpeta)
                

                shutil.move(archivo, os.path.join(carpeta, archivo))
                print(f"{CYAN} Movido:{Style.RESET_ALL} {archivo} {PURPLE}---> {carpeta}")
                encontrados=True

    if not encontrados:
        print(f"{YELLOW} No encontré archivos para organizar en esta carpeta.")
    else:
        print(f"{RED} ¡Mantenimiento de archivos completado! ")

if __name__ == "__main__":
    organizador_archivos()