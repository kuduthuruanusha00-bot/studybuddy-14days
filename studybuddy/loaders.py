
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_all(folder="data"):
    documents = []

    folder_path = Path(folder)

    # Load every PDF file
    for pdf_file in folder_path.glob("*.pdf"):
        loader = PyPDFLoader(str(pdf_file))
        documents.extend(loader.load())

    # Load every text file
    for text_file in folder_path.glob("*.txt"):
        loader = TextLoader(str(text_file), encoding="utf-8")
        documents.extend(loader.load())

    return documents


if __name__ == "__main__":
    docs = load_all()

    print("\n===== STUDYBUDDY DOCUMENT LOADER =====")

    print("Total documents loaded:", len(docs))

    for i, doc in enumerate(docs, start=1):
        print(f"\nDocument {i}")
        print("Content:", doc.page_content[:200])
        print("Metadata:", doc.metadata)
