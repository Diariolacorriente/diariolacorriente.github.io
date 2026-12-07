"""Genera la pieza de Instagram (1080x1350) y el texto de cada nota.
Salida: OUT/ig/<slug>.jpg y OUT/ig/cola.json (lo que el robot publica)."""
import json, os, re
from PIL import Image, ImageDraw, ImageFont, ImageOps

F = os.path.join(os.path.dirname(__file__), 'fonts_ttf')
def font(n, s): return ImageFont.truetype(os.path.join(F, n), s)
ANTON = 'anton-latin-400-normal.ttf'
OSW = 'oswald-latin-700-normal.ttf'
OSW5 = 'oswald-latin-500-normal.ttf'
SERIF_B = 'source-serif-4-latin-700-normal.ttf'
SERIF = 'source-serif-4-latin-400-normal.ttf'
RED, INK, PAPER, GREY = (200, 16, 46), (17, 17, 17), (255, 255, 255), (90, 90, 90)
SITE = 'https://diariolacorriente.github.io'

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def fit_title(d, text, width, max_h):
    for s in range(78, 40, -2):
        f = font(SERIF_B, s); ls = wrap(d, text, f, width)
        if len(ls) * s * 1.12 <= max_h: return f, ls, s
    return f, ls[:5], s

def pieza(n, img_dir, out_path):
    W, H, M = 1080, 1350, 60
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    # cabecera
    d.rectangle([0, 0, W, 10], fill=INK)
    d.text((M, 34), 'LA CORRIENTE', font=font(ANTON, 64), fill=INK)
    d.text((M + 2, 112), 'DE TARAPACÁ', font=font(OSW5, 26), fill=RED)
    sec = f"{n['seccion'].upper()} · {n['region'].upper()}"
    fs = font(OSW, 26); d.text((W - M - d.textlength(sec, font=fs), 60), sec, font=fs, fill=GREY)
    d.rectangle([M, 160, W - M, 163], fill=INK)
    # imagen
    top, ih = 190, 600
    src = Image.open(os.path.join(img_dir, n['img'])).convert('RGB')
    im.paste(ImageOps.fit(src, (W - 2 * M, ih), centering=(0.5, 0.45)), (M, top))
    # etiqueta de tipo
    tag = n.get('tipo', 'Nota').upper(); ft = font(OSW, 26)
    tw = d.textlength(tag, font=ft)
    d.rectangle([M, top + ih - 18, M + tw + 36, top + ih + 26], fill=RED)
    d.text((M + 18, top + ih - 14), tag, font=ft, fill=PAPER)
    # titular
    y = top + ih + 56
    f, ls, s = fit_title(d, n['titulo'], W - 2 * M, 330)
    for l in ls: d.text((M, y), l, font=f, fill=INK); y += int(s * 1.12)
    # bajada (lo que quepa)
    y += 14; fb = font(SERIF, 30)
    room = (H - 120) - y
    full = wrap(d, n['bajada'], fb, W - 2 * M); bl = full[:max(0, room // 40)]
    if len(bl) < 2 and len(full) > 1: bl = []
    elif len(bl) < len(full): bl[-1] = bl[-1].rstrip('.,;') + '…'
    for l in bl: d.text((M, y), l, font=fb, fill=GREY); y += 40
    # pie
    d.rectangle([0, H - 90, W, H], fill=RED)
    pie = 'NOTA COMPLETA EN EL LINK DE LA BIO'; fp = font(OSW, 30)
    d.text(((W - d.textlength(pie, font=fp)) / 2, H - 70), pie, font=fp, fill=PAPER)
    im.save(out_path, quality=90)

def texto(n):
    tags = n.get('hashtags') or ['#Tarapacá', '#Iquique', '#LaCorriente']
    return (f"{n['titulo']}\n\n{n['bajada']}\n\n📰 Nota completa en el link de la bio.\n"
            f"Redacción La Corriente\n\n{' '.join(tags)}")

def generar(notas, img_dir, out_dir):
    os.makedirs(os.path.join(out_dir, 'ig'), exist_ok=True)
    cola = []
    for n in notas:
        if n.get('instagram', True) is False: continue
        pieza(n, img_dir, os.path.join(out_dir, 'ig', n['slug'] + '.jpg'))
        cola.append({'slug': n['slug'], 'imagen': f"{SITE}/ig/{n['slug']}.jpg",
                     'texto': texto(n)})
    json.dump(cola, open(os.path.join(out_dir, 'ig', 'cola.json'), 'w'), ensure_ascii=False, indent=1)
    return cola

if __name__ == '__main__':
    import notas
    c = generar(notas.NOTAS, 'img', '/home/claude/igtest')
    print(len(c))
