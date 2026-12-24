
from studybuddy.chains import study_chain

topics = [
    {"level": "college", "topic": "tokens"},
    {"level": "college", "topic": "temperature"},
    {"level": "college", "topic": "context window"}
]

results = study_chain.batch(topics)

for topic, result in zip(topics, results):
    print("\nTOPIC:", topic["topic"])
    print("REVISION POINTS:")
    print(result)
    print("----------------------")
