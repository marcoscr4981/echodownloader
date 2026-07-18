from .enums.media_type import MediaType
from .model.echomedia import EchoMedia
from .model.echofile import EchoFile
from .utils.parse_url import parse_yt_url

def download_yt_url(media_type:MediaType, url:str, barner:bool = False) -> None:
    pass

def download_yo_urls_file(media_type:MediaType, path:str) -> None:
    pass
