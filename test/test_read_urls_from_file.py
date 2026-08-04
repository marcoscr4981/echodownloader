import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.exceptions.exceptions import EmptyDataError
from src.echodownloader.model.echofile import EchoFile
from src.echodownloader.utils.file_utilities import read_urls_from_file


class TestReadUrlsFromFile(unittest.TestCase):

    def create_echo_file(self, content: str) -> EchoFile:
        temporary_file = tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            delete=False,
        )

        temporary_file.write(content)
        temporary_file.close()

        temporary_path = Path(temporary_file.name)

        self.addCleanup(
            lambda: temporary_path.unlink(missing_ok=True)
        )

        return EchoFile(
            file_path=temporary_path,
            media_type=MediaType.AUDIO,
            delay=0.0,
        )

    def test_read_single_valid_url(self) -> None:
        echo_file = self.create_echo_file(
            "https://youtu.be/abc123\n"
        )

        read_urls_from_file(echo_file)

        self.assertEqual(len(echo_file.url_list), 1)
        self.assertEqual(
            echo_file.url_list[0].url,
            "https://www.youtube.com/watch?v=abc123",
        )

    def test_read_multiple_valid_urls(self) -> None:
        echo_file = self.create_echo_file(
            "https://youtu.be/abc123\n"
            "https://www.youtube.com/watch?v=xyz789\n"
        )

        read_urls_from_file(echo_file)

        self.assertEqual(len(echo_file.url_list), 2)

    def test_ignore_empty_lines(self) -> None:
        echo_file = self.create_echo_file(
            "\n"
            "   \n"
            "https://youtu.be/abc123\n"
            "\n"
        )

        read_urls_from_file(echo_file)

        self.assertEqual(len(echo_file.url_list), 1)

    def test_ignore_comments(self) -> None:
        echo_file = self.create_echo_file(
            "# Comentario\n"
            "   # Otro comentario\n"
            "https://youtu.be/abc123\n"
        )

        read_urls_from_file(echo_file)

        self.assertEqual(len(echo_file.url_list), 1)

    def test_ignore_duplicate_urls(self) -> None:
        echo_file = self.create_echo_file(
            "https://youtu.be/abc123\n"
            "https://www.youtube.com/watch?v=abc123\n"
            "https://youtu.be/abc123\n"
        )

        read_urls_from_file(echo_file)

        self.assertEqual(len(echo_file.url_list), 1)

    def test_preserve_url_order(self) -> None:
        echo_file = self.create_echo_file(
            "https://youtu.be/first\n"
            "https://youtu.be/second\n"
            "https://youtu.be/first\n"
        )

        read_urls_from_file(echo_file)

        self.assertEqual(
            [media.url for media in echo_file.url_list],
            [
                "https://www.youtube.com/watch?v=first",
                "https://www.youtube.com/watch?v=second",
            ],
        )

    def test_raise_error_when_file_has_no_valid_urls(self) -> None:
        echo_file = self.create_echo_file(
            "\n"
            "# Solo comentarios\n"
            "https://example.com/video\n"
        )

        with patch(
            "echodownloader.utils.file_utilities.show_error"
        ):
            with self.assertRaises(EmptyDataError):
                read_urls_from_file(echo_file)

    def test_continue_when_one_url_is_invalid(self) -> None:
        echo_file = self.create_echo_file(
            "https://example.com/video\n"
            "https://youtu.be/abc123\n"
        )

        with patch(
            "echodownloader.utils.file_utilities.show_error"
        ) as mocked_show_error:
            read_urls_from_file(echo_file)

        self.assertEqual(len(echo_file.url_list), 1)
        mocked_show_error.assert_called_once()

    def test_raise_error_when_file_path_is_none(self) -> None:
        with self.assertRaises(EmptyDataError):
            EchoFile(
                file_path=None,
                media_type=MediaType.AUDIO,
                delay=0.0,
            )

    def test_created_media_uses_file_media_type(self) -> None:
        source_file = self.create_echo_file(
            "https://youtu.be/abc123\n"
        )

        echo_file = EchoFile(
            file_path=source_file.file_path,
            media_type=MediaType.VIDEO,
            delay=0.0,
        )

        read_urls_from_file(echo_file)

        self.assertIs(
            echo_file.url_list[0].media_type,
            MediaType.VIDEO,
        )


if __name__ == "__main__":
    unittest.main()