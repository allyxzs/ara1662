<p align="center"><img src="assets/demo.gif" alt="ARA 1662 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1662 logo" width="120"></p>

# ARA 1662 — Laboratório de Dose Toxicológica

**A sigmoide que todo toxicologista esboça.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1662/actions/workflows/ci.yml/badge.svg)

## O que faz

Calcula um ponto da curva dose-resposta de Hill, a margem entre sua dose e o EC50 e a razão logarítmica que posiciona você na curva.

- **Resposta (% do máximo)**
- **Margem de segurança (EC50 / dose)**
- **log10(dose / EC50)**
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 1662](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Só biblioteca padrão, zero dependências. (Python)

```bash
./bin/ara1662 demo
./bin/ara1662 analyze exemplo/input.json
./bin/ara1662 grafico assets/grafico.svg
./bin/ara1662 serve   # http://127.0.0.1:16620
make check
```

## Demo determinística (dados fictícios, 2026-12-18)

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

## Entrada de exemplo

Veja [`exemplo/input.json`](exemplo/input.json) — dados fictícios e fixos, totalmente offline.

| Field | Meaning | Demo value |
|---|---|---|
| `dose` | Dose (unidades arbitrárias) | 2 |
| `ec50` | EC50 (mesmas unidades) | 10 |
| `hill_slope` | Inclinação de Hill | 1.5 |

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1662","porta":16620}` — verificação de saúde |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/analyze` | analisa sua entrada JSON |

## Como funciona

Resposta = 100 x dose^h / (EC50^h + dose^h); margem = EC50 / dose.

## Testes

```bash
make check
```

Fórmulas do núcleo, dicionários trilíngues da página (mesmas chaves EN/PT/ES), os três READMEs e seus links, gráfico determinístico, endpoints health/demo/analyze.

## Privacidade

Roda só em `127.0.0.1`, não envia nada para lugar nenhum, sem telemetria, sem contas. Seus números nunca saem desta máquina.

## Limites honestos

> Toxicologia apenas educativa: unidades fictícias, sem dados de substâncias, não é orientação de segurança nem médica.

## Licença

MIT — veja [LICENSE](LICENSE).
