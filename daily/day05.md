
# Day 5 - Structured Output with Pydantic

## What I Learned

- Why free text is difficult for Python programs to process.
- What structured output means.
- How Pydantic BaseModel defines data structures.
- How Field() describes and validates fields.
- How LangChain with_structured_output() works.
- How to validate AI-generated data.

## What I Built

1. Created Flashcard and FlashcardSet models.
2. Created QuizQuestion and QuizSet models.
3. Implemented make_flashcards(topic).
4. Implemented make_quiz(topic).
5. Added validation for four quiz options.
6. Checked correct answer indexes between 0 and 3.
7. Built a terminal quiz with automatic score calculation.

## Technologies Used

- Python
- LangChain
- Groq
- Pydantic

## Project Files

- studybuddy/schemas.py
- studybuddy/chains.py
- test_flashcards.py
- run_quiz.py

## Challenge

Built an AI-powered flashcard and quiz generator
that returns structured and validated data.

## Key Learning

Structured output makes AI responses easier
for Python applications to process and use.
