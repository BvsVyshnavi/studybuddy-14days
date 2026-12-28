from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

pdf_pages = PyPDFLoader("data/llm_survey.pdf").load()

print("PDF pages:", len(pdf_pages))
print("Metadata:", pdf_pages[0].metadata)

prompt = ChatPromptTemplate.from_template(
    "Summarise this text for a beginner in 5 bullet points:\n\n{text}"
)

summarise = prompt | get_llm() | StrOutputParser()

# Map: summarise each of the first 5 pages
pages = pdf_pages[:5]

page_summaries = summarise.batch(
    [{"text": page.page_content[:4000]} for page in pages]
)

# Reduce: summarise all page summaries together
final_summary = summarise.invoke({
    "text": "\n\n".join(page_summaries)
})

print("\nMAP-REDUCE PDF SUMMARY:\n")
print(final_summary)
