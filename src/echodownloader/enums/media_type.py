from enum import Enum


class MediaType(Enum):

    AUDIO = "audio"
    VIDEO = "video"

    @property
    def description(self) -> str:
        return {
            MediaType.AUDIO: "Descargar el audio de un video",
            MediaType.VIDEO: "Descargar el video completo"
        }[self]
    