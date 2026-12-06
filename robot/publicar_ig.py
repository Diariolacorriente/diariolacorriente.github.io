"""Publica en Instagram las notas nuevas del sitio.
Lee ig/cola.json, salta las que ya están en ig/publicados.json y publica
como máximo MAX_POR_VEZ. Necesita los secretos IG_USER_ID e IG_TOKEN."""
import json, os, sys, time, urllib.request, urllib.parse, urllib.error

API = 'https://graph.instagram.com/v23.0'
MAX_POR_VEZ = 2
TOKEN, USER = os.environ.get('IG_TOKEN'), os.environ.get('IG_USER_ID')

def llamar(metodo, ruta, datos=None):
    datos = dict(datos or {}, access_token=TOKEN)
    q = urllib.parse.urlencode(datos)
    url = f'{API}/{ruta}' + (f'?{q}' if metodo == 'GET' else '')
    req = urllib.request.Request(url, data=q.encode() if metodo == 'POST' else None, method=metodo)
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        sys.exit(f'Error de Instagram ({e.code}): {e.read().decode()[:400]}')

def esperar_imagen(url, minutos=15):
    for _ in range(minutos * 4):
        try:
            if urllib.request.urlopen(url, timeout=20).status == 200: return
        except Exception: pass
        time.sleep(15)
    sys.exit(f'La imagen no apareció publicada en el sitio: {url}')

def main():
    if not (TOKEN and USER):
        print('Faltan los secretos IG_TOKEN / IG_USER_ID: no se publica nada.'); return
    cola = json.load(open('ig/cola.json'))
    pub_path = 'ig/publicados.json'
    hechos = json.load(open(pub_path)) if os.path.exists(pub_path) else {}
    pendientes = [n for n in cola if n['slug'] not in hechos][:MAX_POR_VEZ]
    if not pendientes: print('Nada nuevo que publicar.'); return
    for n in pendientes:
        print('Publicando', n['slug'])
        esperar_imagen(n['imagen'])
        cont = llamar('POST', f'{USER}/media', {'image_url': n['imagen'], 'caption': n['texto']})['id']
        for _ in range(30):
            if llamar('GET', cont, {'fields': 'status_code'}).get('status_code') == 'FINISHED': break
            time.sleep(5)
        media = llamar('POST', f'{USER}/media_publish', {'creation_id': cont})['id']
        hechos[n['slug']] = {'media_id': media, 'fecha': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}
        json.dump(hechos, open(pub_path, 'w'), ensure_ascii=False, indent=1)
        print('  listo:', media)

main()
