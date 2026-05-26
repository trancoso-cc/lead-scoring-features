"""Extract raw lead records from the CRM warehouse."""

from __future__ import annotations

from datetime import date
from typing import Protocol

import pandas as pd


# Columns expected from the warehouse query, before transformation.
RAW_COLUMNS = [
    "lead_id",
    "created_at",
    "page_view_events_7d",
    "company_employees",
    "demo_requested_at",
]


class WarehouseConnection(Protocol):
    """Minimal interface onto the CRM warehouse (e.g. a Snowflake cursor wrapper)."""

    def query(self, sql: str) -> pd.DataFrame: ...


def extract_raw_leads(
    connection: WarehouseConnection,
    window_start: date,
    window_end: date,
) -> pd.DataFrame:
    """Pull raw lead records and 7-day event rollups for a date window.

    Args:
        connection: warehouse connection used to run the extract query.
        window_start: inclusive lower bound on lead creation date.
        window_end: exclusive upper bound on lead creation date.

    Returns:
        A DataFrame with the columns in ``RAW_COLUMNS``, one row per lead.
    """
    sql = (
        "SELECT lead_id, created_at, page_view_events_7d, "
        "company_employees, demo_requested_at "
        "FROM crm.leads "
        f"WHERE created_at >= '{window_start.isoformat()}' "
        f"AND created_at < '{window_end.isoformat()}'"
    )
    frame = connection.query(sql)
    return frame[RAW_COLUMNS]
