# Lead Scoring Engine — Feature Engineering

**Project:** lead-scoring
**System:** Lead Scoring Engine
**Repo role:** Feature engineering

## Related repositories

Feature tables built here are trained on by [trancoso-cc/lead-scoring-model](https://github.com/trancoso-cc/lead-scoring-model) and, via the model it produces, served by [trancoso-cc/lead-scoring-api](https://github.com/trancoso-cc/lead-scoring-api). All three repos are part of the **Lead Scoring Engine** system.

## Overview

This repository contains the feature engineering pipeline for the Lead Scoring Engine — an internal AI system that predicts which inbound sales leads are likely to convert to paid customers within 30 days.

It pulls raw lead records and marketing-site event rollups from the CRM warehouse, cleans and encodes them into the canonical model features, and materialises a versioned feature table that the training pipeline (`lead-scoring-model`) reads each run.

The feature build runs ahead of the weekly training job. It produces the four canonical lead features consumed throughout the system: `lead_age_days`, `page_views`, `company_employees`, and `demo_requested`.

## Architecture

```
CRM warehouse (Snowflake)
        │
        │  src/lead_scoring_features/extract.py
        ▼
   raw lead + event rows
        │
        │  src/lead_scoring_features/transform.py
        ▼
   canonical feature frame
        │
        │  src/lead_scoring_features/materialize.py
        ▼
   feature table (warehouse)
        │
        ▼
   lead-scoring-model trains on it
```

The feature build entry point is `scripts/run_feature_build.py`, which orchestrates the three core modules:

- `src/lead_scoring_features/extract.py` — pull raw leads + 7-day event rollups from the CRM warehouse.
- `src/lead_scoring_features/transform.py` — clean and encode the canonical model features.
- `src/lead_scoring_features/materialize.py` — write the versioned feature table back to the warehouse.

## Usage

```bash
pip install -r requirements.txt
python scripts/run_feature_build.py --config configs/prod.yaml
```

The job pulls the latest feature window from the CRM warehouse, builds the canonical feature frame, and writes the materialised table that `lead-scoring-model` picks up on its next run.

## Testing

```bash
pip install -e ".[dev]"
pytest tests/
```

## On-call

Feature pipeline failures page the **data platform** team. Training failures also page **data platform** (see [trancoso-cc/lead-scoring-model](https://github.com/trancoso-cc/lead-scoring-model)); serving failures page **platform engineering** (see [trancoso-cc/lead-scoring-api](https://github.com/trancoso-cc/lead-scoring-api)).
