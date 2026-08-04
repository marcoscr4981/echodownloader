import os
import sys
from typing import NoReturn

from ..view.display import show_error

def exit_error(message:str) -> NoReturn:
    show_error(message)
    sys.exit(1)

def clear_screen() -> None:
    os.system('cls' if os.name == 'nt' else 'clear')
