"""
Optimiza fotos nuevas para la landing.
Uso: pon la foto .jpg/.png en su carpeta (por ejemplo img/ositos/60.jpg) y corre:
    python optimizar_fotos.py
Crea la versión completa (.webp) y la mini (mini/NN.webp) y borra el original.
Requiere: pip install pillow
"""
import os, glob
from PIL import Image, ImageOps

CARPETAS = ["carrusel", "ositos", "arreglos", "flores", "peluches", "servicio", "nosotros", "novedades", "videos"]
for d in CARPETAS:
    ruta = os.path.join("img", d)
    os.makedirs(os.path.join(ruta, "mini"), exist_ok=True)
    for f in glob.glob(os.path.join(ruta, "*.jp*g")) + glob.glob(os.path.join(ruta, "*.png")):
        n = os.path.splitext(os.path.basename(f))[0]
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        grande = im.copy(); grande.thumbnail((1600, 1600) if d == "carrusel" else (1280, 1280))
        grande.save(os.path.join(ruta, n + ".webp"), "WEBP", quality=76, method=6)
        mini = im.copy(); mini.thumbnail((640, 640))
        mini.save(os.path.join(ruta, "mini", n + ".webp"), "WEBP", quality=72, method=6)
        os.remove(f)
        print("listo:", f)
