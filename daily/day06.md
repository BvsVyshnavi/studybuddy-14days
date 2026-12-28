# Day 6 – A Chatbot That Remembers

## What I Learned
- LLMs are stateless and do not automatically remember previous conversations.
- Chat history stores previous user and AI messages.
- Conversation history must be sent with every LLM call.
- Longer history increases token usage and response time.
- Trimming removes older messages to control token usage.
- System messages define the chatbot's personality and behaviour.

## What I Built
Created `studybuddy/chat.py` with:
- A chat function that accepts conversation history and user input.
- System message defining StudyBuddy's persona.
- Human and AI messages stored in conversation history.
- A trimming rule to keep the system message and last four messages.

## Memory Experiment

### Before Trimming
StudyBuddy remembered:
- Name: Vyshnavi
- Exam date: January 10

### After Trimming
StudyBuddy remembered the exam date but forgot the name because the older message was removed from history.

## Conclusion
I learned that LLMs need conversation history to maintain context. Trimming helps reduce token usage, but it can cause the chatbot to forget older information.

**Day 6 completed – 14 Days of AI Agents Challenge.**