"""Smoke tests for the Lead Scoring feature pipeline."""

from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
import pytest

from lead_scoring_features.transform import FEATURE_COLUMNS, build_features


@pytest.fixture
def raw_leads() -> pd.DataFrame:
    """Tiny synthetic batch of raw CRM lead rows."""
    rng = np.random.default_rng(seed=0)
    n = 50
    created = pd.to_datetime("2026-05-01") + pd.to_timedelta(
        rng.integers(0, 20, n), unit="D"
    )
    return pd.DataFrame(
        {
            "lead_id": np.arange(n),
            "created_at": created,
            "page_view_events_7d": rng.integers(0, 50, n),
            "company_employees": rng.integers(10, 5000, n),
            "demo_requested_at": [
                pd.Timestamp("2026-05-10") if flag else pd.NaT
                for flag in rng.integers(0, 2, n)
            ],
        }
    )


def test_build_features_produces_canonical_columns(raw_leads: pd.DataFrame) -> None:
    features = build_features(raw_leads, as_of=date(2026, 5, 26))
    assert list(features.columns) == FEATURE_COLUMNS
    assert len(features) == len(raw_leads)


def test_build_features_respects_value_ranges(raw_leads: pd.DataFrame) -> None:
    features = build_features(raw_leads, as_of=date(2026, 5, 26))
    assert (features["lead_age_days"] >= 0).all()
    assert (features["company_employees"] >= 1).all()
    assert set(features["demo_requested"].unique()) <= {0, 1}
