from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError as YtDlpDownloadError

from ..enums.media_type import MediaType
from ..exceptions.exceptions import DownloadError
from ..model.echomedia import EchoMedia
from ..utils.file_utilities import generate_unique_file_path

class SilentLogger:
    def debug(self, msg): pass
    def warning(self, msg): pass
    def error(self, msg): pass


COMMON = {
    'noplaylist': True,
        'quiet': True,
        'no_warnings': True,
        'progress_hooks': [],
        'logger': SilentLogger(),
}


def get_video_title(echomedia:EchoMedia) -> None:
    ydl_opts = {
        'quiet': True,
        'logger': SilentLogger(),
    }

    with YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(echomedia.url, download=False)

            if info is None or 'title' not in info:
                raise DownloadError(f"{echomedia.url} > No se ha podido obtener el título del video")
            
            echomedia.title = info['title']

        except YtDlpDownloadError as e:
            raise DownloadError(
                f"{echomedia.url} > La URL es inválida o no está accesible"
            ) from e


def download_yt(echomedia:EchoMedia) -> None:
    if echomedia.media_type == MediaType.AUDIO:
        ydl_options = audio_options(echomedia)
    elif echomedia.media_type == MediaType.VIDEO:
        ydl_options = video_options(echomedia)
    else:
        raise DownloadError(f"{echomedia.url} > Formato de descarga inválido")

    with YoutubeDL(ydl_options) as ydl:
        try:
            result:int = ydl.download([echomedia.url])
        except YtDlpDownloadError as e:
            raise DownloadError(
                f"{echomedia.url} > La URL es inválida o no está accesible"
            ) from e
        
    if result != 0:
        raise DownloadError(f"{echomedia.url} > La descarga no se ha completado")


def audio_options(echomedia:EchoMedia) -> dict:
    return {
        **COMMON,
        'format': 'bestaudio[ext=m4a]/bestaudio/best',
        'outtmpl': f"{echomedia.download_filepath}.%(ext)s",
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }]
    }


def video_options(echomedia:EchoMedia) -> dict:
    return {
        **COMMON,
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': f"{echomedia.download_filepath}.%(ext)s",
        'merge_output_format': 'mp4',
    }