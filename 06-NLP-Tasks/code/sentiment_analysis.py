from transformers import pipeline

# Load a pretrained sentiment analysis model
sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

# Input text
text = "I love learning Artificial Intelligence and Machine Learning."

# Perform sentiment analysis
result = sentiment_analyzer(text)

# Display the result
print("Input Text:", text)
print("Sentiment:", result[0]["label"])
print("Confidence Score:", result[0]["score"])
