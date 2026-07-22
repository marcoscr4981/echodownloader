from ..enums.media_type import MediaType

class EchoMedia:

    def __init__(self, url:str, media_type:MediaType) -> None:
        self.__url:str = url
        self.__media_type:MediaType = media_type
        self.__title:str = ""
        self.__download_filepath = ""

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

    @property
    def title(self) -> str:
        return self.__title
    
    @title.setter
    def title(self, title:str) -> None:
        self.__title = title

    @property
    def download_filepath(self) -> str:
        return self.__download_filepath
    
    @download_filepath.setter
    def download_filepath(self, download_filepath:str) -> None:
        self.__download_filepath = download_filepath