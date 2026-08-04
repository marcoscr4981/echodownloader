from ..config import PROJECT_NAME, VERSION, DESCRIPTION
from ..utils.screen_colors import SUCCESS_COLOR, ERROR_COLOR, INFO_COLOR, RESET_COLOR, RUNNING_COLOR, BANNER_COLOR, SECONDARY_COLOR


def banner() -> None:
    print()
    print(f"{BANNER_COLOR}   ▼    {PROJECT_NAME}{RESET_COLOR}")
    print(f"{BANNER_COLOR}  ▶│{RESET_COLOR}    {SECONDARY_COLOR}{DESCRIPTION}{RESET_COLOR}")
    print(f"{BANNER_COLOR}  / \\{RESET_COLOR}   {SECONDARY_COLOR}{VERSION}{RESET_COLOR}")
    print()

def clear_line() -> None:
    print("\033[2K", end="\r")

def show_error(message:str) -> None:
    print(f"{ERROR_COLOR}[!] {message}{RESET_COLOR}")

def show_fetching_info(message:str) -> None:
    print(f"{INFO_COLOR}[i] [Obteniendo información] {message}{RESET_COLOR}", end='\r')

def show_downloading(message:str) -> None:
    clear_line()
    print(f"{INFO_COLOR}[i] [Descargando] {message}{RESET_COLOR}", end='\r')

def show_download_complete(message:str) -> None:
    clear_line()
    print(f"{SUCCESS_COLOR}[i] [Completado] {message}{RESET_COLOR}")

def show_download_error(message:str) -> None:
    clear_line()
    print(f"{ERROR_COLOR}[i] [Error] {message}{RESET_COLOR}")
