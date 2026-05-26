"""Transform raw CRM lead rows into the canonical Lead Scoring features."""

from __future__ import annotations

from datetime import date

import pandas as pd


# The canonical feature columns consumed by lead-scoring-model and
# lead-scoring-api. Keep this list in sync across the system.
FEATURE_COLUMNS = [
    "lead_age_days",
    "page_views",
    "company_employees",
    "demo_requested",
]


def build_features(raw_leads: pd.DataFrame, as_of: date) -> pd.DataFrame:
    """Clean and encode raw lead rows into the canonical feature frame.

    Args:
        raw_leads: output of ``extract_raw_leads`` (see ``extract.RAW_COLUMNS``).
        as_of: reference date used to compute lead age.

    Returns:
        A DataFrame indexed by ``lead_id`` with exactly ``FEATURE_COLUMNS``.
    """
    created_at = pd.to_datetime(raw_leads["created_at"])
    reference = pd.Timestamp(as_of)

    features = pd.DataFrame(index=pd.Index(raw_leads["lead_id"], name="lead_id"))
    features["lead_age_days"] = (
        (reference - created_at).dt.days.clip(lower=0).to_numpy()
    )
    features["page_views"] = (
        raw_leads["page_view_events_7d"].fillna(0).clip(lower=0).astype(int).to_numpy()
    )
    features["company_employees"] = (
        raw_leads["company_employees"].fillna(1).clip(lower=1).astype(int).to_numpy()
    )
    features["demo_requested"] = raw_leads["demo_requested_at"].notna().astype(int).to_numpy()
    return features[FEATURE_COLUMNS]
