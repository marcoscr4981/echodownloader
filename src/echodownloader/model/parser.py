import argparse

from ..config import *
from ..utils.screen_colors import ERROR_COLOR, INFO_COLOR, RUNNING_COLOR, RESET_COLOR


class Parser(argparse.ArgumentParser):

    __ident:str = ' ' * 4

    def print_help(self, file = None) -> None:
        self.intro()
        self.options()
    
    def error(self, message) -> None:
        custom_message:str = (
            f"{ERROR_COLOR}\n[!] Argumento no válido\n\n{RESET_COLOR}"
            f"{ERROR_COLOR}{self.__ident}{message}\n\n{RESET_COLOR}"
            f"{INFO_COLOR}{self.__ident}Para más ayuda: python3 -m echodownloader --help\n\n{RESET_COLOR}"
        )

        self.exit(2, custom_message)
    
    def intro(self):
        print(f"\n{RUNNING_COLOR}[{PROJECT_NAME}]{RESET_COLOR}")
        print(f"\n{INFO_COLOR}Versión:{RESET_COLOR} {VERSION} ({RELEASE_DATE})")
        print(f"{INFO_COLOR}Autor:{RESET_COLOR} {AUTHOR} ({AUTHOR_URL})\n")

    def options(self):
        print(f"{self.__ident}{INFO_COLOR}Descarga audio o vídeo desde YouTube{RESET_COLOR}\n")

        print(f"{self.__ident}{INFO_COLOR}Uso:{RESET_COLOR}")
        print(f"{self.__ident * 2}{self.prog.lower()} audio url <\"url\">{self.__ident*2}(La URL entre comillas dobles)")
        print(f"{self.__ident * 2}{self.prog.lower()} audio file <archivo.txt> [-d segundos]\n\n")

        print(f"{self.__ident * 2}{self.prog.lower()} video url <\"url\">{self.__ident*2}(La URL entre comillas dobles)")
        print(f"{self.__ident * 2}{self.prog.lower()} video file <archivo.txt> [-d segundos]")

        print(f"\n{self.__ident}{INFO_COLOR}Opciones:{RESET_COLOR}")
        print(f"{self.__ident * 2}-v, --version       Muestra la versión")
        print(f"{self.__ident * 2}-d, --delay         Espera entre descargas desde archivo\n")
        