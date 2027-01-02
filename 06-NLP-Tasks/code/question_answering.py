from transformers import pipeline

# Load a pretrained question-answering model
qa_pipeline = pipeline(
    "question-answering",
    model="deepset/bert-base-cased-squad2"
)

# Context containing the answer
context = """
Artificial Intelligence is a branch of computer science.
It enables machines to perform tasks that normally require
human intelligence, such as learning, reasoning, and problem-solving.
"""

# Question
question = "What is Artificial Intelligence?"

# Perform question answering
result = qa_pipeline(
    question=question,
    context=context
)

# Display the result
print("Context:", context)
print("\nQuestion:", question)
print("Answer:", result["answer"])
print("Confidence Score:", result["score"])
