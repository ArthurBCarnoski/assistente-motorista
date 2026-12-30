from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")


def money(value: Decimal | float | int | str) -> Decimal:
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


@dataclass(frozen=True)
class DailyTargets:
    """Quanto separar por dia trabalhado em cada caixinha."""

    casa: Decimal = Decimal("117")
    carro_pj: Decimal = Decimal("97")
    manutencao: Decimal = Decimal("42")
    cofrinho: Decimal = Decimal("40")

    @property
    def total(self) -> Decimal:
        return self.casa + self.carro_pj + self.manutencao + self.cofrinho

    @property
    def base_without_cofrinho(self) -> Decimal:
        return self.casa + self.carro_pj + self.manutencao


@dataclass(frozen=True)
class DayEntry:
    date: str
    earned: Decimal
    km: Decimal
    hours: Decimal | None = None
    cash: Decimal | None = None

    @property
    def per_km(self) -> Decimal:
        if self.km == 0:
            return Decimal("0")
        return money(self.earned / self.km)

    @property
    def per_hour(self) -> Decimal | None:
        if not self.hours:
            return None
        return money(self.earned / self.hours)


@dataclass(frozen=True)
class Allocation:
    casa: Decimal
    carro_pj: Decimal
    manutencao: Decimal
    cofrinho: Decimal
    extra_to_cofrinho: Decimal
    shortfall: Decimal

    @property
    def total_allocated(self) -> Decimal:
        return self.casa + self.carro_pj + self.manutencao + self.cofrinho + self.extra_to_cofrinho


def allocate(earned: Decimal, targets: DailyTargets = DailyTargets()) -> Allocation:
    """Separa o ganho do dia nas caixinhas.

    Regra: casa, carro/PJ e manutenção vêm primeiro. O cofrinho só recebe
    os R$ 40 planejados quando o dia cobre a base; tudo acima da meta total
    também vai para o cofrinho. Se faltar, registra o shortfall em vez de
    fingir que a meta foi batida.
    """
    earned = money(earned)
    remaining = earned

    def take(target: Decimal) -> Decimal:
        nonlocal remaining
        amount = min(max(remaining, Decimal("0")), target)
        remaining -= amount
        return money(amount)

    casa = take(targets.casa)
    carro_pj = take(targets.carro_pj)
    manutencao = take(targets.manutencao)
    cofrinho = take(targets.cofrinho)
    extra = money(max(remaining, Decimal("0")))
    shortfall = money(max(targets.total - earned, Decimal("0")))
    return Allocation(casa, carro_pj, manutencao, cofrinho, extra, shortfall)


@dataclass(frozen=True)
class Summary:
    days: int
    total_earned: Decimal
    total_km: Decimal
    average_per_day: Decimal
    average_per_km: Decimal
    surplus_vs_target: Decimal


def summarize(entries: list[DayEntry], targets: DailyTargets = DailyTargets()) -> Summary:
    total_earned = money(sum((e.earned for e in entries), Decimal("0")))
    total_km = sum((e.km for e in entries), Decimal("0"))
    days = len(entries)
    average_per_day = money(total_earned / days) if days else Decimal("0.00")
    average_per_km = money(total_earned / total_km) if total_km else Decimal("0.00")
    surplus = money(total_earned - targets.total * days)
    return Summary(days, total_earned, total_km, average_per_day, average_per_km, surplus)
