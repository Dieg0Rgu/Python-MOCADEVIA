# Video: Deja de pagarle a OpenAI: Clasifica texto GRATIS en Python
# https://www.youtube.com/watch?v=M7Rk3kXpHxU

"""
Clasificador de intención 
Sin Apis, Sin Red y sin humo
"""

from __future__ import ennotations

import re
from typing import Dict, List, Tuple

INTENTS: Dict[str, Dict[str,Dict]] = {
    "greeting" : {
        "keywords" : ["hola", "buenas", "buen día", "buenos días", "hey", "hello", "saludos"],
        "priority" : 1
    }
}

STOPWORDS = {
    "de", "la", "el", "y", "o", "a", "un", "una", "que", "por", "para",
    "con", "sin", "mi" ,"tu", "su", "se", "lo", "las", "los", "del", "el"
}

def normalize_text(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\sáéíóúñü]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text

def tokenize(text : str) -> list[str]:
    text = normalize_text(text)
    tokens = text.split()

    return [ t for t in tokens if tokens if t not in STOPWORDS]

def score_intents(text: str, intent_data: Dict[str, object]) -> Tuple[int, List[str]]:
    normalized = normalize_text(text)
    tokens = set(tokenize(text))
    keywords: List[str] = intent_data["keywords"]
    priority: int = int(intent_data["priority"])

    score = 0
    matched: List[str] = []

    for keyword in keywords:
        kw = normalize_text(keyword)

        if kw in normalized:
            score += 1
            matched.append(keyword)

    # Ajuste por prioridad del tipo de intención
    score += priority

    return score, matched
