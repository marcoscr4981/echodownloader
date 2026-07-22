from ..config import PROJECT_NAME, VERSION_PROJECT
from ..utils.screen_colors import COMPLETED_COLOR, ERROR_COLOR, INFO_COLOR, RESET_COLOR, RUNNING_COLOR

def banner() -> None:
    print(f"{RUNNING_COLOR}{PROJECT_NAME} {VERSION_PROJECT}{RESET_COLOR}\n\n")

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
    print(f"{COMPLETED_COLOR}[i] [Completado] {message}{RESET_COLOR}")

def show_download_error(message:str) -> None:
    clear_line()
    print(f"{ERROR_COLOR}[i] [Error] {message}{RESET_COLOR}")