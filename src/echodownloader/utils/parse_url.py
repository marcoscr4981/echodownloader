from urllib.parse import urlparse, parse_qs, ParseResult

from ..exceptions.exceptions import ParseDataError


def parse_yt_url(url:str) -> str:
    if url is None:
        raise ParseDataError("No se ha proporcionado ninguna URL")

    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    parsed:ParseResult = urlparse(url)
    domain:str = parsed.netloc.replace('www.', '')

    if domain in ('youtube.com', 'm.youtube.com'):
        query_params:dict = parse_qs(parsed.query)
        video_id: str | None = query_params.get("v", [None])[0]
    elif domain == 'youtu.be':
        video_id:str = parsed.path.lstrip('/')
    else:
        raise ParseDataError(f"{url} > Dominio de YouTube no reconocido")
    
    if not video_id:
        raise ParseDataError(f"{url} > No se ha podido extraer el ID del video de la URL")
    
    return f"https://www.youtube.com/watch?v={video_id}"
