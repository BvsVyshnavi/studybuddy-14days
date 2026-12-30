
# Day 10 - Vector Stores and Retrievers

## What I Learned

1. Vector stores store document chunks and their embeddings.
2. ChromaDB is a vector database that runs locally.
3. Semantic search finds documents based on meaning rather than exact keywords.
4. Retrievers return relevant document chunks for a question.
5. The k parameter controls how many chunks are retrieved.
6. MMR (Maximum Marginal Relevance) retrieves relevant and diverse chunks.

## Implementation

- Used ChromaDB as the vector store.
- Used HuggingFaceEmbeddings with all-MiniLM-L6-v2.
- Created a persistent database using chroma_db/.
- Indexed 1118 document chunks.
- Implemented build_index() and get_retriever().

## Five Search Questions

1. How are LLMs trained?
   - Retrieved relevant passages from pages 2, 3 and 5.

2. What is pre-training in language models?
   - Retrieved pages 15, 100 and 111. Results were partially relevant.

3. What are emergent abilities of LLMs?
   - Retrieved relevant passages from pages 4 and 5.

4. How are large language models aligned with human preferences?
   - Retrieved relevant passages from pages 37 and 39.

5. What are the applications of large language models?
   - Retrieved some relevant introductory content, but results were not fully satisfactory.

## Comparing k Values

Question: What is alignment tuning in LLMs?

- k=2: Retrieved 2 chunks.
- k=6: Retrieved 6 chunks.

Observation: k=2 provides focused results, while k=6 provides more context.

## Normal Search vs MMR

Question: How are LLMs aligned with human preferences?

Normal Search Pages: 5, 2, 75, 35

MMR Search Pages: 5, 2, 75, 35

Observation: Both methods returned the same four chunks in this test.

## Conclusion

Successfully created a persistent ChromaDB vector store and implemented semantic search and retrievers in StudyBuddy.
