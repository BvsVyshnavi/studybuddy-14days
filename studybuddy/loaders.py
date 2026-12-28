from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader

def load_all(folder="data"):
    documents = []

    folder_path = Path(folder)

    for file in folder_path.iterdir():
        if file.suffix.lower() == ".pdf":
            documents.extend(PyPDFLoader(str(file)).load())

        elif file.suffix.lower() == ".txt":
            documents.extend(TextLoader(str(file), encoding="utf-8").load())

    return documents
