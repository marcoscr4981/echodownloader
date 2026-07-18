from ..enums.media_type import MediaType

class EchoMedia:

    def __init__(self, url:str, media_type:MediaType) -> None:
        self.__url:str = url
        self.__media_type:MediaType = media_type

    @property
    def url(self) -> str:
        return self.__url
    
    @url.setter
    def url(self, url:str) -> None:
        self.__url = url

    @property
    def media_type(self) -> MediaType:
        return self.__media_type
    
    @media_type.setter
    def media_type(self, media_type:MediaType) -> None:
        self.__media_type = media_type