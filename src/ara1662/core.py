"""Core of ARA 1662 Toxicology Dose Lab — standard library only."""
import math

PORT = 16620
VERSION = "1.0.0"
KEYS = ['dose', 'ec50', 'hill_slope']
DEMO = [2, 10, 1.5]
METRIC_LABELS = ['Response (% of maximum)', 'Safety margin (EC50 / dose)', 'log10(dose / EC50)']


def clamp(x):
    return max(0.0, min(100.0, x))


def verdict(score):
    return "high" if score >= 70 else ("mid" if score >= 40 else "low")


def compute(a, b, c):
    response = 100 * (a ** c) / ((b ** c) + (a ** c))
    margin = b / a
    return (response, margin, math.log10(a / b)), clamp(100 - response)


def analyze(data):
    vals = [float(data[k]) for k in KEYS]
    if any(not math.isfinite(v) for v in vals):
        raise ValueError("inputs must be finite numbers")
    if vals[1] <= 0:
        raise ValueError("ec50 must be positive")
    metrics, score = compute(*vals)
    score = round(score, 4)
    return {"agente": "ara1662", "input": {k: data[k] for k in KEYS},
            "metrics": [round(m, 4) for m in metrics], "score": score,
            "verdict": verdict(score)}


def demo_result():
    return analyze(dict(zip(KEYS, DEMO)))


def grafico_svg():
    r = demo_result()
    vals = list(r["metrics"]) + [r["score"]]
    labels = METRIC_LABELS + ["Score"]
    top = max([1.0] + [abs(v) for v in vals])
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420" role="img">',
           '<rect width="760" height="420" rx="24" fill="#0b1120"/>',
           '<text x="36" y="52" font-family="sans-serif" font-size="28" font-weight="700" fill="#f1f5f9">ARA 1662 — Toxicology Dose Lab</text>']
    for i, v in enumerate(vals):
        y = 96 + i * 76
        w = abs(v) / top * 430
        out.append(f'<text x="36" y="{y + 22}" font-family="sans-serif" font-size="17" fill="#cbd5e1">{labels[i]}</text>')
        out.append(f'<rect x="36" y="{y + 30}" width="{w:.2f}" height="26" rx="13" fill="#fbbf24"/>')
        out.append(f'<text x="{48 + w:.2f}" y="{y + 49}" font-family="sans-serif" font-size="17" font-weight="700" fill="#f1f5f9">{v:.2f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
