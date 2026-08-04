#!/usr/bin/env python3
"""EchoDownloader

Descarga el audio/videos de videos de YouTube en mp3.
Utiliza la librería 'yt-dlp' para la descarga.

Autor: Marcos Cuadrado Rey
Versión: v1.1
Licencia: MIT
"""
import signal
import sys
from types import FrameType
from typing import Optional

from .cli import main
from .utils.screen_colors import ERROR_COLOR, RESET_COLOR


def def_handler(sig:int, frame:Optional[FrameType]) -> None:
    print(f"\n\n{ERROR_COLOR}[!] Saliendo...\n{RESET_COLOR}")
    sys.exit(1)


if __name__ == '__main__':
    signal.signal(signal.SIGINT, def_handler)
    main()
