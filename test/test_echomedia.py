import unittest
from pathlib import Path

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.exceptions.exceptions import EmptyDataError
from src.echodownloader.model.echomedia import EchoMedia


class TestEchoMedia(unittest.TestCase):

    def test_default_title_is_none(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.AUDIO,
        )

        self.assertIsNone(echo_media.title)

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

    def test_title_is_stripped_on_creation(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.AUDIO,
            title="  Título del vídeo  ",
        )

        self.assertEqual(
            echo_media.title,
            "Título del vídeo",
        )

    def test_default_download_filepath_is_none(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.VIDEO,
        )

        self.assertIsNone(echo_media.download_filepath)

    def test_set_download_filepath(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.VIDEO,
        )

        echo_media.download_filepath = Path("/tmp/video")

        self.assertEqual(
            echo_media.download_filepath,
            Path("/tmp/video"),
        )

    def test_url_is_stripped(self) -> None:
        echo_media = EchoMedia(
            url="  https://youtu.be/abc123  ",
            media_type=MediaType.AUDIO,
        )

        self.assertEqual(
            echo_media.url,
            "https://youtu.be/abc123",
        )

    def test_empty_url_raises_error(self) -> None:
        with self.assertRaises(EmptyDataError):
            EchoMedia(
                url="   ",
                media_type=MediaType.AUDIO,
            )

    def test_invalid_media_type_raises_error(self) -> None:
        with self.assertRaises(EmptyDataError):
            EchoMedia(
                url="https://youtu.be/abc123",
                media_type=None,
            )