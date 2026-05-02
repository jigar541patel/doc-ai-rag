from dataclasses import dataclass
from typing import List

@dataclass
class Document:
    text: str
    chunks: List[str]

@dataclass
class AnswerResult:
    answer: str
    source: str