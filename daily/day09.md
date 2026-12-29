# Day 09 – Text Splitting and Embeddings

## What I Learned

1. **Text Splitting:** Dividing large documents into smaller chunks for easy searching.
2. **RecursiveCharacterTextSplitter:** Splits text using paragraphs, sentences and smaller character boundaries.
3. **Chunk Size:** Controls the maximum size of each text chunk.
4. **Chunk Overlap:** Keeps some common text between consecutive chunks.
5. **Embeddings:** Converts text into numerical vectors representing meaning.
6. **Cosine Similarity:** Measures the similarity between two text embeddings.
7. **Hugging Face:** Used a free local embedding model.

## Practical Tasks Completed

- Tested text splitting with chunk sizes 300, 1000 and 2000.
- Generated embeddings for six sentences.
- Used the all-MiniLM-L6-v2 embedding model.
- Calculated cosine similarity for all 15 unique sentence pairs.

## Chosen Chunk Size

**Chunk Size: 1000 characters**

**Chunk Overlap: 200 characters**

Reason: I selected 1000 characters because it provides a balance between retaining useful context and creating smaller searchable chunks.

## Files Created

- `studybuddy/kb.py`
- `test_chunks.py`
- `test_embeddings.py`
- `test_similarity.py`

## Conclusion

Today I learned how to split documents into smaller chunks, convert text into embeddings and compare sentence meanings using cosine similarity. These concepts are important for building Retrieval-Augmented Generation (RAG) applications.