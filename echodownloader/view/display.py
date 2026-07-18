from ..config import PROJECT_NAME, VERSION_PROJECT
from ..utils.screen_colors import COMPLETED_COLOR, ERROR_COLOR, INFO_COLOR, RESET_COLOR, RUNNING_COLOR

def banner() -> None:
    print(f"{RUNNING_COLOR}{PROJECT_NAME} {VERSION_PROJECT}{RESET_COLOR}\n\n")

def show_error(message:str) -> None:
    print(f"{ERROR_COLOR}[!] {message}{RESET_COLOR}")