

from studybuddy.llm import get_llm

question = "Explain AI using a cricket example."

# Temperature 0
llm = get_llm(temperature=0)

reply = llm.invoke([
    ("system", "You are a friendly cricket expert."),
    ("human", question)
])

print("\nTEMPERATURE 0:")
print(reply.content)


# Temperature 1
llm = get_llm(temperature=1)

reply = llm.invoke([
    ("system", "You are a friendly cricket expert."),
    ("human", question)
])

print("\nTEMPERATURE 1:")
print(reply.content)
