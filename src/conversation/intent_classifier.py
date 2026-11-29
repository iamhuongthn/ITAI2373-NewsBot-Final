import re

ENTITY_TYPES = {
    'ORG': r'\b(organizations?|organisations?|companies|company|institutions?)\b',
    'PERSON': r'\b(people|persons?|individuals?)\b',
    'LOCATION': r'\b(locations?|places|countries|cities)\b',
}

def requested_entity_labels(query):
    labels = set()
    for kind, pattern in ENTITY_TYPES.items():
        if re.search(pattern, query.lower()):
            labels.update({'GPE', 'LOC'} if kind == 'LOCATION' else {kind})
    return labels

class IntentClassifier:
    def classify(self, query):
        q = query.lower().strip()
        if re.match(r'^(find|search|look for|retrieve)\b', q): return 'search'
        if any(w in q for w in ('translate','vietnamese','dịch')): return 'translate'
        if any(w in q for w in ('summarize','summary','tóm tắt')): return 'summarize'
        if re.search(r'\b(entit(?:y|ies))\b', q) or (requested_entity_labels(q) and re.search(r'\b(what|which|list|mentioned|identify|extract|show)\b', q)): return 'entities'
        if any(w in q for w in ('sentiment','positive','negative','tone')): return 'sentiment'
        return 'search'
