<p align="center"><img src="assets/logo.svg" width="120" alt="ara1670 logo"></p>

# ara1670 — Marine Biology Explorer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Ocean zones and marine life explorer — local, private, trilingual.

## What it does

Local-first ocean zones and marine life explorer. Dark premium dashboard with a depth zone layers hero, trilingual EN/PT/ES interface (English by default, choice saved), zero dependencies, standard library only.

- Records: **Recorded species** × **Typical depth (m)**, with totals, average, top record and share.
- Built-in calculator: **Light availability index** (pts).
- Deterministic offline demo (fictional data, reference date 2026-12-18).

![print](assets/print.png)

![chart](assets/grafico.svg)

## Quick start

```sh
make check
make demo
make serve
```

Open http://127.0.0.1:16700 after `make serve`. CLI: `demo`, `analyze exemplo/items.json`, `grafico [path]`, `serve`, `--version`, `--lang en|pt|es`.

## Example (real demo output)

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

`GET /api/health`, `GET /api/demo`, `POST /api/analyze` with `{"items":[{"name":"x","value":1,"secondary":2}]}`.

## Tests

`make check` runs the full test suite (including trilingual checks), regenerates the chart and diffs it, and runs demo + analyze on the example.

## Privacy

Runs only on 127.0.0.1. No cloud, no telemetry, no external requests; your data never leaves this machine.

## Honest limits

Zone boundaries vary with latitude and turbidity; use official oceanographic data for research or navigation.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
