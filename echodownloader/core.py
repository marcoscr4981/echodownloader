from time import sleep

from .exceptions.exceptions import DownloadError
from .model.echofile import EchoFile
from .model.echomedia import EchoMedia
from .utils.file_utilities import generate_unique_file_path, read_urls_from_file
from .utils.ydl_options import get_video_title, download_yt
from .view.display import show_downloading, show_fetching_info, show_download_complete, show_download_error

def run(download_request:EchoMedia|EchoFile) -> None:
    if isinstance(download_request, EchoMedia):
        download_yt_url(download_request)
        return
    
    download_yt_urls_file(download_request)


def download_yt_url(echomedia:EchoMedia) -> None:
    show_fetching_info(echomedia.url)
    get_video_title(echomedia)
    generate_unique_file_path(echomedia)

    show_downloading(echomedia.url)
    download_yt(echomedia)

    show_download_complete(echomedia.url)


def download_yt_urls_file(echofile:EchoFile) -> None:
    read_urls_from_file(echofile)

    media_list:list[str] = echofile.get_list_urls()

    for index, echomedia in enumerate(media_list):
        try:
            download_yt_url(echomedia)
        except DownloadError as e:
            show_download_error(str(e))

        is_last:bool = index == len(media_list) - 1

        if not is_last and echofile.delay > 0:
            sleep(echofile.delay)
