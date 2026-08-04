import unittest
from unittest.mock import Mock

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.model.echomedia import EchoMedia
from src.echodownloader.utils.file_utilities import get_extension


class TestGetExtension(unittest.TestCase):

    def test_audio_extension(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/audio",
            media_type=MediaType.AUDIO,
        )

        self.assertEqual(
            get_extension(echo_media),
            ".mp3",
        )

    def test_video_extension(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/video",
            media_type=MediaType.VIDEO,
        )

        self.assertEqual(
            get_extension(echo_media),
            ".mp4",
        )

    def test_invalid_media_type(self) -> None:
        echo_media = Mock()
        echo_media.media_type = "invalid"

        with self.assertRaises(ValueError):
            get_extension(echo_media)