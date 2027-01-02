from transformers import pipeline

# Load a pretrained NER model
ner = pipeline(
    "token-classification",
    model="dslim/bert-base-NER",
    aggregation_strategy="simple"
)

# Input text
text = "Lalit works at Google in India."

# Perform named entity recognition
result = ner(text)

# Display the extracted entities
print("Input Text:", text)
print("\nNamed Entities:")

for entity in result:
    print("Word:", entity["word"])
    print("Entity:", entity["entity_group"])
    print("Confidence Score:", entity["score"])
    print()
