from dataclasses import dataclass, field
from pathlib import Path

from .echomedia import EchoMedia
from ..enums.media_type import MediaType
from ..exceptions.exceptions import EmptyDataError


@dataclass
class EchoFile:
    file_path: Path
    media_type: MediaType
    delay: float = 0.0
    url_list: list[EchoMedia] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.file_path is None:
            raise EmptyDataError(
                "La ruta del archivo de texto es obligatoria"
            )

        self.file_path = Path(self.file_path)

        if not isinstance(self.media_type, MediaType):
            raise EmptyDataError(
                "El tipo de medio de descarga es obligatorio"
            )

        if self.delay < 0:
            raise ValueError(
                "El retraso entre descargas no puede ser negativo"
            )

    def add_url(self, echo_media: EchoMedia) -> None:
        if not isinstance(echo_media, EchoMedia):
            raise TypeError(
                "Solo se pueden añadir objetos EchoMedia"
            )

        self.url_list.append(echo_media)
