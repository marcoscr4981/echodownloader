from argparse import ArgumentParser, Namespace

from .config import PROJECT_NAME, VERSION_PROJECT
from .enums.media_type import MediaType
from .utils.screen_colors import RUNNING_COLOR, RESET_COLOR

from .model.parser import Parser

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

def check_args(args:Namespace) -> None:
    type_file = MediaType(args.media)
    
    if args.media == type_file.AUDIO.value:
        check_options(args)
    elif args.media == type_file.VIDEO.value:
        check_options(args)

def check_options(args:Namespace) -> None:
    if args.source == 'url':
        pass
    if args.source == 'file':
        pass

def main() -> None:
    parser:ArgumentParser = config_parser()
    args: Namespace = parser.parse_args()

    print(args)
    