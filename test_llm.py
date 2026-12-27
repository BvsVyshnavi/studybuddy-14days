from studybuddy.llm import get_llm

llm = get_llm()

prompts = [
    "You are a patient teacher for absolute beginners.",
    "You are a strict examiner. Give a formal answer.",
    "You are a friendly teacher who explains using cricket examples."
]

question = "What is an AI Agent?"

for prompt in prompts:
    print("\nSYSTEM PROMPT:", prompt)

    response = llm.invoke([
        ("system", prompt),
        ("human", question)
    ])

    print("AI RESPONSE:", response.content)
    print("-" * 40)