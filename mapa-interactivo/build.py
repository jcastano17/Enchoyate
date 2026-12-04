"""Arma la página del mapa político del Magdalena (index.html) a partir del CSV de alcaldes.

Uso, desde la raíz del repositorio:
    python3 mapa-interactivo/build.py

Lee datos/alcaldes-magdalena-2024-2027.csv, mapa-interactivo/titulo.txt (título y entradilla,
separados por una línea con ---), mapa-interactivo/secciones.html y mapa-interactivo/municipios.json
(límites municipales: DANE, Marco Geoestadístico Nacional, vía geoBoundaries, CC BY 4.0).
Escribe mapa-interactivo/index.html, que carga municipios.json desde la misma carpeta.
"""
import csv, json, re, sys, unicodedata, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
GEO = HERE / 'municipios.json'

PARTY = [
    (r'\bde la u\b|unidad nacional|^la u$|^u$|partido de la u', 'Partido de la U'),
    (r'liberal(?! *nuevo)(?!ismo)', 'Partido Liberal'),
    (r'nuevo liberalismo', 'Nuevo Liberalismo'),
    (r'conservador', 'Partido Conservador'),
    (r'cambio radical', 'Cambio Radical'),
    (r'centro democr', 'Centro Democrático'),
    (r'dem[oó]crata colombiano', 'Partido Demócrata Colombiano'),
    (r'en marcha', 'En Marcha'),
    (r'verde ox[ií]geno', 'Verde Oxígeno'),
    (r'alianza verde|partido verde', 'Alianza Verde'),
    (r'fuerza ciudadana', 'Fuerza Ciudadana'),
    (r'fuerza de la paz', 'La Fuerza de la Paz'),
    (r'colombia humana', 'Colombia Humana'),
    (r'pacto hist', 'Pacto Histórico'),
    (r'\bpolo\b', 'Polo Democrático'),
    (r'\baico\b|autoridades ind[ií]genas', 'AICO'),
    (r'\bmais\b|alternativo ind[ií]gena', 'MAIS'),
    (r'\basi\b|alianza social independiente', 'ASI'),
    (r'colombia renaciente', 'Colombia Renaciente'),
    (r'justa libres', 'Colombia Justa Libres'),
    (r'\bmira\b', 'MIRA'),
    (r'ecologista', 'Partido Ecologista Colombiano'),
    (r'gente en movimiento', 'Gente en Movimiento'),
    (r'creemos', 'Creemos'),
    (r'salvaci[oó]n nacional', 'Salvación Nacional'),
    (r'dignidad', 'Dignidad y Compromiso'),
    (r'comunes', 'Comunes'),
    (r'liga de gobernantes', 'Liga de Gobernantes Anticorrupción'),
    (r'esperanza democr', 'Esperanza Democrática'),
    (r'colombia segura', 'Colombia Segura y Próspera'),
    (r'la fuerza\b', 'La Fuerza'),
]


def party_of(text):
    t = (text or '').strip().lower()
    for pat, name in PARTY:
        if re.search(pat, t):
            return name
    return None


def split_parties(text):
    if not text:
        return []
    parts = re.split(r'\s*(?:;|\+|,|/|\by\b|\be\b)\s*', text)
    out = []
    for p in parts:
        n = party_of(p)
        if n and n not in out:
            out.append(n)
    return out


def num(x):
    x = (x or '').strip().replace('%', '').replace(' ', '')
    if not x or x.lower() in ('nd', 'n/d', 's.d.', 'sd', '-', '—'):
        return None
    if ',' in x and '.' in x:
        x = x.replace('.', '').replace(',', '.')
    elif ',' in x:
        x = x.replace(',', '.')
    try:
        return round(float(x), 2)
    except ValueError:
        return None


def tipo_of(aval, coal):
    a = (aval or '').lower()
    if re.search(r'coalici[oó]n', a):
        return 'coalicion'
    if re.search(r'\bgsc\b|grupo significativo|firmas|movimiento significativo', a):
        return 'firmas'
    if party_of(aval):
        return 'partido'
    return 'firmas' if not coal else 'coalicion'


def canon(name):
    n = unicodedata.normalize('NFC', name.strip())
    return re.sub(r'\s*\(Distrito\)$', '', n)


# Clasificación revisada a mano contra la columna partidos_coalicion del CSV verificado.
# En coalición solo cuentan los partidos confirmados por al menos una fuente distinta de Wikipedia.
OVERRIDES = {
    'Santa Marta': {'tipo': 'coalicion', 'coal': ['Cambio Radical']},
    'Ciénaga': {'tipo': 'coalicion', 'coal': ['Colombia Renaciente']},
    'Algarrobo': {'tipo': 'coalicion', 'coal': ['Partido de la U', 'Alianza Verde']},
    'Pivijay': {'tipo': 'coalicion', 'coal': ['Cambio Radical']},
    'Concordia': {'tipo': 'coalicion', 'coal': ['Partido de la U']},
    'Zona Bananera': {'tipo': 'firmas', 'coal': []},
    'El Retén': {'tipo': 'firmas', 'coal': []},
    'Ariguaní': {'tipo': 'duda', 'coal': []},
    'El Banco': {'tipo': 'duda', 'coal': []},
}


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else ROOT / 'datos' / 'alcaldes-magdalena-2024-2027.csv'
    secciones, finding, out = HERE / 'secciones.html', HERE / 'titulo.txt', HERE
    feats_geo = json.load(open(GEO, encoding='utf-8'))
    geo_names = {f['properties']['municipio'] for f in feats_geo}

    rows = list(csv.DictReader(open(src, encoding='utf-8')))
    munis = []
    for r in rows:
        m = canon(r['municipio'])
        aval = (r.get('aval_2023') or '').strip()
        coal = (r.get('partidos_coalicion') or '').strip()
        t = tipo_of(aval, coal)
        enEj = (r.get('alcalde_en_ejercicio_dic_2026') or '').strip()
        ov = OVERRIDES.get(m)
        if ov:
            t = ov['tipo']
        munis.append({
            'm': m,
            'sub': (r.get('subregion') or '').strip(),
            'alc': (r.get('alcalde_electo_2023') or '').strip(),
            'aval': aval,
            'tipo': t,
            'partido': party_of(aval) if t == 'partido' else None,
            'coal': (ov['coal'] if ov else (split_parties(coal) if t == 'coalicion' else [])),
            'coalTxt': coal,
            'pct': num(r.get('porcentaje')),
            'seg': (r.get('segundo') or '').strip(),
            'segAval': (r.get('segundo_aval') or '').strip(),
            'segPct': num(r.get('segundo_porcentaje')),
            'cambios': (r.get('cambios_posteriores') or '').strip(),
            'enEj': enEj,
            'enEjAval': (r.get('aval_alcalde_en_ejercicio') or '').strip(),
            'ahora': (party_of(r.get('aval_alcalde_en_ejercicio')) if t == 'partido' else None),
            'estado': (r.get('estado_verificacion') or '').strip(),
            'url': (r.get('fuente_url') or '').strip(),
        })

    names = {x['m'] for x in munis}
    missing = geo_names - names
    extra = names - geo_names
    if missing or extra:
        print('WARN nombres sin cruzar: faltan', sorted(missing), '| sobran', sorted(extra))
    for x in munis:
        if x['tipo'] == 'partido' and not x['partido']:
            print('WARN partido sin normalizar:', x['m'], x['aval'])
        if x['tipo'] == 'coalicion' and not x['coal']:
            print('WARN coalición sin partidos:', x['m'], x['aval'])
        if x['tipo'] == 'partido' and x.get('ahora') and x['ahora'] != x['partido']:
            print('INFO aval actual distinto:', x['m'], x['partido'], '->', x['ahora'])

    tpl = (HERE / 'template.html').read_text(encoding='utf-8')
    data = json.dumps({'munis': munis}, ensure_ascii=False).replace('</', '<\\/')
    html = (tpl.replace('__DATA__', data)
               .replace('__FINDING__', pathlib.Path(finding).read_text(encoding='utf-8').split('---')[0].strip())
               .replace('__LEAD__', pathlib.Path(finding).read_text(encoding='utf-8').split('---')[1].strip())
               .replace('__SECCIONES__', pathlib.Path(secciones).read_text(encoding='utf-8')))
    (out / 'index.html').write_text(html, encoding='utf-8')

    from collections import Counter
    print('tipos', Counter(x['tipo'] for x in munis))
    pc = Counter()
    for x in munis:
        if x.get('ahora') or x['partido']:
            pc[(x.get('ahora') or x['partido']) + ' (propio)'] += 1
        for p in x['coal']:
            pc[p + ' (coal)'] += 1
    print('partidos', pc.most_common())
    print('bytes index', (out / 'index.html').stat().st_size)


if __name__ == '__main__':
    main()
