# CHANGELOG

Todos los cambios relevantes de este proyecto se documentarán en este archivo.

El formato está basado en **Keep a Changelog** y este proyecto utiliza **Versionado Semántico (Semantic Versioning)**.

---

## [2.0.1] - 2026-08-04

### Changed

* Migración del proyecto a `pyproject.toml`.
* Reorganización de la estructura utilizando el diseño `src/`.
* Conversión de los modelos `EchoMedia` y `EchoFile` a `dataclass`.
* Refactorización del código para simplificar responsabilidades entre módulos.
* Actualización del README y de la documentación del proyecto.

### Fixed

* Corrección de múltiples pruebas unitarias tras la migración a `dataclass`.
* Validación mejorada de rutas y URLs.
* Correcciones menores relacionadas con nombres de archivo y generación de rutas de descarga.

---

## [2.0.0] - 2026-07-24

### Added

* Descarga de vídeo en formato MP4.
* Nuevo sistema de argumentos mediante subcomandos.
* Descarga desde una única URL o desde un archivo de texto.
* Soporte para retraso entre descargas.
* Gestión avanzada de errores.
* Salida por consola mejorada con colores.
* Compatibilidad con Linux, macOS y Windows.
* Incorporación de una batería completa de pruebas unitarias.

### Changed

* Refactorización completa de la arquitectura interna.
* Separación del proyecto en módulos (`cli`, `core`, `model`, `utils`, `view`, `exceptions` y `enums`).
* Mejora de la validación de argumentos y del tratamiento de URLs.

---

## [1.0.0] - 2026-07-19

### Added

* Primera versión pública.
* Descarga de audio en formato MP3 desde YouTube.
* Soporte para descarga mediante URL o archivo de texto.
