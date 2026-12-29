from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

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

similarity = cosine_similarity(embeddings)

print("COSINE SIMILARITY SCORES\n")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        print(f"Sentence {i+1} and {j+1}: {similarity[i][j]:.4f}")