class EchoDownloader(Exception):
    def __init__(self, message:str = 'Se ha producido un error en la ejecución') -> None:
        super().__init__(message)

class EmptyDataError(EchoDownloader):
    def __init__(self, message:str = 'El campo está vacío') -> None:
        super().__init__(message)

class FileValidationError(EchoDownloader):
    def __init__(self, message:str = 'Se ha producido un problema con el archivo') -> None:
        super().__init__(message)

class ParseDataError(EchoDownloader):
    def __init__(self, message:str = 'Se ha producido un problema al parsear los datos') -> None:
        super().__init__(message)

class DownloadError(EchoDownloader):
    def __init__(self, message:str = 'Se ha producido un error al conectar con YouTube') -> None:
        super().__init__(message)
