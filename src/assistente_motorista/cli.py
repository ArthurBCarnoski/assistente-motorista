from __future__ import annotations

import argparse
from decimal import Decimal

from .core import DailyTargets, DayEntry, allocate, money, summarize
from .storage import EntryRepository


def brl(value: Decimal) -> str:
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def print_day(entry: DayEntry, targets: DailyTargets) -> None:
    result = allocate(entry.earned, targets)
    print(f"Fechamento {entry.date}: {brl(entry.earned)} em {entry.km} km ({brl(entry.per_km)}/km)")
    if entry.per_hour is not None:
        print(f"Por hora: {brl(entry.per_hour)}")
    print(f"  Casa:        {brl(result.casa)}")
    print(f"  Carro e PJ:  {brl(result.carro_pj)}")
    print(f"  Manutenção:  {brl(result.manutencao)}")
    print(f"  Cofrinho:    {brl(result.cofrinho + result.extra_to_cofrinho)}")
    if result.shortfall > 0:
        print(f"  Faltaram {brl(result.shortfall)} para a meta de {brl(targets.total)}.")
    else:
        print(f"  Meta de {brl(targets.total)} batida.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Assistente financeiro do motorista")
    parser.add_argument("--db", default="assistente.db", help="Arquivo SQLite")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("registrar", help="Registra o fechamento de um dia")
    add.add_argument("date", help="Data no formato AAAA-MM-DD")
    add.add_argument("earned", help="Valor líquido ganho no dia")
    add.add_argument("km", help="Km totais rodados")
    add.add_argument("--horas", dest="hours", default=None)
    add.add_argument("--especie", dest="cash", default=None)

    sub.add_parser("resumo", help="Mostra o resumo de todos os dias registrados")

    args = parser.parse_args()
    repo = EntryRepository(args.db)
    targets = DailyTargets()

    if args.command == "registrar":
        entry = DayEntry(
            date=args.date,
            earned=money(args.earned),
            km=Decimal(args.km),
            hours=Decimal(args.hours) if args.hours else None,
            cash=money(args.cash) if args.cash else None,
        )
        repo.upsert(entry)
        print_day(entry, targets)
    elif args.command == "resumo":
        entries = repo.list_all()
        summary = summarize(entries, targets)
        print(f"Dias trabalhados: {summary.days}")
        print(f"Total ganho: {brl(summary.total_earned)} em {summary.total_km} km")
        print(f"Média por dia: {brl(summary.average_per_day)}")
        print(f"Média por km: {brl(summary.average_per_km)}")
        label = "acima" if summary.surplus_vs_target >= 0 else "abaixo"
        print(f"Saldo contra a meta: {brl(abs(summary.surplus_vs_target))} {label} do planejado")


if __name__ == "__main__":
    main()
