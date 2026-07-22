# EchoDownloader

- [01 Descripción](#01-descripción)
- [02 Instalación](#02-instalación)
- [03 Uso](#03-uso)
- [04 Estructura del proyecto](#04-estructura-del-proyecto) 
- [05 Autor](#05-autor)
- [06 Licencia](#06-licencia)

## 01 Descripción

**EchoDownloader** es una herramienta de línea de comandos escrita en Python que permite descargar el **audio** o el **vídeo** de uno o varios vídeos de YouTube utilizando la librería **yt-dlp**. Es ideal para crear una biblioteca local de música, podcasts o vídeos.

**Versión:** v2.0
**Última revisión:** 23/07/2026

### Actualizaciones

- Nueva gestión de argumentos mediante subcomandos.
- Soporte para descarga de vídeo.
- Refactorización de la arquitectura interna.
- Mejora en la gestión de errores.
- Incorporación de pruebas unitarias.

### Características

- Descarga **audio** en formato **MP3** (192 kbps).
- Descarga **vídeo** en formato **MP4** con la mejor calidad disponible.
- Permite descargar desde una única URL o desde un archivo de texto con múltiples URLs.
- Evita sobrescribir archivos existentes generando automáticamente un nombre único.
- Interfaz de consola limpia con mensajes informativos y de error personalizados.
- Gestión de errores clara y controlada.
- Compatible con **Linux**, **macOS** y **Windows**.

### Requisitos

- **Python** 3.10 o superior
- **FFmpeg** instalado y accesible desde la línea de comandos
- **Recomendado:** Utilizar un entorno virtual (`venv`).

### Librerías externas
- **certifi:** Proporciona un almacén actualizado de certificados raíz para conexiones HTTPS seguras.
- **colored:** Añade colores y formato al texto mostrado en la consola.
- **typing_extensions:** Proporciona características de tipado compatibles con distintas versiones de Python.
- **yt-dlp:** Biblioteca utilizada para descargar contenido multimedia de YouTube y de otros muchos sitios web.

## 02 Instalación

### Clonar el repositorio de GitHub

```bash
git clone https://github.com/marcoscr4981/echodownloader.git

cd echodownloader
```

> Se recomienda crear un entorno virtual antes de instalar las dependencias.
> ```bash
> python3 -m venv <nombre_entorno>
> ```

### Instalar las dependencias

```bash
pip install -r requirements.txt
```

## 03 Uso

Si utilizas un entorno virtual, recuerda activarlo antes de ejecutar la aplicación.

```bash
# Windows
.\<nombre_entorno>\Scripts\activate

# Linux / macOS
source <nombre_entorno>/bin/activate
```

Para desactivar el entorno virtual:

```bash
deactivate
```

### Descargar desde una url

```bash
python -m echodownloader audio|video url "https://www.youtube.com/watch?v=XXXXX"
```

> La URL deberá ir entre comillas dobles

### Descargar desde un archivo de texto ('.txt)

```bash
python -m echodownloader audio|video file urls.txt
```

- El archivo de texto debe contener **una URL por línea**.

Puedes añadir un retraso entre descargas mediante el parámetro `-d`:

```bash
python -m echodownloader audio|video file urls.txt -d 3
```

En este ejemplo se esperarán **3 segundos** entre cada descarga.

### Mostrar la ayuda

También puedes utilizar la forma abreviada:

```bash
python -m echodownloader --help
````

```bash
python -m echodownloader -h
```

### Mostrar la versión

```bash
python -m echodownloader --version
```

O bien:

```bash
python -m echodownloader -v
```

## 04 Estructura del proyecto

```text
EchoDownloader/
├── echodownloader/
│   ├── __main__.py              # Punto de entrada de la aplicación
│   ├── cli.py                   # Procesamiento de argumentos de línea de comandos
│   ├── core.py                  # Orquestación del flujo principal de la aplicación
│   ├── config.py                # Información y configuración del proyecto
│   ├── enums/
│   │   └── media_type.py        # Enumeración de tipos de descarga (audio/vídeo)
│   ├── exceptions/
│   │   └── exceptions.py        # Excepciones personalizadas de la aplicación
│   ├── model/
│   │   ├── echomedia.py         # Modelo de un elemento multimedia
│   │   ├── echofile.py          # Modelo de un archivo con listas de URLs
│   │   └── parser.py            # ArgumentParser personalizado
│   ├── utils/
│   │   ├── file_utilities.py    # Utilidades para archivos y nombres de descarga
│   │   ├── parse_url.py         # Validación y análisis de URLs de YouTube
│   │   ├── screen_colors.py     # Códigos ANSI para salida en color
│   │   ├── system_utilities.py  # Utilidades del sistema operativo
│   │   └── ydl_options.py       # Integración y configuración de yt-dlp
│   └── view/
│       └── display.py           # Presentación de mensajes en consola
├── test/                        # Pruebas unitarias
├── LICENSE.txt                  # Licencia del proyecto (MIT)
├── README.md                    # Documentación del proyecto
└── requirements.txt             # Dependencias del proyecto
```

## 05 Autor

- **Nombre:** Marcos Cuadrado Rey
- **Email:** marcoscr4981@gmail.com
- **GitHub:** https://github.com/marcoscr4981

## 06 Licencia

- **Licencia:** MIT

---

> Última actualización: 23 de Julio de 2026
