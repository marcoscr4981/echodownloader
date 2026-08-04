import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.model.echomedia import EchoMedia
from src.echodownloader.utils.file_utilities import (
    generate_unique_file_path,
)


class TestGenerateUniqueFilePath(unittest.TestCase):

    def test_generate_path_for_audio(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            echo_media = EchoMedia(
                url="https://youtu.be/audio",
                media_type=MediaType.AUDIO,
            )
            echo_media.title = "Mi canción"

            with patch(
                "echodownloader.utils.file_utilities.Path.cwd",
                return_value=Path(directory),
            ):
                generate_unique_file_path(echo_media)

            expected = Path(directory) / "Mi cancion"

            self.assertEqual(
                Path(echo_media.download_filepath),
                expected,
            )

    def test_generate_path_for_video(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            echo_media = EchoMedia(
                url="https://youtu.be/video",
                media_type=MediaType.VIDEO,
            )
            echo_media.title = "Mi vídeo"

            with patch(
                "echodownloader.utils.file_utilities.Path.cwd",
                return_value=Path(directory),
            ):
                generate_unique_file_path(echo_media)

            expected = Path(directory) / "Mi video"

            self.assertEqual(
                Path(echo_media.download_filepath),
                expected,
            )

    def test_add_counter_when_file_exists(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            existing_file = Path(directory) / "Video.mp4"
            existing_file.touch()

            echo_media = EchoMedia(
                url="https://youtu.be/video",
                media_type=MediaType.VIDEO,
            )
            echo_media.title = "Video"

            with patch(
                "echodownloader.utils.file_utilities.Path.cwd",
                return_value=Path(directory),
            ):
                generate_unique_file_path(echo_media)

            expected = Path(directory) / "Video_1"

            self.assertEqual(
                Path(echo_media.download_filepath),
                expected,
            )

    def test_increment_counter_until_path_is_available(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "Video.mp4").touch()
            (Path(directory) / "Video_1.mp4").touch()
            (Path(directory) / "Video_2.mp4").touch()

            echo_media = EchoMedia(
                url="https://youtu.be/video",
                media_type=MediaType.VIDEO,
            )
            echo_media.title = "Video"

            with patch(
                "echodownloader.utils.file_utilities.Path.cwd",
                return_value=Path(directory),
            ):
                generate_unique_file_path(echo_media)

            expected = Path(directory) / "Video_3"

            self.assertEqual(
                Path(echo_media.download_filepath),
                expected,
            )