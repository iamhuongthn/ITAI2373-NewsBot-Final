"""Explicit, opt-in query expansion and source-linked briefing workflows."""
import re
from src.utils.export import export_json

TERMS = {'rugby': 'six nations union match', 'football': 'soccer league cup', 'cybersecurity': 'computer security hacking privacy', 'mobile': 'cellular handset smartphone', 'economy': 'economic growth inflation interest rates', 'ai': 'artificial intelligence machine learning'}

def expand_query(query):
    words = set(re.findall(r'\w+', query.lower()))
    return ' '.join([query] + [v for k,v in TERMS.items() if k in words])

def personalized_brief(engine, query, category=None, top_k=5):
    if not query.strip() or not 1 <= top_k <= 20: raise ValueError('Provide query and top_k 1–20')
    if engine.search_engine is None: engine.initialize_search()
    indices = None
    if category is not None:
        if category not in set(engine.df.category): raise ValueError('Unknown category')
        indices = engine.df.index[engine.df.category == category].tolist()
    results = engine.search_engine.search(expand_query(query), top_k, indices=indices)
    return {'query':query,'expanded_query':expand_query(query),'category':category,'articles':[dict(r,article_id=engine.df.iloc[r['index']]['article_id']) for r in results], 'note':'Retrieved excerpts, not independently verified facts.'}

def export_brief(report,path):
    return export_json(report,path)
