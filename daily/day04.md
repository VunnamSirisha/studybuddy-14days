
# Day 04 - Building AI Workflows with LangChain

## What I Learned

1. Prompt Templates:
   Learned how to create reusable prompts using variables
   such as {topic} and {level}.

2. LCEL:
   Learned how to connect prompts, language models,
   and output parsers using the pipe operator.

3. Output Parsers:
   Learned how StrOutputParser converts AI messages
   into plain text.

4. Workflows vs Agents:
   A workflow follows predefined steps designed by the
   developer, whereas an agent decides its actions.

5. Batch Processing:
   Learned how to process multiple inputs using .batch().

## What I Built

- Created explain_chain to explain topics at different levels.
- Created study_chain to generate three revision points.
- Tested the workflow with multiple topics using batch().

## Technologies Used

- Python
- LangChain
- LCEL
- Groq LLM
- VS Code

## Project

StudyBuddy - 14 Days of AI Agents
