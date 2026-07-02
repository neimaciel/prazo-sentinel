#!/usr/bin/env python3
"""prazo-calc — contagem de prazos processuais.

Uso:
  python3 prazo_calc.py --intimacao 2026-07-01 --dias 15 --regime uteis
  python3 prazo_calc.py --intimacao 2026-07-01 --dias 8 --regime uteis --dobra
  python3 prazo_calc.py --intimacao 2026-07-01 --dias 5 --regime corridos

Regimes: uteis (CPC/CLT) | corridos (CPP, prazos materiais NÃO usam este script p/ suspensão)
Aplica: exclusão do dia do começo (CPC art. 224), feriados de feriados.txt,
suspensão de 20/12 a 20/01 (CPC art. 220, apenas regime 'uteis').
"""
import argparse, datetime as dt, pathlib

def load_holidays():
    f = pathlib.Path(__file__).parent / "feriados.txt"
    if not f.exists():
        return set()
    out = set()
    for line in f.read_text().splitlines():
        line = line.strip().split("#")[0].strip()
        if line:
            out.add(dt.date.fromisoformat(line))
    return out

def in_recess(d: dt.date) -> bool:
    return (d.month == 12 and d.day >= 20) or (d.month == 1 and d.day <= 20)

def is_court_day(d: dt.date, holidays, use_recess) -> bool:
    if d.weekday() >= 5 or d in holidays:
        return False
    if use_recess and in_recess(d):
        return False
    return True

def next_court_day(d, holidays, use_recess):
    while not is_court_day(d, holidays, use_recess):
        d += dt.timedelta(days=1)
    return d

def count(intimacao: dt.date, dias: int, regime: str, holidays):
    uteis = regime == "uteis"
    # exclui o dia do começo (art. 224): contagem inicia no dia seguinte
    d = intimacao + dt.timedelta(days=1)
    if uteis:
        d = next_court_day(d, holidays, True)
        restante = dias
        while restante > 1:
            d = next_court_day(d + dt.timedelta(days=1), holidays, True)
            restante -= 1
        return d
    # corridos: soma e prorroga se cair em dia sem expediente
    fatal = intimacao + dt.timedelta(days=dias)
    return next_court_day(fatal, holidays, False)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--intimacao", required=True, help="data da intimação AAAA-MM-DD")
    p.add_argument("--dias", type=int, required=True)
    p.add_argument("--regime", choices=["uteis", "corridos"], default="uteis")
    p.add_argument("--dobra", action="store_true", help="prazo em dobro (art. 183/186/229)")
    a = p.parse_args()

    holidays = load_holidays()
    dias = a.dias * 2 if a.dobra else a.dias
    intim = dt.date.fromisoformat(a.intimacao)
    fatal = count(intim, dias, a.regime, holidays)

    print(f"[prazo-sentinel] intimação {intim} · {dias} dias {a.regime}"
          + (" (EM DOBRO)" if a.dobra else ""))
    print(f"PRAZO FATAL: {fatal} ({fatal.strftime('%A')})")
    for delta, label in [(5, "D-5"), (3, "D-3"), (1, "D-1")]:
        d = fatal
        n = delta
        while n > 0:
            d -= dt.timedelta(days=1)
            if is_court_day(d, holidays, a.regime == "uteis"):
                n -= 1
        print(f"alerta {label}: {d}")
    if not holidays:
        print("⚠️  feriados.txt vazio/ausente — só fins de semana considerados. "
              "Preencha com os feriados do tribunal!")

if __name__ == "__main__":
    main()
