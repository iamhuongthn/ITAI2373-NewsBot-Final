"""Small stateful conversational interface with source-grounded follow-ups."""
from src.conversation.intent_classifier import IntentClassifier, requested_entity_labels
class ConversationalInterface:
    def __init__(self,engine):
        self.engine=engine
        self.intent=IntentClassifier()
        self.selected_index=None
    def reset(self):
        self.selected_index=None
    def ask(self,query):
        if not isinstance(query,str) or not query.strip():
            return {'error':'Query must be nonempty'}
        intent=self.intent.classify(query)
        if intent=='search':
            results=self.engine.search(query,top_k=5)
            self.selected_index=int(results[0]['index']) if results else None
            return {'intent':intent,'results':results,'selected_article_id':self.selected_index}
        if self.selected_index is None or not 0<=self.selected_index<len(self.engine.df):
            return {'intent':intent,'error':'Search for an article first.'}
        article=self.engine.df.iloc[self.selected_index]['text']
        if intent=='summarize':return {'intent':intent,'summary':self.engine.summarize(article)}
        if intent=='entities':
            entities=self.engine.entities(article)
            labels=requested_entity_labels(query)
            if labels: entities=[e for e in entities if e.get('label') in labels]
            return {'intent':intent,'entities':entities,'selected_article_id':self.selected_index}
        if intent=='sentiment':return {'intent':intent,'sentiment':self.engine.sentiment(article)}
        if intent=='translate':return {'intent':intent,'translation':self.engine.translate(article[:1500],'en','vi')}
        return {'intent':intent,'error':'Unsupported intent'}
