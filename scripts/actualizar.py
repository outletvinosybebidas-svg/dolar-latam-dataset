"""Descarga las series publicadas por dolaramerica.com, las valida y actualiza data/.
Sólo usa la biblioteca estándar. Si una serie viene vacía, más corta o con formato
inesperado, no pisa el archivo existente y termina con error."""
import collections, csv, datetime as dt, io, json, pathlib, sys, urllib.request

BASE = 'https://dolaramerica.com/data/'
RAIZ = pathlib.Path(__file__).resolve().parent.parent / 'data'

def bajar(nombre):
    req = urllib.request.Request(BASE + nombre, headers={'User-Agent': 'dolar-latam-dataset (GitHub Actions)'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode('utf-8')

def validar(nombre, texto, columnas, minimo):
    filas = list(csv.DictReader(io.StringIO(texto)))
    if not filas or list(filas[0]) != columnas:
        raise ValueError(f'{nombre}: columnas inesperadas')
    if len(filas) < minimo:
        raise ValueError(f'{nombre}: sólo {len(filas)} filas (mínimo {minimo})')
    for f in filas:
        dt.date.fromisoformat(f['fecha'])
        if float(f[columnas[-1]]) <= 0:
            raise ValueError(f'{nombre}: valor no positivo el {f["fecha"]}')
    return filas

def filas_actuales(ruta):
    return max(0, len(ruta.read_text('utf-8').splitlines()) - 1) if ruta.exists() else 0

def main():
    RAIZ.mkdir(exist_ok=True); (RAIZ / 'paises').mkdir(exist_ok=True)
    series = [
        ('historico.csv', 'dolar-latam-diario.csv', ['fecha', 'codigo', 'pais', 'moneda', 'tipo', 'venta'], 5000),
        ('dolar-blue-historico.csv', 'argentina-dolar-blue.csv', ['fecha', 'venta'], 5000),
        ('riesgo-pais-historico.csv', 'argentina-riesgo-pais.csv', ['fecha', 'puntos'], 7000),
    ]
    listas = []
    for origen, destino, columnas, minimo in series:
        texto = bajar(origen)
        antes = filas_actuales(RAIZ / destino)
        filas = validar(origen, texto, columnas, max(minimo, int(antes * 0.98)))
        listas.append((destino, columnas, texto, filas))
    resumen = {'fuente': 'https://dolaramerica.com', 'licencia': 'CC BY 4.0', 'archivos': {}}
    for destino, _, texto, filas in listas:
        (RAIZ / destino).write_text(texto, 'utf-8')
        fechas = [f['fecha'] for f in filas]
        resumen['archivos'][destino] = {'filas': len(filas), 'desde': min(fechas), 'hasta': max(fechas)}
    por_pais = collections.defaultdict(list)
    for f in listas[0][3]:
        por_pais[f['codigo']].append(f)
    for codigo, filas in por_pais.items():
        with open(RAIZ / 'paises' / f'{codigo}.csv', 'w', newline='', encoding='utf-8') as h:
            w = csv.writer(h, lineterminator='\n'); w.writerow(['fecha', 'tipo', 'venta'])
            w.writerows([f['fecha'], f['tipo'], f['venta']] for f in filas)
    (RAIZ / 'resumen.json').write_text(json.dumps(resumen, ensure_ascii=False, indent=2) + '\n', 'utf-8')
    print(json.dumps(resumen['archivos'], indent=1))

if __name__ == '__main__':
    try: main()
    except Exception as e: sys.exit(f'ERROR: {e}')
