# 🏷️ Named Entity Recognition (NER)

## 📌 Introduction

**Named Entity Recognition (NER)** is an NLP task that identifies and classifies important entities in text.

An entity is a real-world object or name mentioned in a sentence, such as:

- 👤 Person names
- 🏢 Organizations
- 📍 Locations
- 📅 Dates
- 💰 Monetary values
- ⏰ Time expressions

NER helps computers identify *who*, *where*, *when*, and *what* is mentioned in a piece of text.

### 🔍 Example

**Input Text:**

```text
Elon Musk founded SpaceX in California in 2002.
```

**NER Output:**

| Entity | Entity Type |
|---|---|
| Elon Musk | PERSON |
| SpaceX | ORGANIZATION |
| California | LOCATION |
| 2002 | DATE |

NER identifies the entities and assigns an appropriate category to each one.

---

## 1️⃣ How Named Entity Recognition Works

NER uses NLP models to identify entity boundaries and classify the identified words or phrases.

### ⚙️ Basic Workflow

```text
          Input Text
              |
              v
           Tokenizer
              |
              v
          Token IDs
              |
              v
       Pretrained Model
              |
              v
       Token Representations
              |
              v
       Entity Classification
              |
              v
        Identified Entities
```

### 🔹 Main Steps

1. **Input Text:** The model receives a sentence or document.
2. **Tokenization:** The text is divided into tokens.
3. **Model Processing:** A pretrained Transformer processes the tokens.
4. **Entity Classification:** Each token receives an entity label.
5. **Entity Extraction:** Related tokens are combined to identify complete entities.

---

## 2️⃣ Common Entity Types

NER models identify different categories of entities.

| Entity Type | Meaning | Example |
|---|---|---|
| PERSON | Names of people | Rahul Sharma |
| ORG | Organizations and companies | Google |
| LOC | Geographical locations | Rajasthan |
| GPE | Countries, cities, and states | India, Jaipur |
| DATE | Dates and years | 19 December 2026 |
| TIME | Time expressions | 10:30 AM |
| MONEY | Monetary values | ₹5,000 |
| PERCENT | Percentage values | 25% |

**Note:** Entity labels depend on the dataset and model. For example, some NER datasets use `LOC`, while others distinguish between `LOC` and `GPE`.

---

## 3️⃣ Understanding BIO Tagging

NER models commonly use the **BIO tagging scheme** to identify the boundaries of entities.

BIO stands for:

- **B (Beginning):** First token of an entity.
- **I (Inside):** Remaining tokens of the same entity.
- **O (Outside):** Token that does not belong to any entity.

### 🔍 Example

Consider the sentence:

```text
Sundar Pichai works at Google in India.
```

Its BIO representation could be:

| Token | BIO Tag |
|---|---|
| Sundar | B-PER |
| Pichai | I-PER |
| works | O |
| at | O |
| Google | B-ORG |
| in | O |
| India | B-LOC |

### 🧠 Understanding the Tags

```text
Sundar Pichai

Sundar  -> B-PER
Pichai  -> I-PER
```

Both tokens belong to the same person entity.

```text
Google

Google -> B-ORG
```

Google is a single-token organization entity.

```text
works at

works -> O
at    -> O
```

These words do not belong to any named entity.

BIO tagging helps the model distinguish between entity boundaries and entity categories.

---

## 4️⃣ NER Using Pretrained Models

Hugging Face Transformers provides pretrained models for Named Entity Recognition.

We can use `pipeline()` to perform NER without manually building the complete model architecture.

A commonly used checkpoint is:

`dslim/bert-base-NER`

This is a BERT-based model fine-tuned for token classification and NER.

### 💻 Code

```python
from transformers import pipeline

# Load pretrained NER model
ner = pipeline(
    "ner",
    model="dslim/bert-base-NER",
    aggregation_strategy="simple"
)

# Input text
text = "Elon Musk founded SpaceX in California."

# Perform NER
results = ner(text)

# Display identified entities
for entity in results:
    print("Entity:", entity["word"])
    print("Type:", entity["entity_group"])
    print("Confidence:", round(entity["score"], 4))
    print()
```

### 🔍 Explanation

**1. Load NER Pipeline**

```python
ner = pipeline(
    "ner",
    model="dslim/bert-base-NER",
    aggregation_strategy="simple"
)
```

- `pipeline("ner")` creates a Named Entity Recognition pipeline.
- `model` specifies the pretrained NER checkpoint.
- `aggregation_strategy="simple"` combines related token predictions into complete entities.

**2. Provide Input Text**

```python
text = "Elon Musk founded SpaceX in California."
```

The sentence contains person, organization, and location entities.

**3. Perform NER**

```python
results = ner(text)
```

The model identifies entities and predicts their categories.

**4. Display Results**

```python
for entity in results:
    print("Entity:", entity["word"])
    print("Type:", entity["entity_group"])
```

This displays the extracted entity and its predicted category.

---

## 5️⃣ Understanding NER Output

The NER pipeline returns information about each identified entity.

A typical result contains:

| Field | Description |
|---|---|
| `entity_group` | Predicted entity category |
| `score` | Model confidence score |
| `word` | Extracted entity text |
| `start` | Starting character position |
| `end` | Ending character position |

### 🔍 Example Output Structure

```python
[
    {
        "entity_group": "PER",
        "score": 0.99,
        "word": "Elon Musk",
        "start": 0,
        "end": 9
    },
    {
        "entity_group": "ORG",
        "score": 0.98,
        "word": "SpaceX",
        "start": 18,
        "end": 24
    }
]
```

**Note:** These values are illustrative. Actual predictions and confidence scores depend on the model and input text.

---

## 6️⃣ Token Classification in NER

NER is a token classification task because the model predicts a label for each token.

Hugging Face provides `AutoModelForTokenClassification` for loading models designed for this task.

### ⚙️ Basic Architecture

```text
            Input Text
                |
                v
             Tokenizer
                |
                v
             Token IDs
                |
                v
        Transformer Encoder
                |
                v
        Contextual Representations
                |
                v
       Token Classification Head
                |
                v
          Entity Labels
```

The Transformer generates contextual representations, and the classification head predicts an entity label for each token.

### 🔹 Sequence Classification vs Token Classification

| Feature | Sequence Classification | Token Classification |
|---|---|---|
| Prediction | One label for the entire input | One label per token |
| Main Purpose | Classify text | Classify individual tokens |
| Example | Positive / Negative | PERSON / ORG / O |
| Common Task | Sentiment Analysis | NER |

---

## 7️⃣ Applications of NER

NER is used in many real-world NLP applications.

### 🎯 Common Applications

- 📰 **News Analysis:** Identifies people, organizations, and locations in news articles.
- 🏥 **Healthcare:** Extracts medical terms, medicine names, and other entities from medical text.
- 💬 **Chatbots:** Identifies names, locations, dates, and other important information from user messages.
- 📄 **Information Extraction:** Extracts structured information from unstructured documents.
- 🔎 **Search Engines:** Helps identify important entities in search queries.
- 💼 **Business Intelligence:** Extracts company names, financial values, and people from business documents.

---

## 8️⃣ Advantages and Limitations of NER

### ✅ Advantages

- 🎯 Automatically identifies important entities in text.
- 📊 Converts unstructured text into structured information.
- ⚡ Reduces manual information extraction.
- 🔄 Can process large amounts of text.
- 🤗 Pretrained Transformer models make implementation easier.

### ⚠️ Limitations

- 🧩 The same word can represent different entities depending on context.
- 📚 Model performance depends on its training data.
- 🌍 Some models perform better in specific languages than others.
- 🔤 Unusual names and domain-specific terms can be difficult to recognize.
- 🎯 Incorrect entity boundaries or labels can produce extraction errors.

---

## 🎯 Key Takeaways

- 🏷️ Named Entity Recognition identifies and classifies entities in text.
- 👤 Common entities include people, organizations, locations, dates, and monetary values.
- 🔤 BIO tagging identifies entity boundaries using B, I, and O labels.
- 🧠 NER is a token classification task.
- 🏗️ Transformer models generate contextual representations for entity classification.
- 🤗 Hugging Face provides `pipeline("ner")` for pretrained NER models.
- ⚙️ `AutoModelForTokenClassification` loads models designed for token-level predictions.
- 🚀 NER is widely used in information extraction, chatbots, document processing, and text analysis.
