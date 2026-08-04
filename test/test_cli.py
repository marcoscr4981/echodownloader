# tests/test_cli.py

import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

from src.echodownloader.cli import config_parser
from src.echodownloader.enums.media_type import MediaType

# python3 -m unittest test.test_cli || python -m unittest || python -m unittest discover -s tests -v

class TestCliParser(unittest.TestCase):

    def setUp(self) -> None:
        self.parser = config_parser()

    def test_parse_audio_url(self) -> None:
        args = self.parser.parse_args([
            MediaType.AUDIO.value,
            "url",
            "https://www.youtube.com/watch?v=test"
        ])

        self.assertEqual(args.media, MediaType.AUDIO.value)
        self.assertEqual(args.source, "url")
        self.assertEqual(
            args.value,
            "https://www.youtube.com/watch?v=test"
        )

    def test_parse_video_url(self) -> None:
        args = self.parser.parse_args([
            MediaType.VIDEO.value,
            "url",
            "https://www.youtube.com/watch?v=test"
        ])

        self.assertEqual(args.media, MediaType.VIDEO.value)
        self.assertEqual(args.source, "url")
        self.assertEqual(
            args.value,
            "https://www.youtube.com/watch?v=test"
        )

    def test_parse_audio_file_with_delay(self) -> None:
        args = self.parser.parse_args([
            MediaType.AUDIO.value,
            "file",
            "urls.txt",
            "--delay",
            "2.5"
        ])

        self.assertEqual(args.media, MediaType.AUDIO.value)
        self.assertEqual(args.source, "file")
        self.assertEqual(args.value, "urls.txt")
        self.assertEqual(args.delay, 2.5)

    def test_file_delay_defaults_to_zero(self) -> None:
        args = self.parser.parse_args([
            MediaType.VIDEO.value,
            "file",
            "urls.txt"
        ])

        self.assertEqual(args.delay, 0.0)

    def test_media_type_is_required(self) -> None:
        stderr = StringIO()

        with redirect_stderr(stderr):
            with self.assertRaises(SystemExit) as context:
                self.parser.parse_args([])

        self.assertEqual(context.exception.code, 2)

    def test_source_type_is_required(self) -> None:
        stderr = StringIO()

        with redirect_stderr(stderr):
            with self.assertRaises(SystemExit) as context:
                self.parser.parse_args([
                    MediaType.AUDIO.value
                ])

        self.assertEqual(context.exception.code, 2)

    def test_invalid_media_type(self) -> None:
        stderr = StringIO()

        with redirect_stderr(stderr):
            with self.assertRaises(SystemExit) as context:
                self.parser.parse_args([
                    "image",
                    "url",
                    "example"
                ])

        self.assertEqual(context.exception.code, 2)

    def test_invalid_argument_shows_custom_error(self) -> None:
        stderr = StringIO()

        with redirect_stderr(stderr):
            with self.assertRaises(SystemExit):
                self.parser.parse_args(["invalid"])

        output = stderr.getvalue()

        self.assertIn("Argumento no válido", output)
        self.assertIn("Para más ayuda", output)

    def test_help_output(self) -> None:
        stdout = StringIO()

        with redirect_stdout(stdout):
            with self.assertRaises(SystemExit) as context:
                self.parser.parse_args(["--help"])

        output = stdout.getvalue()

        self.assertEqual(context.exception.code, 0)
        self.assertIn("Descarga audio o vídeo", output)
        self.assertIn("audio url", output)
        self.assertIn("video file", output)


if __name__ == "__main__":
    unittest.main()