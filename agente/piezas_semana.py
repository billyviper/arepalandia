#!/usr/bin/env python3
"""Arma las piezas (imágenes listas para publicar) de la semana.

Uso: python3 agente/piezas_semana.py CARPETA_FOTOS
  CARPETA_FOTOS: la carpeta "Fotos nuestras" (arepa-carne-mechada.jpg, tequenos.jpg, ...).
Estados de WhatsApp: 1080x1920, pueden llevar precio.
Instagram (feed): 1080x1350, NUNCA llevan precio.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOTOS = sys.argv[1]
F = '/usr/share/fonts/opentype/inter/InterDisplay-'
ROJO = (150, 22, 42); AMA = (250, 190, 20); AZUL = (28, 42, 110); BLANCO = (255, 255, 255); ROSA = (255, 225, 228)
logo = Image.open(os.path.join(RAIZ, 'marca', 'logo.png')).convert('RGB')


def f(w, s): return ImageFont.truetype(F + w + '.otf', s)


def insignia(w):
    l = logo.resize((w, int(w * logo.height / logo.width)), Image.LANCZOS)
    pad = int(w * 0.06); b = Image.new('RGBA', (l.width + 2 * pad, l.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new('L', b.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *b.size), radius=pad * 2, fill=255)
    b.paste(Image.new('RGBA', b.size, BLANCO + (255,)), (0, 0), m); b.paste(l, (pad, pad)); return b


def franja(d, y, W, h=12):
    d.rectangle((0, y, W, y + h), fill=AMA); d.rectangle((0, y + h, W, y + 2 * h), fill=AZUL)


def centrado(d, W, y, txt, font, fill):
    d.text(((W - d.textlength(txt, font=font)) / 2, y), txt, font=font, fill=fill)


def pastilla(d, W, y, txt, font, bg, fg, padx=44, pady=22, x=None):
    w = d.textlength(txt, font=font); a = font.getbbox(txt); h = a[3] - a[1]
    x = (W - w) / 2 if x is None else x + padx
    d.rounded_rectangle((x - padx, y, x + w + padx, y + h + 2 * pady), radius=(h + 2 * pady) // 2, fill=bg)
    d.text((x, y + pady - a[1]), txt, font=font, fill=fg); return y + h + 2 * pady


def foto(nombre, tam, centro=(0.5, 0.5), recorte=None):
    im = Image.open(nombre if os.path.isabs(nombre) else os.path.join(FOTOS, nombre))
    im = ImageOps.exif_transpose(im).convert('RGB')
    if recorte:
        W, H = im.size; im = im.crop((int(recorte[0] * W), int(recorte[1] * H), int(recorte[2] * W), int(recorte[3] * H)))
    return ImageOps.fit(im, tam, Image.LANCZOS, centering=centro)


def estado(salida, img, etiqueta, titulo, lineas, precio, pie='Pedí por WhatsApp', centro=(0.5, 0.5), recorte=None):
    W, H = 1080, 1920
    c = Image.new('RGB', (W, H), ROJO); c.paste(foto(img, (W, 1080), centro, recorte), (0, 0))
    d = ImageDraw.Draw(c); franja(d, 1080, W)
    ins = insignia(360); c.paste(ins, (40, 60), ins)
    if etiqueta:
        pastilla(d, W, 980 - 90, etiqueta, f('Black', 46), AMA, ROJO, padx=34, pady=18, x=40)
    y = 1130
    tf = f('Black', 118 if len(titulo) <= 15 else 96)
    centrado(d, W, y, titulo, tf, BLANCO); y += 150
    for l in lineas:
        centrado(d, W, y, l, f('SemiBold', 50), ROSA); y += 64
    y += 26
    if precio:
        y = pastilla(d, W, y, precio, f('Black', 88), AMA, ROJO, padx=56, pady=18) + 46
    centrado(d, W, y, pie, f('Bold', 46), BLANCO); y += 62
    centrado(d, W, y, '091 507 257', f('Black', 72), AMA)
    c.save(os.path.join(RAIZ, 'piezas', salida), quality=88)


def feed(salida, img, etiqueta, titulo, sub, cta='Pedí por WhatsApp · 091 507 257', centro=(0.5, 0.5), recorte=None):
    W, H = 1080, 1350
    c = Image.new('RGB', (W, H), ROJO); c.paste(foto(img, (W, 800), centro, recorte), (0, 0))
    d = ImageDraw.Draw(c); franja(d, 800, W)
    ins = insignia(300); c.paste(ins, (W - ins.width - 30, 30), ins)
    if etiqueta:
        pastilla(d, W, 40, etiqueta, f('Black', 40), AZUL, BLANCO, padx=30, pady=16, x=34)
    y = 880
    centrado(d, W, y, titulo, f('Black', 116 if len(titulo) <= 13 else 92), BLANCO); y += 160
    centrado(d, W, y, sub, f('SemiBold', 44), ROSA); y += 100
    pastilla(d, W, y, cta, f('Black', 48), AMA, ROJO, padx=44, pady=26)
    c.save(os.path.join(RAIZ, 'piezas', salida), quality=88)


if __name__ == '__main__':
    salchi = os.environ.get('FOTO_SALCHIPAPA')  # cuadro sacado del reel
    estado('2026-12-01-a.jpg', 'arepa-carne-mechada.jpg', '¡VOLVIMOS!', 'Arepa rellena',
           ['Carne, pollo, cerdo o jamón', 'siempre con queso'], '$170', centro=(0.3, 0.5))
    feed('2026-12-01-b.jpg', 'arepa-jamon-y-queso.jpg', '¡VOLVIMOS!', 'Arepalandia', 'Arepas hechas en el momento, como en casa', centro=(0.5, 0.35))
    if salchi:
        estado('2026-12-02-a.jpg', salchi, 'ESTA NOCHE', 'Salchipapas',
               ['Papas, carne, salchicha, salsas', 'y huevo arriba · para compartir'], '$450', centro=(0.5, 0.55))
    estado('2026-12-03-a.jpg', 'empanadas.jpg', 'HOY JUEVES', '3 empanadas',
           ['Pollo, carne, cerdo', 'o jamón con queso'], '$250', centro=(0.5, 0.45))
    feed('2026-12-03-b.jpg', 'empanadas.jpg', 'JUEVES DE EMPANADAS', 'Empanadas', 'Doraditas, crocantes y bien rellenas', centro=(0.5, 0.4))
    feed('2026-12-04-a.jpg', 'arepa-perico.jpg', 'DESAYUNO VENEZOLANO', 'Arepa Perico', 'Huevo revuelto con tomate y cebolla', centro=(0.5, 0.45))
    estado('2026-12-04-b.jpg', 'arepa-perico.jpg', 'VIERNES', 'Arepa Perico',
           ['Huevo revuelto con tomate', 'y cebolla, bien venezolana'], '$180', centro=(0.45, 0.5))
    feed('2026-12-05-a.jpg', 'papas-y-salsas.jpg', 'PARA PICAR', 'Sábado de picada', 'Papas, salsas y arepitas para compartir', centro=(0.5, 0.55))
    estado('2026-12-05-b.jpg', 'tequenos.jpg', 'SÁBADO', 'Tequeños',
           ['5 de queso llanero', 'recién fritos'], '$140', centro=(0.5, 0.5))
    feed('2026-12-06-a.jpg', 'tequenos.jpg', 'DOMINGO', 'Tequeños', 'Queso llanero que se estira', centro=(0.5, 0.5))
    print('Listo')
