import unittest

from src.echodownloader.utils.file_utilities import sanitize_filename


class TestSanitizeFilename(unittest.TestCase):

    def test_keep_valid_filename(self) -> None:
        result = sanitize_filename("Mi video de YouTube")

        self.assertEqual(
            result,
            "Mi video de YouTube",
        )

    def test_remove_invalid_characters(self) -> None:
        result = sanitize_filename(
            'Video: prueba <uno> / dos? "final"'
        )

        self.assertEqual(
            result,
            "Video prueba uno dos final",
        )

    def test_normalize_accents(self) -> None:
        result = sanitize_filename(
            "Canción número veintidós"
        )

        self.assertEqual(
            result,
            "Cancion numero veintidos",
        )

    def test_replace_multiple_spaces(self) -> None:
        result = sanitize_filename(
            "Mi     video\tde\nprueba"
        )

        self.assertEqual(
            result,
            "Mi video de prueba",
        )

    def test_limit_filename_length(self) -> None:
        result = sanitize_filename("a" * 150)

        self.assertEqual(len(result), 100)

    def test_remove_trailing_spaces_and_dots(self) -> None:
        result = sanitize_filename(
            "Nombre del archivo...   "
        )

        self.assertEqual(
            result,
            "Nombre del archivo",
        )

    def test_return_default_name_when_result_is_empty(self) -> None:
        result = sanitize_filename('<>:"/\\|?*')

        self.assertEqual(result, "download")