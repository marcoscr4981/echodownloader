from enum import Enum

class MediaType(Enum):

    AUDIO = ("audio", "Descargar el audio de un video")
    VIDEO = ("video", "Descargar el video completo")

    def __init__(self, value:str, description:str) -> None:
        self._value_ = value
        self.description = description

        super().__init__()