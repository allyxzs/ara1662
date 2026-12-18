<p align="center"><img src="assets/demo.gif" alt="ARA 1662 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1662 logo" width="120"></p>

# ARA 1662 — Laboratorio de Dosis Toxicológica

**La sigmoide que todo toxicólogo esboza.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1662/actions/workflows/ci.yml/badge.svg)

## Qué hace

Calcula un punto de la curva dosis-respuesta de Hill, el margen entre tu dosis y la EC50 y la razón logarítmica que te ubica en la curva.

- **Respuesta (% del máximo)**
- **Margen de seguridad (EC50 / dosis)**
- **log10(dosis / EC50)**
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interfaz

![ARA 1662](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Solo biblioteca estándar, cero dependencias. (Python)

```bash
./bin/ara1662 demo
./bin/ara1662 analyze exemplo/input.json
./bin/ara1662 grafico assets/grafico.svg
./bin/ara1662 serve   # http://127.0.0.1:16620
make check
```

## Demo determinista (datos ficticios, 2026-12-18)

```json
{
  "agente": "ara1662",
  "input": {
    "dose": 2,
    "ec50": 10,
    "hill_slope": 1.5
  },
  "metrics": [
    8.21,
    5.0,
    -0.699
  ],
  "score": 91.79,
  "verdict": "high"
}
```

## Entrada de ejemplo

Mira [`exemplo/input.json`](exemplo/input.json) — datos ficticios y fijos, totalmente sin conexión.

| Field | Meaning | Demo value |
|---|---|---|
| `dose` | Dosis (unidades arbitrarias) | 2 |
| `ec50` | EC50 (mismas unidades) | 10 |
| `hill_slope` | Pendiente de Hill | 1.5 |

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1662","porta":16620}` — verificación de salud |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/analyze` | analiza tu entrada JSON |

## Cómo funciona

Respuesta = 100 x dosis^h / (EC50^h + dosis^h); margen = EC50 / dosis.

## Pruebas

```bash
make check
```

Fórmulas del núcleo, diccionarios trilingües de la página (mismas claves EN/PT/ES), los tres README y sus enlaces, gráfico determinista, endpoints health/demo/analyze.

## Privacidad

Funciona solo en `127.0.0.1`, no envía nada a ningún sitio, sin telemetría, sin cuentas. Tus números nunca salen de esta máquina.

## Límites honestos

> Toxicología solo educativa: unidades ficticias, sin datos de sustancias, no es consejo de seguridad ni médico.

## Licencia

MIT — mira [LICENSE](LICENSE).
