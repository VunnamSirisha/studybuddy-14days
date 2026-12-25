
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm

from studybuddy.schemas import (
    FlashcardSet,
    QuizSet
)


llm = get_llm()


# DAY 4: Prompt Templates

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# DAY 5: Generate Flashcards

def make_flashcards(topic):

    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner flashcards about {topic}. "
        "Each flashcard must have a short question and a correct answer."
    )

    if len(result.cards) != 5:
        raise ValueError("Expected exactly 5 flashcards")

    return result


# DAY 5: Generate Quiz

def make_quiz(topic):

    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"Create exactly 3 beginner multiple-choice questions about {topic}. "
        "Each question must have exactly 4 different options. "
        "The correct_index must be between 0 and 3. "
        "Use zero-based indexing."
    )

    if len(result.questions) != 3:
        raise ValueError("Expected exactly 3 quiz questions")

    for question in result.questions:

        if len(question.options) != 4:
            raise ValueError("Each question must have exactly 4 options")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index")

    return result
