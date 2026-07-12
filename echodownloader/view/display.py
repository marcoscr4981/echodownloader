from ..utils.screen_colors import COMPLETED_COLOR, ERROR_COLOR, INFO_COLOR, RESET_COLOR, RUNNING_COLOR

def show_error(msg:str) -> None:
    print(f"{ERROR_COLOR}[!] {msg}\n{RESET_COLOR}")