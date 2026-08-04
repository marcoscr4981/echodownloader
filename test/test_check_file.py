import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.echodownloader.exceptions.exceptions import FileValidationError
from src.echodownloader.utils.file_utilities import check_file


class TestCheckFile(unittest.TestCase):

    def test_valid_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "urls.txt"
            file_path.write_text(
                "https://youtu.be/abc123\n",
                encoding="utf-8"
            )

            check_file(str(file_path))

    def test_file_does_not_exist(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "missing.txt"

            with self.assertRaises(FileValidationError):
                check_file(str(file_path))

    def test_path_is_directory(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(FileValidationError):
                check_file(directory)

    def test_empty_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "empty.txt"
            file_path.touch()

            with self.assertRaises(FileValidationError):
                check_file(str(file_path))

    def test_none_path(self) -> None:
        with self.assertRaises(FileValidationError):
            check_file(None)

    def test_permission_error(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "urls.txt"
            file_path.write_text("url", encoding="utf-8")

            with patch.object(
                Path,
                "open",
                side_effect=PermissionError
            ):
                with self.assertRaises(FileValidationError):
                    check_file(str(file_path))