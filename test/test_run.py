import unittest
from unittest.mock import patch

from src.echodownloader.core import run
from src.echodownloader.model.echofile import EchoFile
from src.echodownloader.model.echomedia import EchoMedia
from src.echodownloader.enums.media_type import MediaType


class TestRun(unittest.TestCase):

    @patch("echodownloader.core.download_yt_url")
    def test_run_single_url(
        self,
        mocked_download
    ) -> None:
        echo_media = EchoMedia(
            url="https://www.youtube.com/watch?v=abc123",
            media_type=MediaType.AUDIO
        )

        run(echo_media)

        mocked_download.assert_called_once_with(echo_media)

    @patch("echodownloader.core.download_yt_urls_file")
    def test_run_file(
        self,
        mocked_download
    ) -> None:
        echo_file = EchoFile(
            file_path="urls.txt",
            media_type=MediaType.VIDEO,
            delay=0
        )

        run(echo_file)

        mocked_download.assert_called_once_with(echo_file)