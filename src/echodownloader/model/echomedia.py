from dataclasses import dataclass
from pathlib import Path

from ..enums.media_type import MediaType
from ..exceptions.exceptions import EmptyDataError


@dataclass
class EchoMedia:
    url:str
    media_type:MediaType
    title:str = None
    download_filepath:Path|None = None

    def __post_init__(self) -> None:
        self.url = self.url.strip()

        if not self.url:
            raise EmptyDataError("La url es obligatoria")

        if not self.media_type:
            raise EmptyDataError("El tipo media de descarga es obligatoria")

        if self.title:
            self.title = self.title.strip()
    