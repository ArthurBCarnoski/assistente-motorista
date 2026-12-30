from decimal import Decimal

from assistente_motorista.core import DailyTargets, DayEntry, allocate, summarize


def test_allocate_above_target_sends_extra_to_cofrinho():
    result = allocate(Decimal("372"))
    assert result.casa == Decimal("117.00")
    assert result.carro_pj == Decimal("97.00")
    assert result.manutencao == Decimal("42.00")
    assert result.cofrinho == Decimal("40.00")
    assert result.extra_to_cofrinho == Decimal("76.00")
    assert result.shortfall == Decimal("0.00")


def test_allocate_weak_day_records_shortfall():
    result = allocate(Decimal("150"))
    assert result.casa == Decimal("117.00")
    assert result.carro_pj == Decimal("33.00")
    assert result.manutencao == Decimal("0.00")
    assert result.cofrinho == Decimal("0.00")
    assert result.shortfall == Decimal("146.00")


def test_summary_uses_total_km():
    entries = [
        DayEntry("2026-12-24", Decimal("372"), Decimal("215")),
        DayEntry("2026-12-26", Decimal("296"), Decimal("180")),
    ]
    summary = summarize(entries, DailyTargets())
    assert summary.days == 2
    assert summary.total_earned == Decimal("668.00")
    assert summary.average_per_day == Decimal("334.00")
    assert summary.surplus_vs_target == Decimal("76.00")
