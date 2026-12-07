"""Agrega una nota aprobada a notas.py.
Uso: python3 agregar_nota.py nota.json
nota.json: {slug, seccion, region, fecha, tipo, titulo, bajada, img, credito, cuerpo (HTML), fuentes: [[titulo, url], ...], autor (opcional)}
La nota nueva queda primera (portada). Si el slug ya existe, no hace nada."""
import json, sys, pprint, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from notas import NOTAS
n = json.load(open(sys.argv[1]))
if any(x['slug'] == n['slug'] for x in NOTAS):
    print('Ya existe:', n['slug']); sys.exit(0)
n['fuentes'] = [tuple(f) for f in n.get('fuentes', [])]
n.setdefault('laminas', [])
NOTAS.insert(0, n)
open(os.path.join(here, 'notas.py'), 'w').write('NOTAS = ' + pprint.pformat(NOTAS, width=120, sort_dicts=False) + '\n')
print('Agregada:', n['slug'])
