import pandas as pd
from src.advanced_workflows import expand_query, personalized_brief, export_brief
class Search:
    def search(self,q,top_k,indices=None):
        return [{'index':i,'text':'excerpt','score':.8} for i in (indices if indices is not None else [0,1])[:top_k]]
class Engine:
    df=pd.DataFrame({'category':['sport','tech'],'article_id':['bbc_0','bbc_1']})
    search_engine=Search()
def test_expansion():
    assert 'six nations' in expand_query('rugby tournament')
    assert expand_query('unknown')=='unknown'
def test_brief_export(tmp_path):
    import json
    r=personalized_brief(Engine(),'rugby','sport')
    assert [a['article_id'] for a in r['articles']]==['bbc_0']
    assert json.loads(export_brief(r,tmp_path/'brief.json').read_text())==r
