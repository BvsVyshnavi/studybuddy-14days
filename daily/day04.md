
# Day 4 - Prompt Templates and First Chain

## What I Learned
- Prompt templates use placeholders like {topic} and {level}.
- LCEL connects components using the pipe (|) operator.
- StrOutputParser converts AI responses into plain text.
- .batch() processes multiple inputs together.

## What I Built
1. explain_chain - Explains a topic at a selected learning level.
2. study_chain - Converts explanations into three revision points.

## Batch Testing
Tested three topics:
- Tokens
- Temperature
- Context Window

## Workflow vs Agent
A workflow follows steps predefined by the developer, whereas an agent decides which steps and tools to use based on the task.

## Result
Successfully created and tested my first two-step AI workflow using LangChain.
