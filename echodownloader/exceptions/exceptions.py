from typing import Optional

class EmptyDataException(Exception):
    def __init__(self, message:Optional[str] = 'El campo está vacío') -> None:
        super().__init__(message)