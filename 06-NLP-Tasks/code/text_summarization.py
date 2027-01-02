from transformers import pipeline

# Load a pretrained text summarization model
summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)

# Input text
text = """
Artificial Intelligence is transforming many industries.
It is used in healthcare to support medical diagnosis,
in education to personalize learning, and in transportation
to improve navigation. AI systems can analyze large amounts
of data and help people make better decisions.
"""

# Perform text summarization
result = summarizer(
    text,
    max_length=60,
    min_length=20,
    do_sample=False
)

# Display the summary
print("Original Text:", text)
print("\nSummary:", result[0]["summary_text"])
