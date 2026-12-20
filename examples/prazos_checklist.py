"""Fila de prazos fictícia ordenada por vencimento (exemplo)."""
from datetime import date, timedelta

HOJE = date(2026, 12, 20)  # data fictícia do exemplo
PRAZOS = [
    {"caso": "Caso Exemplo A", "ato": "manifestacao", "vence": HOJE + timedelta(days=2)},
    {"caso": "Caso Exemplo B", "ato": "recurso", "vence": HOJE + timedelta(days=9)},
    {"caso": "Caso Exemplo C", "ato": "audiencia", "vence": HOJE + timedelta(days=1)},
]

if __name__ == "__main__":
    for p in sorted(PRAZOS, key=lambda x: x["vence"]):
        dias = (p["vence"] - HOJE).days
        alerta = "  <-- conferir hoje" if dias <= 2 else ""
        print(f"{p['vence']} ({dias}d) {p['caso']}: {p['ato']}{alerta}")
