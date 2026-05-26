"""Materialise the canonical feature table back to the CRM warehouse."""

from __future__ import annotations

from typing import Protocol

import pandas as pd


FEATURE_TABLE = "crm.lead_scoring_features"


class FeatureSink(Protocol):
    """Destination the feature table is written to (e.g. a warehouse writer)."""

    def write_table(self, name: str, frame: pd.DataFrame) -> None: ...


def materialize_feature_table(
    sink: FeatureSink,
    features: pd.DataFrame,
    feature_version: str,
) -> str:
    """Write the built feature frame to the warehouse for training to read.

    Args:
        sink: warehouse writer the table is persisted through.
        features: canonical feature frame from ``build_features``.
        feature_version: version tag stamped onto every row (e.g. ``"2026-05-26"``).

    Returns:
        The fully-qualified name of the materialised table.
    """
    stamped = features.assign(feature_version=feature_version)
    sink.write_table(FEATURE_TABLE, stamped)
    return FEATURE_TABLE
