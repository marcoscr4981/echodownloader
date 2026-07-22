from argparse import ArgumentParser, Namespace

from .config import PROJECT_NAME, VERSION_PROJECT
from .core import run
from .view.display import banner
from .enums.media_type import MediaType
from .exceptions.exceptions import EmptyDataError, FileValidationError, ParseDataError, DownloadError
from .model.echofile import EchoFile
from .model.echomedia import EchoMedia
from .model.parser import Parser
from .utils.file_utilities import check_file
from .utils.parse_url import parse_yt_url
from .utils.screen_colors import RUNNING_COLOR, RESET_COLOR
from .utils.system_utilities import exit_error, clear_screen

def add_source_parsers(media_parser: ArgumentParser) -> None:
    source_subparsers = media_parser.add_subparsers(
        dest="source",
        required=True
    )

    url_parser = source_subparsers.add_parser(
        "url",
        help="Descargar desde una URL"
    )
    url_parser.add_argument(
        "value",
        type=str,
        help="URL de YouTube"
    )

    file_parser = source_subparsers.add_parser(
        "file",
        help="Descargar desde un archivo de texto"
    )
    file_parser.add_argument(
        "value",
        type=str,
        help="Archivo de texto con URLs"
    )
    file_parser.add_argument(
        "-d",
        "--delay",
        type=float,
        default=0.0,
        help="Espera entre descargas en segundos"
    )

def config_parser() -> ArgumentParser:
    parser = Parser(prog=PROJECT_NAME)

    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"{RUNNING_COLOR}{PROJECT_NAME} {VERSION_PROJECT}{RESET_COLOR}",
        help=f"Versión de {PROJECT_NAME}"
    )

    media_subparsers = parser.add_subparsers(
        dest="media",
        required=True
    )

    for media in MediaType:
        media_parser = media_subparsers.add_parser(
            media.value,
            help=media.description
        )
        add_source_parsers(media_parser)

    return parser

def build_download_request(args:Namespace) -> EchoMedia | EchoFile:
    media_type:MediaType = MediaType(args.media)
    
    if args.source == 'url':
        url:str = parse_yt_url(args.value)

        return EchoMedia(url, media_type)
    elif args.source == 'file':
        file_path:str = args.value
        check_file(file_path)

        return EchoFile(file_path, media_type, delay=args.delay)

    raise ValueError(f"Origen no reconocido: {args.source}")

def main() -> None:
    clear_screen()
    banner()
    
    parser:ArgumentParser = config_parser()
    args:Namespace = parser.parse_args()

    try:
        download_data:EchoMedia|EchoFile = build_download_request(args)
        run(download_data)
    except (EmptyDataError, FileValidationError, ParseDataError, ValueError, DownloadError) as e:
        exit_error(str(e))
    