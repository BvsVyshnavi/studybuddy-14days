# Day 8 - Load Documents and Summarise Them

## What I learned
- LangChain Documents contain page_content and metadata.
- Document loaders can load PDF, text files and web pages.
- Stuff summarisation sends all text in one prompt.
- Map-Reduce summarisation summarises smaller sections and combines them.

## What I built
- Loaded a PDF document.
- Loaded a web page.
- Loaded a text file.
- Implemented Stuff summarisation.
- Implemented Map-Reduce summarisation.
- Created studybuddy/loaders.py.
- Added summarise_chain to chains.py.
- Added Summarise My Notes button to Streamlit.

## Comparison
- Stuff summarisation was faster for short documents.
- Map-Reduce was useful for longer documents.
- Map-Reduce provided a structured summary of different sections.

## Result
Successfully added document loading and summarisation to StudyBuddy.
