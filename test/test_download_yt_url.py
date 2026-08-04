import unittest
from unittest.mock import MagicMock, patch

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.model.echomedia import EchoMedia
from src.echodownloader.core import download_yt_url


class TestDownloadYtUrl(unittest.TestCase):

    @patch("echodownloader.core.show_download_complete")
    @patch("echodownloader.core.download_yt")
    @patch(
        "echodownloader.core.generate_unique_file_path"
    )
    @patch("echodownloader.core.get_video_title")
    @patch("echodownloader.core.show_downloading")
    @patch("echodownloader.core.show_fetching_info")
    def test_download_single_url(
        self,
        mocked_fetching: MagicMock,
        mocked_downloading: MagicMock,
        mocked_get_title: MagicMock,
        mocked_generate_path: MagicMock,
        mocked_download: MagicMock,
        mocked_complete: MagicMock,
    ) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.AUDIO,
        )

        download_yt_url(echo_media)

        mocked_fetching.assert_called_once_with(
            echo_media.url
        )
        mocked_get_title.assert_called_once_with(
            echo_media
        )
        mocked_generate_path.assert_called_once_with(
            echo_media
        )
        mocked_downloading.assert_called_once_with(
            echo_media.url
        )
        mocked_download.assert_called_once_with(
            echo_media
        )
        mocked_complete.assert_called_once()