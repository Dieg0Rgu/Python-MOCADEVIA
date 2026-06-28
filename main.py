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


