from ..enums.media_type import MediaType
from .echomedia import EchoMedia

class EchoFile:

    def __init__(self, file_path:str, media_type:MediaType, delay:float=0.0) -> None:
        self.__file_path:str = file_path
        self.__media_type:MediaType = media_type
        self.__delay:float = delay
        self.__url_list:list[EchoMedia] = []

    @property
    def file_path(self) -> str:
        return self.__file_path
    
    @file_path.setter
    def file_path(self, file_path:str) -> None:
        self.__file_path = file_path

    @property
    def media_type(self) -> MediaType:
        return self.__media_type
    
    @media_type.setter
    def media_type(self, media_type:MediaType) -> None:
        self.__media_type = media_type

    @property
    def delay(self) -> float:
        return self.__delay
    
    @delay.setter
    def delay(self, delay:float) -> None:
        self.__delay = delay

    def get_list_urls(self) -> list[EchoMedia]:
        return self.__url_list
    
    def add_url(self, echomedia:EchoMedia) -> None:
        self.__url_list.append(echomedia)