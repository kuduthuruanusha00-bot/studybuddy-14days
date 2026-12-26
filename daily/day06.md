# Day 6 – A Chatbot That Remembers

## What I Learned
- LLMs are stateless by default.
- Chat history helps an AI chatbot remember previous messages.
- Conversation history must be sent with every LLM call.
- Long conversations use more tokens and may exceed the context window.
- Trimming history helps manage conversation length.

## Implementation
Created `studybuddy/chat.py` using LangChain messages.

Implemented:
- System message for StudyBuddy's personality.
- Human messages and AI responses stored in history.
- Conversation history passed to the LLM.
- History trimming to keep the system message and recent messages.

## Experiment Results

**Before trimming:** StudyBuddy remembered my name (Anusha) and exam date (January 10).

**After restarting:** StudyBuddy could not remember my details because conversation history was stored only in memory.

**After trimming:** StudyBuddy forgot my name and exam date because older messages were removed from the conversation history.

## Key Takeaway
An LLM does not automatically remember previous conversations. The application must send conversation history with every request to provide context.

#14DaysOfAI #LangChain #AI #StudyBuddy