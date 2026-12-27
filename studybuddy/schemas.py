
from pydantic import BaseModel, Field
from typing import List


class Flashcard(BaseModel):

    question: str = Field(
        description="A short beginner-friendly question"
    )

    answer: str = Field(
        description="A correct and simple answer"
    )


class FlashcardSet(BaseModel):

    topic: str

    cards: List[Flashcard]

