from langchain_community.document_loaders import WebBaseLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
).load()

print("Web documents:", len(web_docs))
print("Metadata:", web_docs[0].metadata)

prompt = ChatPromptTemplate.from_template(
    "Summarise for a beginner in 5 bullets:\n\n{text}"
)

summarise = prompt | get_llm() | StrOutputParser()

result = summarise.invoke({
    "text": web_docs[0].page_content[:8000]
})

print("\nWEB PAGE SUMMARY:\n")
print(result)
