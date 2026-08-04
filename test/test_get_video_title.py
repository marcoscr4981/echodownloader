import unittest
from unittest.mock import MagicMock, patch

from yt_dlp.utils import DownloadError

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.exceptions.exceptions import DownloadError
from src.echodownloader.model.echomedia import EchoMedia
from src.echodownloader.utils.ydl_options import get_video_title


class TestGetVideoTitle(unittest.TestCase):

    @patch("echodownloader.utils.ydl_options.YoutubeDL")
    def test_get_video_title(
        self,
        mocked_youtube_dl: MagicMock,
    ) -> None:
        ydl_instance = (
            mocked_youtube_dl.return_value
            .__enter__.return_value
        )

        ydl_instance.extract_info.return_value = {
            "title": "Mi vídeo"
        }

        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.VIDEO,
        )

        get_video_title(echo_media)

        self.assertEqual(
            echo_media.title,
            "Mi vídeo",
        )

        ydl_instance.extract_info.assert_called_once_with(
            echo_media.url,
            download=False,
        )

    @patch("echodownloader.utils.ydl_options.YoutubeDL")
    def test_raise_error_when_info_is_none(
        self,
        mocked_youtube_dl: MagicMock,
    ) -> None:
        ydl_instance = (
            mocked_youtube_dl.return_value
            .__enter__.return_value
        )
        ydl_instance.extract_info.return_value = None

        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.VIDEO,
        )

        with self.assertRaises(DownloadError):
            get_video_title(echo_media)

    @patch("echodownloader.utils.ydl_options.YoutubeDL")
    def test_raise_error_when_title_is_missing(
        self,
        mocked_youtube_dl: MagicMock,
    ) -> None:
        ydl_instance = (
            mocked_youtube_dl.return_value
            .__enter__.return_value
        )
        ydl_instance.extract_info.return_value = {
            "id": "abc123"
        }

        echo_media = EchoMedia(
            url="https://youtu.be/abc123",
            media_type=MediaType.VIDEO,
        )

        with self.assertRaises(DownloadError):
            get_video_title(echo_media)

    @patch("echodownloader.utils.ydl_options.YoutubeDL")
    def test_convert_download_error_to_youtube_error(
        self,
        mocked_youtube_dl: MagicMock,
    ) -> None:
        ydl_instance = (
            mocked_youtube_dl.return_value
            .__enter__.return_value
        )

        ydl_instance.extract_info.side_effect = DownloadError(
            "Error de yt-dlp"
        )

        echo_media = EchoMedia(
            url="https://youtu.be/invalid",
            media_type=MediaType.VIDEO,
        )

        with self.assertRaises(DownloadError):
            get_video_title(echo_media)