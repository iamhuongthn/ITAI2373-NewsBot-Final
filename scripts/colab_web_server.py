"""Warm up the real NLP engine before serving the classroom demo."""
import os
from app import app, get_engine

if __name__ == '__main__':
    engine = get_engine()
    results = engine.search('Find articles about rugby tournaments')
    if not results:
        raise RuntimeError('Search warmup returned no results')
    text = engine.df.iloc[results[0]['index']]['text']
    engine.entities(text)
    if os.environ.get('NEWSBOT_WARM_SUMMARY', '1') == '1':
        engine.summarize(text)
    print('NewsBot warmup complete', flush=True)
    app.run(host='127.0.0.1', port=int(os.environ.get('PORT', '5000')), debug=False, threaded=False)
