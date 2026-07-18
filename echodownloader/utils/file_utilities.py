from pathlib import Path

from .parse_url import parse_yt_url
from ..exceptions.exceptions import EmptyDataError, FileValidationError, ParseDataError
from ..model.echofile import EchoFile
from ..model.echomedia import EchoMedia
from ..view.display import show_error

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
    

def read_urls_from_file(echofile:EchoFile) -> None:
    if echofile.file_path is None:
        raise EmptyDataError("No se ha proporcionado la ruta del archivo de texto")
    
    file_path:Path = Path(echofile.file_path)
    valid_urls:list[str] = []
    seen_urls:set[str] = set()

    try:
        with file_path.open('r', encoding='utf-8') as file:
            for line_number, line in enumerate(file, start=1):
                raw_url:str = line.strip()

                if not raw_url or raw_url.startswith('#'):
                    continue

                try:
                    parsed_url:str = parse_yt_url(raw_url)
                except ParseDataError as e:
                    show_error(f"<Linea {line_number}>")
                    continue

                if parsed_url in seen_urls:
                    continue

                seen_urls.add(parsed_url)
                valid_urls.append(parsed_url)
    except OSError as e:
        raise FileValidationError(
            f"No se ha podido leer el archivo {file_path.name}"
        ) from e
    
    if not valid_urls:
        raise EmptyDataError("No hay URLs válidas en el archivo de texto")
    
    for url in valid_urls:
        echofile.add_url(EchoMedia(url, echofile.media_type))
    