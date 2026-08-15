# Simple keyword profile for message bodies
# Chapter 15, listing lst:ch13-email-keyword-profile

import re
from collections import Counter

TOKEN = re.compile(r"[A-Za-z][A-Za-z'-]{2,}")

def keyword_profile(texts, stopwords):
    """Count visible terms without pretending this is topic modelling."""
    counts = Counter()
    for text in texts.dropna().astype("string"):
        words = [w.lower() for w in TOKEN.findall(text)]
        counts.update(w for w in words if w not in stopwords)
    return counts.most_common(30)
