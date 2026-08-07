# Extracted from chapters/13/chapter13.tex:214-227
# Label: lst:ch13-email-keyword-profile
# Caption: Simple keyword profile for message bodies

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
