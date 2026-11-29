import pandas as pd
from src.conversation.interface import ConversationalInterface
from src.conversation.intent_classifier import IntentClassifier

class Engine:
    df=pd.DataFrame({'text':['Microsoft met Alice in London.']})
    def search(self,q,top_k=5): return [] if 'empty' in q else [{'index':0}]
    def entities(self,t): return [{'text':v,'label':k} for v,k in [('Microsoft','ORG'),('Alice','PERSON'),('London','GPE'),('today','DATE')]]
    def summarize(self,t): return t

def test_org_filter():
    b=ConversationalInterface(Engine()); b.ask('Find software companies')
    r=b.ask('What organizations are mentioned in it?')
    assert r['entities']==[{'text':'Microsoft','label':'ORG'}] and b.selected_index==0

def test_other_filters():
    b=ConversationalInterface(Engine()); b.ask('Find news')
    assert [e['label'] for e in b.ask('Which people are mentioned?')['entities']]==['PERSON']
    assert [e['label'] for e in b.ask('Which cities are mentioned?')['entities']]==['GPE']

def test_generic():
    b=ConversationalInterface(Engine()); b.ask('Find news'); assert len(b.ask('List entities')['entities'])==4

def test_reset():
    b=ConversationalInterface(Engine()); b.ask('Find news'); b.reset(); assert 'error' in b.ask('summarize')

def test_empty_search():
    b=ConversationalInterface(Engine()); b.ask('Find news'); b.ask('Find empty'); assert 'error' in b.ask('summarize')

def test_search_intent():
    assert IntentClassifier().classify('Find technology news about companies')=='search'
