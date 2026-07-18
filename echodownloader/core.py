from .model.echofile import EchoFile
from .model.echomedia import EchoMedia
from .utils.file_utilities import read_urls_from_file

def run(download_request:EchoMedia|EchoFile) -> None:
    if isinstance(download_request, EchoMedia):
        download_yt_url(download_request)
        return
    
    download_yt_urls_file(download_request)

def download_yt_url(echomedia:EchoMedia) -> None:
    pass

def download_yt_urls_file(echofile:EchoFile) -> None:
    read_urls_from_file(echofile)

    for echomedia in echofile.get_list_urls():
        download_yt_url(echomedia)
