import unittest

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.model.echomedia import EchoMedia


class TestEchoMedia(unittest.TestCase):

    def test_default_title_is_empty(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.AUDIO,
        )

        self.assertEqual(echo_media.title, "") 

    def test_set_title(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.AUDIO,
        )

        echo_media.title = "Título del vídeo"

        self.assertEqual(
            echo_media.title,
            "Título del vídeo",
        )

    def test_default_download_filepath_is_empty(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.VIDEO,
        )

        self.assertEqual(
            echo_media.download_filepath,
            "",
        )

    def test_set_download_filepath(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.VIDEO,
        )

        echo_media.download_filepath = "/tmp/video"

        self.assertEqual(
            echo_media.download_filepath,
            "/tmp/video",
        )