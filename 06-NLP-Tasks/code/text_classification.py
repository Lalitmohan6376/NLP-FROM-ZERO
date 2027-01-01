from transformers import pipeline

# Load a pretrained text classification model
classifier = pipeline(
    "text-classification",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

# Input text
text = "I really enjoyed this movie. The acting was amazing!"

# Perform text classification
result = classifier(text)

# Display the result
print("Input Text:", text)
print("Predicted Label:", result[0]["label"])
print("Confidence Score:", result[0]["score"])
