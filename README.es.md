<p align="center"><img src="assets/logo.svg" width="120" alt="ara1670 logo"></p>

# ara1670 — Explorador de Biología Marina

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Explorador de zonas oceánicas y vida marina — local, private, trilingual.

## Qué hace

Explorador de zonas oceánicas y vida marina local y privado. Panel oscuro premium con héroe «depth zone layers», interfaz trilingüe EN/PT/ES (inglés por defecto, elección guardada), cero dependencias, solo biblioteca estándar.

- Records: **Recorded species** × **Typical depth (m)**, with totals, average, top record and share.
- Built-in calculator: **Light availability index** (pts).
- Deterministic offline demo (fictional data, reference date 2026-12-18).

![print](assets/print.png)

![chart](assets/grafico.svg)

## Cómo ejecutarlo

```sh
make check
make demo
make serve
```

Abre http://127.0.0.1:16700 tras `make serve`. CLI: `demo`, `analyze exemplo/items.json`, `grafico [ruta]`, `serve`, `--version`, `--lang en|pt|es`.

## Ejemplo (salida real de la demo)

```json
{
  "agent": "ara1670",
  "name": "Marine Biology Explorer",
  "reference_date": "2026-12-18",
  "items": [
    {
      "name": "Sunlight zone",
      "value": 120,
      "secondary": 80
    },
    {
      "name": "Twilight zone",
      "value": 64,
      "secondary": 600
    },
    {
      "name": "Midnight zone",
      "value": 38,
      "secondary": 2500
    },
    {
      "name": "Abyssal zone",
      "value": 17,
      "secondary": 4500
    },
    {
      "name": "Coral reef",
      "value": 210,
      "secondary": 25
    },
    {
      "name": "Kelp forest",
      "value": 86,
      "secondary": 18
    }
  ],
  "summary": {
    "agent": "ara1670",
    "count": 6,
    "total": 535,
    "average": 89.17,
    "top": "Coral reef",
    "top_value": 210,
    "top_share_pct": 39.3,
    "secondary_average": 1287.17,
    "reference_date": "2026-12-18"
  }
}
```

## API

`GET /api/health`, `GET /api/demo`, `POST /api/analyze` con `{"items":[{"name":"x","value":1,"secondary":2}]}`.

## Pruebas

`make check` ejecuta todas las pruebas (incluidas las trilingües), regenera el gráfico y verifica el diff, y corre demo + analyze en el ejemplo.

## Privacidad

Funciona solo en 127.0.0.1. Sin nube, sin telemetría, sin peticiones externas; tus datos no salen de esta máquina.

## Límites honestos

Los límites de las zonas varían con la latitud y la turbidez; usa datos oceanográficos oficiales para investigación o navegación.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
