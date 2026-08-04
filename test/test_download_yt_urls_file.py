import unittest
from pathlib import Path
from unittest.mock import MagicMock, call, patch

from src.echodownloader.core import download_yt_urls_file
from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.exceptions.exceptions import DownloadError
from src.echodownloader.model.echofile import EchoFile
from src.echodownloader.model.echomedia import EchoMedia


class TestDownloadYtUrlsFile(unittest.TestCase):

    def create_echo_file(
        self,
        delay: float = 2.0,
        url_list: list[EchoMedia] | None = None,
    ) -> EchoFile:
        return EchoFile(
            file_path=Path("urls.txt"),
            media_type=MediaType.AUDIO,
            delay=delay,
            url_list=url_list or [],
        )

    @patch("echodownloader.core.sleep")
    @patch("echodownloader.core.download_yt_url")
    @patch("echodownloader.core.read_urls_from_file")
    def test_download_all_urls(
        self,
        mocked_read: MagicMock,
        mocked_download: MagicMock,
        mocked_sleep: MagicMock,
    ) -> None:
        first_media = EchoMedia(
            url="https://youtu.be/first",
            media_type=MediaType.AUDIO,
        )
        second_media = EchoMedia(
            url="https://youtu.be/second",
            media_type=MediaType.AUDIO,
        )

        echo_file = self.create_echo_file(
            url_list=[
                first_media,
                second_media,
            ]
        )

        download_yt_urls_file(echo_file)

        mocked_read.assert_called_once_with(echo_file)

        self.assertEqual(
            mocked_download.call_args_list,
            [
                call(first_media),
                call(second_media),
            ],
        )

        mocked_sleep.assert_called_once_with(2.0)

    @patch("echodownloader.core.sleep")
    @patch("echodownloader.core.download_yt_url")
    @patch("echodownloader.core.read_urls_from_file")
    def test_do_not_sleep_after_last_download(
        self,
        mocked_read: MagicMock,
        mocked_download: MagicMock,
        mocked_sleep: MagicMock,
    ) -> None:
        media = EchoMedia(
            url="https://youtu.be/only",
            media_type=MediaType.AUDIO,
        )

        echo_file = self.create_echo_file(
            url_list=[media]
        )

        download_yt_urls_file(echo_file)

        mocked_read.assert_called_once_with(echo_file)
        mocked_download.assert_called_once_with(media)
        mocked_sleep.assert_not_called()

    @patch("echodownloader.core.show_download_error")
    @patch("echodownloader.core.sleep")
    @patch("echodownloader.core.download_yt_url")
    @patch("echodownloader.core.read_urls_from_file")
    def test_continue_after_download_error(
        self,
        mocked_read: MagicMock,
        mocked_download: MagicMock,
        mocked_sleep: MagicMock,
        mocked_show_error: MagicMock,
    ) -> None:
        first_media = EchoMedia(
            url="https://youtu.be/invalid",
            media_type=MediaType.AUDIO,
        )
        second_media = EchoMedia(
            url="https://youtu.be/valid",
            media_type=MediaType.AUDIO,
        )

        echo_file = self.create_echo_file(
            url_list=[
                first_media,
                second_media,
            ]
        )

        mocked_download.side_effect = [
            DownloadError("Error en la primera URL"),
            None,
        ]

        download_yt_urls_file(echo_file)

        mocked_read.assert_called_once_with(echo_file)

        self.assertEqual(
            mocked_download.call_args_list,
            [
                call(first_media),
                call(second_media),
            ],
        )

        mocked_show_error.assert_called_once_with(
            "Error en la primera URL"
        )

        mocked_sleep.assert_called_once_with(2.0)

    @patch("echodownloader.core.sleep")
    @patch("echodownloader.core.download_yt_url")
    @patch("echodownloader.core.read_urls_from_file")
    def test_do_not_sleep_when_delay_is_zero(
        self,
        mocked_read: MagicMock,
        mocked_download: MagicMock,
        mocked_sleep: MagicMock,
    ) -> None:
        first_media = EchoMedia(
            url="https://youtu.be/first",
            media_type=MediaType.AUDIO,
        )
        second_media = EchoMedia(
            url="https://youtu.be/second",
            media_type=MediaType.AUDIO,
        )

        echo_file = self.create_echo_file(
            delay=0.0,
            url_list=[
                first_media,
                second_media,
            ],
        )

        download_yt_urls_file(echo_file)

        mocked_read.assert_called_once_with(echo_file)

        self.assertEqual(
            mocked_download.call_args_list,
            [
                call(first_media),
                call(second_media),
            ],
        )

        mocked_sleep.assert_not_called()


if __name__ == "__main__":
    unittest.main()