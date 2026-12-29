from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

sentences = [
    "Python is a programming language.",
    "Python is used for software development.",
    "I love learning Python.",
    "The weather is sunny today.",
    "I enjoy playing cricket.",
    "My favourite food is pizza."
]

embeddings = model.encode(sentences)

print("Number of sentences:", len(sentences))
print("Embedding shape:", embeddings.shape)

for sentence, embedding in zip(sentences, embeddings):
    print("\nSentence:", sentence)
    print("First 5 embedding numbers:", embedding[:5])