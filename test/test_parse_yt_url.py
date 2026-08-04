import unittest

from src.echodownloader.utils.parse_url import parse_yt_url
from src.echodownloader.exceptions.exceptions import ParseDataError


class TestParseYouTubeUrl(unittest.TestCase):

    def test_standard_youtube_url(self) -> None:
        result = parse_yt_url(
            "https://www.youtube.com/watch?v=abc123"
        )

        self.assertEqual(
            result,
            "https://www.youtube.com/watch?v=abc123"
        )

    def test_short_youtube_url(self) -> None:
        result = parse_yt_url(
            "https://youtu.be/abc123"
        )

        self.assertEqual(
            result,
            "https://www.youtube.com/watch?v=abc123"
        )

    def test_url_without_protocol(self) -> None:
        result = parse_yt_url(
            "youtube.com/watch?v=abc123"
        )

        self.assertEqual(
            result,
            "https://www.youtube.com/watch?v=abc123"
        )

    def test_mobile_youtube_url(self) -> None:
        result = parse_yt_url(
            "https://m.youtube.com/watch?v=abc123"
        )

        self.assertEqual(
            result,
            "https://www.youtube.com/watch?v=abc123"
        )

    def test_invalid_domain(self) -> None:
        with self.assertRaises(ParseDataError):
            parse_yt_url("https://example.com/video")

    def test_missing_video_id(self) -> None:
        with self.assertRaises(ParseDataError):
            parse_yt_url("https://youtube.com/watch")

    def test_none_url(self) -> None:
        with self.assertRaises(ParseDataError):
            parse_yt_url(None)