
from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(
        description="A short educational question"
    )

    answer: str = Field(
        description="A clear one-line answer"
    )


class FlashcardSet(BaseModel):
    topic: str = Field(
        description="The topic of the flashcards"
    )

    cards: list[Flashcard] = Field(
        description="Exactly five flashcards"
    )


class QuizQuestion(BaseModel):
    question: str = Field(
        description="A multiple-choice question"
    )

    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four answer options"
    )

    correct_index: int = Field(
        ge=0,
        le=3,
        description="Zero-based index of the correct option"
    )


class QuizSet(BaseModel):
    topic: str = Field(
        description="The quiz topic"
    )

    questions: list[QuizQuestion] = Field(
        description="Exactly three quiz questions"
    )
