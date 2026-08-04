import unittest

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.model.echomedia import EchoMedia
from src.echodownloader.utils.ydl_options import video_options


class TestVideoOptions(unittest.TestCase):

    def test_build_video_options(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/video",
            media_type=MediaType.VIDEO,
        )
        echo_media.download_filepath = "/tmp/video"

        options = video_options(echo_media)

        self.assertEqual(
            options["outtmpl"],
            "/tmp/video.%(ext)s",
        )

        self.assertEqual(
            options["format"],
            "bestvideo+bestaudio/best",
        )

        self.assertEqual(
            options["merge_output_format"],
            "mp4",
        )