# Fuente del sitio

Para publicar una nota aprobada:

1. Escribir la nota en un JSON (ver `agregar_nota.py`) y correr `python3 _fuente/agregar_nota.py nota.json`.
2. Si la nota usa una imagen nueva, ponerla en `img/`.
3. Reconstruir: `cd _fuente && OUT=/tmp/web IMG=../img FONTS=../fonts python3 static.py && cp -r /tmp/web/. ..`
4. Commit y push a `main`.
