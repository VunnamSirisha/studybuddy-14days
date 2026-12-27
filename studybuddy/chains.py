
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet


# Initialize LLM
llm = get_llm()


# DAY 3: Generate a study explanation
def generate_explanation(topic):

    prompt = f"""
    Explain {topic} in simple beginner-friendly language.

    Include:
    1. Meaning
    2. Important concepts
    3. A simple example
    4. Real-world applications
    """

    response = llm.invoke(prompt)

    return response.content


# DAY 4: Generate a study summary
def generate_summary(topic):

    prompt = f"""
    Create a simple study summary about {topic}.

    Include:
    1. Main points
    2. Important definitions
    3. Key concepts
    4. Short conclusion

    Use beginner-friendly language.
    """

    response = llm.invoke(prompt)

    return response.content


# DAY 5: Generate Flashcards
def make_flashcards(topic):

    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"""
        Create exactly 5 beginner-friendly flashcards about {topic}.

        Each flashcard must contain:
        - A short question
        - A correct and simple answer

        Make all answers easy to understand.
        """
    )

    if len(result.cards) != 5:
        raise ValueError("Expected exactly 5 flashcards")

    return result

