import unittest
from unittest.mock import MagicMock, patch

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.exceptions.exceptions import DownloadError
from src.echodownloader.model.echomedia import EchoMedia
from src.echodownloader.utils.ydl_options import download_yt


class TestDownloadYt(unittest.TestCase):

    @patch("echodownloader.utils.ydl_options.YoutubeDL")
    def test_raise_error_when_download_returns_nonzero(
        self,
        mocked_youtube_dl: MagicMock,
    ) -> None:
        # Objeto devuelto por:
        # with YoutubeDL(options) as ydl:
        ydl_instance = (
            mocked_youtube_dl
            .return_value
            .__enter__
            .return_value
        )

        # Simulamos que yt-dlp termina con error
        ydl_instance.download.return_value = 1

        echo_media = EchoMedia(
            url="https://youtu.be/audio",
            media_type=MediaType.AUDIO,
        )
        echo_media.download_filepath = "/tmp/audio"

        with self.assertRaises(DownloadError) as context:
            download_yt(echo_media)

        self.assertIn(
            "no se ha completado",
            str(context.exception).lower(),
        )

        ydl_instance.download.assert_called_once_with(
            [echo_media.url]
        )