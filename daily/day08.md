# Day 8: Document Loading and Summarisation

## Today's Learning
- Learned document loading using LangChain.
- Loaded PDF and text documents.
- Used PyPDFLoader and TextLoader.
- Implemented Stuff summarisation.
- Implemented Map-Reduce summarisation.

## Summarisation Methods

### Stuff
Combines all document content into one prompt and generates a summary.

### Map-Reduce
Summarises individual documents and combines their summaries.

## Practical Implementation
- Created loaders.py.
- Updated chains.py.
- Integrated summarisation into the Streamlit StudyBuddy app.
- Successfully loaded 2 documents.
- Tested both summarisation methods.

## Outcome
StudyBuddy can now load PDF and text files and generate AI summaries.