from importlib.metadata import metadata, PackageNotFoundError, version


DISTRIBUTION_NAME = "echodownloader-project"
PROJECT_NAME = "EchoDownloader"

try:
    project_metadata = metadata(DISTRIBUTION_NAME)

    VERSION = version(DISTRIBUTION_NAME)
    DESCRIPTION = (
        project_metadata.get("Summary")
        or "Descargador de audio y vídeo de YouTube"
    )
    AUTHOR = (
        project_metadata.get("Author")
        or "Marcos Cuadrado Rey"
    )
    AUTHOR_EMAIL = (
        project_metadata.get("Author-email")
        or "marcoscr4981@gmail.com"
    )

except PackageNotFoundError:
    VERSION = "2.0.1"
    DESCRIPTION = "Descargador de audio y vídeo de YouTube"
    AUTHOR = "Marcos Cuadrado Rey"
    AUTHOR_EMAIL = "marcoscr4981@gmail.com"


AUTHOR_URL = "https://github.com/marcoscr4981"
RELEASE_DATE = "2026-07-24"
REPOSITORY_URL = (
    "https://github.com/marcoscr4981/echodownloader"
)