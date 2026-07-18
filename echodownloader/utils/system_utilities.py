import sys
from typing import NoReturn

from ..view.display import show_error

def exit_error(message:str) -> NoReturn:
    show_error(message)
    sys.exit(1)
