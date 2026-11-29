# NewsBot 2.0 Technical Documentation

## Architecture and data
BBC CSV → validation and deduplication → TF-IDF classifier, LDA/NMF topic models and multilingual embedding index → analysis engine → notebook or Flask interface. The conversation layer maintains a selected article and routes follow-up requests to sentiment, NER, summary or translation. Models load lazily. The BBC corpus has 1,440 unique articles; no original publication dates. Supplementary data consists of 40 AI-paraphrased bilingual records and 20 English dated records drawn from them.

## Installation and configuration
From repository root, install requirements, download spaCy `en_core_web_sm`, run `python scripts/setup_data.py`, `python scripts/train.py`, `python scripts/evaluate.py`, and `python -m pytest -q`. Colab setup is provided in Quickstart. `config/settings.py` defines dataset and model paths. TopicModeler accepts topic count and method; the recorded run used seven topics and seed 42. Search uses multilingual MiniLM embeddings; summaries use DistilBART; translation uses Helsinki-NLP en/vi models. Model downloads require network access.

## Recorded results
Held-out accuracy 96.53%, macro F1 96.26% (288 test articles). Tech F1 93.48%, the lowest category. NMF NPMI 0.3147 versus LDA 0.1843; diversity 95.71% versus 77.14%. Search precision@5 86.67%, judged-pool recall@5 48.81% on nine queries. Summary factuality 4.55/5, coverage 3.05/5 (20 AI-assisted judgments). Language detection 40/40 on paraphrases. Temporal analysis covers eight observed months, with 12 of 20 records in November 2026. Conversation ORG filtering passed; 23 tests passed in supplied Colab evidence.

## Interfaces and extensions
See `docs/api_reference.md`. `src/advanced_workflows.py` adds explicit query expansion, category-filtered briefing and JSON export. `scripts/evaluate_extensions.py` compares baseline and expanded retrieval using the same judged pool, evaluates paired-event cross-language retrieval in both directions, and exports a personalized brief. Two new stub tests passed locally; full model results are pending. No claim of improvement is made before execution.

## Failure analysis and limitations
Rugby precision@5 was 0.20; one AI/software query had no positive top-ten judgments and was excluded. Summary coverage is weaker than factuality. Source URLs and dates require independent verification. Bilingual text is AI paraphrase from two editions of one publisher, not independent cultural evidence. Translation execution is not translation accuracy. Temporal counts are not representative trends. Classifier comparison to midterm is not controlled unless splits match. Flask is local only; production deployment is unverified.
