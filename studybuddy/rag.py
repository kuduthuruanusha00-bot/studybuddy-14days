
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


retriever = get_retriever()


rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """Answer only using the context below.
If the answer is not available in the context,
say "I don't know from these notes."

Use the source file and page number when answering.

Context:
{context}"""
    ),
    ("human", "{question}"),
])


def format_docs(docs):
    formatted = []

    for doc in docs:
        source = Path(doc.metadata.get("source", "Unknown")).name

        page = doc.metadata.get("page")

        if isinstance(page, int):
            page = page + 1

        formatted.append(
            f"[Source: {source}, Page: {page if page is not None else '-'}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted)


rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)
def get_sources(question):
    docs = retriever.invoke(question)

    sources = []

    for doc in docs:
        source = Path(
            doc.metadata.get("source", "Unknown")
        ).name

        page = doc.metadata.get("page")

        if isinstance(page, int):
            page += 1

        sources.append({
            "file": source,
            "page": page if page is not None else "N/A"
        })

    return sources