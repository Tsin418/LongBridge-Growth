# Workflow - 5-Stage Calibration Loop

This project follows the cheat-on-content methodology: **Score → Predict → Publish → Retro → Evolve rubric**.

## Stage 1: Import & Clean
1. Save the original article to `source_articles/raw/YYYY-MM-DD_company_topic_original.md`.
2. Create metadata at `source_articles/metadata/YYYY-MM-DD_company_topic_metadata.md`.
3. Extract core thesis, key evidence, platform fit, and compliance notes.

## Stage 2: Draft & Score
1. For each suitable platform, generate a native draft in `drafts/[platform]/`.
2. Score each draft using the corresponding rubric in `channel_rules/`.
3. Decide whether to publish, revise, or drop each draft.

## Stage 3: Blind Prediction
1. Before publication, create a prediction file at `predictions/[platform]/YYYY-MM-DD_company_topic_prediction.md`.
2. Lock the prediction section. Do not edit it after seeing real data.

## Stage 4: Publish & Record
1. User manually publishes after approval.
2. Record publication details at `published/[platform]/YYYY-MM-DD_company_topic_published.md`.
3. Update the corresponding metrics CSV in `metrics/`.

## Stage 5: Retro & Evolve
1. At T+3 and T+7, collect actual metrics and write retro reports at `retros/[platform]/`.
2. Compare prediction vs. actual.
3. Update rubric notes and, when calibration pool is large enough, bump the rubric.
4. Weekly reviews go to `weekly_reviews/`.
