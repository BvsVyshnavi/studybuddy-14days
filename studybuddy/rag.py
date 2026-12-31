
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.kb import build_index

store = build_index()

rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """Answer the question using only the provided context.

If the context does not contain enough relevant information,
say: I don't know from these notes.

Do not guess or use outside knowledge.

Context:
{context}"""
    ),
    ("human", "{question}")
])


def retrieve_context(question):
    results = store.similarity_search_with_score(
        question,
        k=4
    )

    relevant_docs = [
        (doc, distance)
        for doc, distance in results
        if distance < 1.4
    ]

    context = "\n\n".join(
        f"[Source: {doc.metadata.get('source')} | "
        f"Page: {doc.metadata.get('page', 'N/A')}]\n"
        f"{doc.page_content}"
        for doc, distance in relevant_docs
    )

    return context, relevant_docs


def rag_answer(question):
    context, sources = retrieve_context(question)

    if not sources:
        return {
            "answer": "I don't know from these notes.",
            "sources": []
        }

    answer = (
        rag_prompt
        | get_llm()
        | StrOutputParser()
    ).invoke({
        "context": context,
        "question": question
    })

    return {
        "answer": answer,
        "sources": sources
    }


rag_chain = rag_answer
