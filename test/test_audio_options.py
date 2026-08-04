import unittest

from src.echodownloader.enums.media_type import MediaType
from src.echodownloader.model.echomedia import EchoMedia
from src.echodownloader.utils.ydl_options import audio_options


class TestAudioOptions(unittest.TestCase):

    def test_build_audio_options(self) -> None:
        echo_media = EchoMedia(
            url="https://youtu.be/audio",
            media_type=MediaType.AUDIO,
        )
        echo_media.download_filepath = "/tmp/audio"

        options = audio_options(echo_media)

        self.assertEqual(
            options["outtmpl"],
            "/tmp/audio.%(ext)s",
        )

        self.assertEqual(
            options["format"],
            "bestaudio[ext=m4a]/bestaudio/best",
        )

        postprocessor = options["postprocessors"][0]

        self.assertEqual(
            postprocessor["key"],
            "FFmpegExtractAudio",
        )
        self.assertEqual(
            postprocessor["preferredcodec"],
            "mp3",
        )
        self.assertEqual(
            postprocessor["preferredquality"],
            "192",
        )