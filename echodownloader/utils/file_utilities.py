from pathlib import Path

from ..exceptions.exceptions import FileValidationError

def check_file(path:str) -> None:
    if path is None:
        raise FileValidationError("No se ha proporcionado la ruta de un archivo")
    
    file_path:Path = Path(path)

    if not file_path.is_file():
        raise FileValidationError(f"El archivo '{file_path.name}' no existe o es un directorio")
    
    try:
        with file_path.open("r", encoding="utf-8"):
            pass
    except PermissionError as error:
        raise FileValidationError(
            f"No se puede leer el archivo '{file_path.name}' por falta de permisos"
        ) from error
    except OSError as error:
        raise FileValidationError(
            f"No se ha podido acceder al archivo '{file_path.name}'"
        ) from error
    
    if file_path.stat().st_size == 0:
        raise FileValidationError(f"El archivo '{file_path.name}' se encuentra vacío")