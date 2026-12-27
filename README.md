# Dólar en América Latina: datos diarios abiertos

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25690510.svg)](https://doi.org/10.5281/zenodo.25690510)

Cotización diaria del dólar en 16 países de América Latina, dólar blue de Argentina desde 2011 y riesgo país de Argentina desde 1999. Archivos CSV que se actualizan solos una vez por día. Los publica [dolaramerica.com](https://dolaramerica.com).

*Daily US dollar exchange rates for 16 Latin American countries (including parallel markets), plus Argentina's "blue" dollar since 2011 and country risk since 1999. CSV, updated daily, CC BY 4.0.*

## Archivos

| Archivo | Contenido | Columnas |
|---|---|---|
| [`data/dolar-latam-diario.csv`](data/dolar-latam-diario.csv) | 16 países, todos los tipos de dólar | `fecha, codigo, pais, moneda, tipo, venta` |
| [`data/paises/`](data/paises) | Lo mismo, un archivo por país | `fecha, tipo, venta` |
| [`data/argentina-dolar-blue.csv`](data/argentina-dolar-blue.csv) | Dólar blue, desde 2011 | `fecha, venta` |
| [`data/argentina-riesgo-pais.csv`](data/argentina-riesgo-pais.csv) | Riesgo país (EMBI de J.P. Morgan), desde 1999 | `fecha, puntos` |
| [`data/resumen.json`](data/resumen.json) | Filas y fechas de cada archivo | |

`venta` es el precio de venta de un dólar en moneda local. Países: Argentina, Bolivia, Brasil, Chile, Colombia, Costa Rica, Guatemala, Honduras, México, Nicaragua, Panamá, Paraguay, Perú, República Dominicana, Uruguay y Venezuela.

## Uso rápido

```python
import pandas as pd
url = "https://raw.githubusercontent.com/outletvinosybebidas-svg/dolar-latam-dataset/main/data/dolar-latam-diario.csv"
df = pd.read_csv(url, parse_dates=["fecha"])
blue = df[(df.codigo == "ar") & (df.tipo == "blue")]
```

## Límites que conviene conocer

- La serie de los 16 países empieza entre octubre de 2025 y agosto de 2026, según el país.
- Los fines de semana y feriados repiten el último valor disponible.
- El oficial de Bolivia tiene un salto el 7 de julio de 2026 (de 7,10 a 10,05): conviene revisarlo antes de calcular variaciones que crucen esa fecha.
- La serie larga del blue viene redondeada a pesos enteros.
- Los datos salen de fuentes públicas y pueden corregirse hacia atrás. No son asesoramiento financiero.

## Fuentes

[DolarApi](https://dolarapi.com), [ArgentinaDatos](https://argentinadatos.com), AwesomeAPI, currency-api, ExchangeRate-API, Yahoo Finance y data912. Detalle en la [metodología](https://dolaramerica.com/es/metodologia/).

## Cómo citar

> Equipo Dólar (dolaramerica.com). *Dólar en América Latina: cotizaciones diarias, dólar blue y riesgo país de Argentina* [dataset]. Zenodo. https://doi.org/10.5281/zenodo.25690510

Ese DOI lleva siempre a la última versión archivada; cada versión mensual tiene además el suyo.

GitHub genera la cita en otros formatos desde el botón "Cite this repository".

## Relacionado

[Dataset en Kaggle](https://www.kaggle.com/datasets/ignaciospagnoli/latin-america-usd-exchange-rates-daily) · [API y datos abiertos](https://dolaramerica.com/es/api/) · [Servidor MCP](https://github.com/outletvinosybebidas-svg/dolaramerica-mcp) · [Dólar blue](https://dolaramerica.com/es/argentina/dolar-blue/) · [Riesgo país](https://dolaramerica.com/es/argentina/riesgo-pais/)
