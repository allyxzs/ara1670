<p align="center"><img src="assets/logo.svg" width="120" alt="ara1670 logo"></p>

# ara1670 — Explorador de Biologia Marinha

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Explorador de zonas oceânicas e vida marinha — local, private, trilingual.

## O que faz

Explorador de zonas oceânicas e vida marinha local e privado. Dashboard escuro premium com herói “depth zone layers”, interface trilíngue EN/PT/ES (inglês padrão, escolha salva), zero dependências, só biblioteca padrão.

- Records: **Recorded species** × **Typical depth (m)**, with totals, average, top record and share.
- Built-in calculator: **Light availability index** (pts).
- Deterministic offline demo (fictional data, reference date 2026-12-18).

![print](assets/print.png)

![chart](assets/grafico.svg)

## Como rodar

```sh
make check
make demo
make serve
```

Abra http://127.0.0.1:16700 após `make serve`. CLI: `demo`, `analyze exemplo/items.json`, `grafico [caminho]`, `serve`, `--version`, `--lang en|pt|es`.

## Exemplo (saída real da demo)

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

`GET /api/health`, `GET /api/demo`, `POST /api/analyze` com `{"items":[{"name":"x","value":1,"secondary":2}]}`.

## Testes

`make check` roda todos os testes (incluindo os trilíngues), regenera o gráfico e confere o diff, e executa demo + analyze no exemplo.

## Privacidade

Roda só em 127.0.0.1. Sem nuvem, sem telemetria, sem requisições externas; seus dados não saem desta máquina.

## Limites honestos

Limites das zonas variam com latitude e turbidez; use dados oceanográficos oficiais para pesquisa ou navegação.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
