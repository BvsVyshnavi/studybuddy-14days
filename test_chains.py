
from studybuddy.chains import explain_chain, study_chain

# Test 1: Explain a topic
result = explain_chain.invoke({
    "level": "college",
    "topic": "Python functions"
})

print("EXPLANATION:")
print(result)

# Test 2: Generate revision points
points = study_chain.invoke({
    "level": "college",
    "topic": "Python functions"
})

print("\nREVISION POINTS:")
print(points)
# Test batch processing with three topics
topics = [
    {"level": "college", "topic": "Tokens"},
    {"level": "college", "topic": "Temperature"},
    {"level": "college", "topic": "Context Window"}
]

results = study_chain.batch(topics)

print("\nBATCH RESULTS:")

for result in results:
    print(result)
    print("----------------")