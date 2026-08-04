import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

from src.echodownloader.cli import build_download_request
from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.model.echofile import EchoFile
from src.echodownloader.model.echomedia import EchoMedia


class TestBuildDownloadRequest(unittest.TestCase):

    def test_build_url_request(self) -> None:
        args = Namespace(
            media=MediaType.AUDIO.value,
            source="url",
            value="https://youtu.be/abc123"
        )

        result = build_download_request(args)

        self.assertIsInstance(result, EchoMedia)
        self.assertEqual(
            result.url,
            "https://www.youtube.com/watch?v=abc123"
        )
        self.assertIs(
            result.media_type,
            MediaType.AUDIO
        )

    def test_build_file_request(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "urls.txt"
            file_path.write_text(
                "https://youtu.be/abc123\n",
                encoding="utf-8",
            )

            args = Namespace(
                media=MediaType.VIDEO.value,
                source="file",
                value=str(file_path),
                delay=2.5,
            )

            result = build_download_request(args)

            self.assertIsInstance(result, EchoFile)
            self.assertEqual(result.file_path, file_path)
            self.assertIs(
                result.media_type,
                MediaType.VIDEO,
            )
            self.assertEqual(result.delay, 2.5)