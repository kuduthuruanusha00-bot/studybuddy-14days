from studybuddy.kb import build_index

store = build_index()

questions = [
    "How are LLMs trained?",
    "What is artificial intelligence?",
    "What is machine learning?",
    "How do neural networks work?",
    "What are the applications of AI?"
]

print("\n===== DAY 10: SEMANTIC SEARCH =====")

for question in questions:
    print("\nQuestion:", question)

    results = store.similarity_search(question, k=3)

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}:")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page", "N/A"))
        print("Content:", doc.page_content[:200])
        print("\n===== COMPARING K VALUES =====")

question = "What is artificial intelligence?"

print("\n--- K = 2 ---")
results = store.similarity_search(question, k=2)

for doc in results:
    print(doc.page_content[:150])


print("\n--- K = 6 ---")
results = store.similarity_search(question, k=6)

for doc in results:
    print(doc.page_content[:150])


print("\n===== MMR SEARCH =====")

results = store.max_marginal_relevance_search(
    question,
    k=4,
    fetch_k=10
)

for doc in results:
    print(doc.page_content[:150])
    print("\n===== DATABASE CHECK =====")

all_data = store.get()

print("Total chunks:", len(all_data["ids"]))
print("\n===== RETRIEVER TEST =====")

retriever = store.as_retriever(
    search_kwargs={"k": 2}
)

results = retriever.invoke(
    "What is artificial intelligence?"
)

for doc in results:
    print("Source:", doc.metadata.get("source"))
    print("Content:", doc.page_content[:150])


print("\n===== MMR RETRIEVER =====")

diverse = store.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 2, "fetch_k": 4}
)

results = diverse.invoke(
    "What is artificial intelligence?"
)

for doc in results:
    print("Source:", doc.metadata.get("source"))
    print("Content:", doc.page_content[:150])