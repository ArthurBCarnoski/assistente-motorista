from __future__ import annotations

import sqlite3
from decimal import Decimal
from pathlib import Path

from .core import DayEntry


class EntryRepository:
    def __init__(self, db_path: str | Path = "assistente.db") -> None:
        self.db_path = str(db_path)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS entries (
                    date TEXT PRIMARY KEY,
                    earned TEXT NOT NULL,
                    km TEXT NOT NULL,
                    hours TEXT,
                    cash TEXT
                )
                """
            )

    def upsert(self, entry: DayEntry) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO entries (date, earned, km, hours, cash)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(date) DO UPDATE SET
                    earned = excluded.earned,
                    km = excluded.km,
                    hours = excluded.hours,
                    cash = excluded.cash
                """,
                (
                    entry.date,
                    str(entry.earned),
                    str(entry.km),
                    str(entry.hours) if entry.hours is not None else None,
                    str(entry.cash) if entry.cash is not None else None,
                ),
            )

    def list_all(self) -> list[DayEntry]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT date, earned, km, hours, cash FROM entries ORDER BY date"
            ).fetchall()
        return [
            DayEntry(
                date=row[0],
                earned=Decimal(row[1]),
                km=Decimal(row[2]),
                hours=Decimal(row[3]) if row[3] is not None else None,
                cash=Decimal(row[4]) if row[4] is not None else None,
            )
            for row in rows
        ]
