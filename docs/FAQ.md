# FAQ and troubleshooting

| Symptom | Resolution |
|---|---|
| Missing BBC CSV | From repository root run `python scripts/setup_data.py`. Verify `data/raw/BBC News Train.csv` exists. |
| Git pull fails in Colab | Preserve outputs, clone into a fresh directory, restore the BBC CSV or run setup again. Do not reset uncommitted work. |
| Module not found | Run `pip install -r requirements.txt` in the active environment and restart the kernel if required. |
| spaCy model missing | Run `python -m spacy download en_core_web_sm`. |
| Slow first query | Pretrained models may download and initialize on first use. Warm up before the demonstration. |
| Follow up asks for an article | Search first in the same browser session. |
| Recent news request | BBC corpus is historical and lacks genuine publication dates. Do not interpret results as current news. |
| Query expansion lowers relevance | Use baseline search for general retrieval; the personalized brief currently expands queries automatically. |
| Flask error | Check `/api/health`, dataset availability and terminal logs. |
| Translation unavailable | Check model download access and runtime memory; do not claim translation quality from successful execution alone. |

Scores are not guarantees of factual accuracy. Verify source articles and use independent judgments for consequential decisions.
