# NewsBot Intelligence System 2.0 - ITAI 2373 Final Project

**Repository:** `ITAI2373-NewsBot-Final`  
**Original midterm:** https://github.com/iamhuongthn/ITAI2373-NewsBot-Midterm  

## Overview

NewsBot 2.0 extends the original midterm's BBC news classification, VADER sentiment and spaCy NER with LDA/NMF topic discovery, sentence-embedding semantic search, pretrained summarization, English/Vietnamese translation, a stateful conversational interface and an optional Flask web application. The original midterm reported 1,490 BBC rows and 1,440 unique articles after deduplication. This package does **not** claim to reproduce the original midterm's 94.44% test accuracy: the new classifier configuration must be measured separately.

## Google Colab (recommended)

Run `notebooks/NewsBot2_Quickstart.ipynb` followed by `notebooks/NewsBot2_Advanced_Evaluation.ipynb` in a fresh runtime. Both saved notebooks contain executed evidence. Setup downloads the BBC corpus and public models.

## Local setup (Python 3.10-3.12)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python scripts/setup_data.py
python scripts/train.py
python scripts/evaluate.py
python -m pytest -q
python app.py
```

Open http://127.0.0.1:5000. Run commands from the repository root. On some environments the optional transformer models may be unavailable or require additional memory.

## Structure

- `src/data_processing`: dataset validation and text/feature preprocessing
- `src/analysis`: Naive Bayes classifier, LDA/NMF, VADER sentiment, spaCy NER
- `src/language_models`: pretrained summarization, embeddings, evidence-only enhancement
- `src/multilingual`: language detection, optional en <-> vi translation, cross-language retrieval
- `src/conversation`: deterministic intent classification, contextual follow-ups
- `src/utils`: evaluation, visualizations, JSON export
- `notebooks`: main evaluation notebooks, seven focused tutorials and extension evaluation
- `scripts`: data setup, training, evaluation, optional original midterm notebook download
- `app.py`, `templates`, `static`: local Flask dashboard and API
- `tests`: unit and integration tests that avoid downloading heavy transformer models
- `docs`, `reports`, `evaluation`, `demo`: documentation, output directories, evidence

## Data and attribution

`python scripts/setup_data.py` downloads the BBC CSV from the original public midterm repository. The ZIP does not duplicate the 3.3 MB BBC CSV or 7.8 MB original notebook. To download the unchanged original notebook for an archive, run `python scripts/fetch_midterm_notebook.py`. Do not commit datasets or models without checking licenses and file size. The BBC corpus has **no genuine publication dates**; trend methods must not fabricate them. Cultural comparisons require independently sourced original-language news, not merely translated duplicates.

## Evaluation and limitations

`python scripts/evaluate.py` writes actual held-out classification metrics to `evaluation/final_classifier_evaluation.json`. Recorded topic, retrieval, summary and conversation evaluations are summarized below. Independent translation quality and production deployment remain unverified. Model probabilities are not calibrated confidence guarantees. Co-occurring entities are not verified relationships. This project is an academic demonstration, not a production-hardened service.


## Recorded final execution

Both supplied Colab runs used commit `db639e9925585d7a4e707c2661e0d8ec3aec64fb`. Quickstart executed 13 code cells and Advanced Evaluation executed 9; both reported 23 passing tests. The organization-specific response returned only ORG entities and retained article 1347.

| Metric | Recorded result |
|---|---:|
| Unique BBC articles | 1,440 |
| Held-out classifier accuracy / macro F1 | 96.53% / 96.26% |
| LDA / NMF mean NPMI | 0.1843 / 0.3147 |
| LDA / NMF diversity | 77.14% / 95.71% |
| Precision@5 / judged-pool Recall@5 | 86.67% / 48.81% |
| Summary factuality / coverage | 4.55 / 3.05 out of 5 |
| Language detection | 40/40 |
| Temporal sample | 20 English records, 8 observed months |

## Evidence boundaries

Retrieval scores cover nine queries with positive judgments; one AI/software query with no positive top-10 judgments was excluded. Recall is relative to the judged pool, not the full corpus. Retrieval and summary judgments were AI-assisted; independent human verification is not established. The 40 bilingual records are AI paraphrases from two editions of one publisher, not independent original-language coverage. Source dates and URLs have not been independently verified in this packaging pass. Translation execution does not establish translation accuracy or cultural bias.

Temporal analysis uses the 20 English paraphrases, 12 of which fall in November 2026. Six observed months contain only one record each. Missing months are not zero-news months. Treat the charts as a pipeline demonstration, not representative news trends. The final classifier achieved 96.53% accuracy and 96.26% macro F1 on 288 held-out articles. A controlled midterm comparison requires matching splits.

## Individual Contribution and Submission Checklist

I completed the final project independently with disclosed AI assistance. See [Individual Contributions](docs/individual_contributions.md).

- [x] Complete all four core NLP modules.
- [x] Execute the main notebooks and preserve evaluation artifacts.
- [x] Record 25 passing automated tests.
- [x] Complete classification and advanced NLP evaluations.
- [x] Include all four academic deliverables.
- [x] Complete individual contribution documentation.
- [x] Add FAQ, troubleshooting and deployment instructions.
- [x] Include offline demonstration evidence.
- [x] Verify public GitHub accessibility.
- [x] Execute all seven focused tutorial notebooks.
- [x] Execute the standalone extension evaluation notebook.
- [x] Preserve final notebook outputs and evaluation artifacts.
- [ ] Independently verify article provenance and AI assisted evaluation judgments.
- [ ] Deploy the optional Flask application.

See [Final Handoff](docs/FINAL_HANDOFF.md) for submission instructions.

## Final extensions

The supplied extension run reports 25 passing tests (2.01 s). On nine judged queries, baseline Precision@5 was 86.67% and expanded Precision@5 was 80.00%; judged-pool Recall@5 was 48.81% and 45.71%, respectively. Rugby improved from 20% to 40% precision, while mobile, football and cybersecurity declined. Five queries were unchanged. Keep baseline retrieval as default. Expanded results may include unjudged documents. Across 40 bidirectional paired-event queries, Hit@1 was 95%, Hit@5 100%, and MRR 0.9625 in both directions. These are results on a small AI-paraphrased corpus, not independent cultural or translation-quality validation. The sport-filtered rugby JSON brief demonstrates excerpt retrieval and export, not synthesized factual reporting.

Run `python -m scripts.evaluate_extensions` after dataset setup. See `evaluation/extension_pytest_results.txt` for the latest test report.

## Interactive Colab demonstration

Open [NewsBot2_Interactive_Demo.ipynb](https://colab.research.google.com/github/iamhuongthn/ITAI2373-NewsBot-Final/blob/master/notebooks/NewsBot2_Interactive_Demo.ipynb) after pushing the updated project. Run setup and launch before class. The temporary Colab proxy opens the real Flask UI; it is not a permanent public deployment. See [demo instructions](docs/colab_demo.md). This new launcher has not yet been executed in Colab; existing evaluation artifacts are unchanged.
