"""Entry point for the Lead Scoring feature build job.

Usage:
    python scripts/run_feature_build.py --config configs/prod.yaml

Steps performed:
    1. Extract raw leads + event rollups from the CRM warehouse per config
       (src/lead_scoring_features/extract.py).
    2. Transform them into the canonical feature frame
       (src/lead_scoring_features/transform.py).
    3. Materialise the versioned feature table back to the warehouse
       (src/lead_scoring_features/materialize.py).

The training repo (lead-scoring-model) reads the materialised feature table on
its next weekly run.
"""

from __future__ import annotations

import argparse
import logging

from lead_scoring_features.extract import extract_raw_leads
from lead_scoring_features.transform import build_features
from lead_scoring_features.materialize import materialize_feature_table


logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build and materialise the Lead Scoring feature table.",
    )
    parser.add_argument(
        "--config", required=True, help="Path to feature-build config YAML."
    )
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO)
    logger.info("Building features per config: %s", args.config)

    # In production this would open a Snowflake connection, run the extract for
    # the configured window, build features, and materialise the table via the
    # three steps below. Wired up as a stub here — see src/lead_scoring_features/
    # for the production implementations.
    raise NotImplementedError(
        "Wire up the CRM warehouse connection before running. "
        "See src/lead_scoring_features/{extract,transform,materialize}.py."
    )


if __name__ == "__main__":
    main()
