
from studybuddy.chains import explain_chain, study_chain

# Test 1: Explain one topic
result = explain_chain.invoke({
    "level": "college",
    "topic": "Machine Learning"
})

print("EXPLANATION:")
print(result)

# Test 2: Generate revision points
result = study_chain.invoke({
    "level": "college",
    "topic": "Machine Learning"
})

print("\nREVISION POINTS:")
print(result)
