from transformers import pipeline

# Load a pretrained POS tagging model
pos_tagger = pipeline(
    "token-classification",
    model="QCRI/bert-base-multilingual-cased-pos-english"
)

# Input text
text = "Artificial Intelligence is changing the world."

# Perform POS tagging
result = pos_tagger(text)

# Display the POS tags
print("Input Text:", text)
print("\nPart-of-Speech Tags:")

for token in result:
    print("Word:", token["word"])
    print("POS Tag:", token["entity"])
    print()
