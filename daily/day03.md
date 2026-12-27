
# Day 3 – Open and Closed Models: Groq, Ollama and LangChain

## 1. Objective
Compare cloud-based Groq models with a locally running Ollama model based on speed and answer quality.

## 2. Models Compared
- Groq Large: `openai/gpt-oss-120b`
- Groq Small: `openai/gpt-oss-20b`
- Ollama Local: `llama3.2`

## 3. Speed Comparison

| Model | AI Agent | AI vs ML | Python Functions |
|---|---:|---:|---:|
| Groq Large | 1.44 sec | 1.36 sec | 2.55 sec |
| Groq Small | 0.99 sec | 2.66 sec | 2.35 sec |
| Ollama Local | 38.08 sec | 70.69 sec | 116.41 sec |

## 4. Quality Comparison

| Model | Quality Score | Observation |
|---|---:|---|
| Groq Large | 5/5 | Detailed and well-structured answers |
| Groq Small | 4/5 | Good answers with fast response times |
| Ollama Local | 3/5 | Understandable answers, but some factual mistakes |

*Quality scores are my subjective evaluation.*

## 5. Key Observations
- Groq models responded much faster than the local Ollama model in my tests.
- Groq Large provided detailed and structured explanations.
- Groq Small was also fast and provided useful answers.
- Ollama runs locally, but response generation was slower on my laptop.
- Ollama's Python functions explanation contained an incorrect example about changing variable values.

## 6. Conclusion
For my StudyBuddy project, I prefer Groq Large because it provides detailed answers with much faster response times in my tests. Ollama is useful for experimenting with local models and understanding local AI execution.
