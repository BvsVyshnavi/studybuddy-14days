from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Python is a popular programming language. It is easy to learn and widely used.

Python is used in data science, artificial intelligence, machine learning and web development.

Data science involves collecting, cleaning and analysing data to find useful information.

Machine learning allows computers to learn patterns from data and make predictions.

Artificial intelligence helps machines perform tasks that normally require human intelligence.
""" * 20

for size in [300, 1000, 2000]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    print("\nChunk size:", size)
    print("Number of chunks:", len(chunks))

    for i, chunk in enumerate(chunks):
        print(f"Chunk {i+1}:", chunk[:100].replace("\n", " "))