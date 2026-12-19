# ⚖️ Text Classification vs Token Classification

## 📌 Introduction

Text Classification and Token Classification are two important NLP tasks used to understand and categorize text.

Both tasks use machine learning models to assign labels to text, but they differ in what they classify.

- **Text Classification:** Assigns a label to an entire text or sentence.
- **Token Classification:** Assigns a label to individual tokens (words or subwords) within a text.

Understanding this difference is important when selecting and using pretrained Transformer models.

## 📝 1. Text Classification

Text Classification is an NLP task that assigns one or more categories to an entire piece of text.

The model reads the input text and predicts its overall category.

**Example:**

```text
Input:
I really enjoyed this movie.

Output:
POSITIVE
```

The model classifies the complete sentence as positive.

### 🎯 Common Applications

- 😊 **Sentiment Analysis:** Identifying positive, negative, or neutral opinions.
- 📧 **Spam Detection:** Classifying messages as spam or not spam.
- 📰 **Topic Classification:** Categorizing articles into topics such as sports, politics, and technology.
- 🚫 **Toxicity Detection:** Identifying harmful or offensive text.
- 💬 **Intent Classification:** Identifying the purpose of a user's message.

### 🔄 How Text Classification Works

1. The user provides a sentence or document.
2. The tokenizer converts the text into token IDs.
3. The Transformer model processes the input.
4. The classification head produces scores for the available classes.
5. The model predicts the final label.

**Basic Workflow:**

```text
        Input Text
             |
             ▼
          Tokenizer
             |
             ▼
          Token IDs
             |
             ▼
      Transformer Model
             |
             ▼
     Classification Head
             |
             ▼
       Predicted Label
```

### 🤖 Hugging Face Example

Text classification can be performed using the `text-classification` pipeline.

```python
from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

text = "I really enjoyed this movie."

result = classifier(text)

print(result)
```

**Example Output:**

```text
[{'label': 'POSITIVE', 'score': 0.999}]
```

The exact confidence score may vary depending on the model.

## 🔤 2. Token Classification

Token Classification is an NLP task that assigns a label to each token in an input sequence.

Instead of predicting one label for the entire sentence, the model identifies the role or category of individual tokens.

**Example:**

```text
Input:
Lalit lives in India.

Output:
Lalit  → B-PER
lives  → O
in     → O
India  → B-LOC
```

Here:

- `B-PER` identifies the beginning of a person's name.
- `B-LOC` identifies the beginning of a location.
- `O` means the token does not belong to a named entity.

### 🎯 Common Applications

- 👤 **Named Entity Recognition (NER):** Identifying names of people, organizations, and locations.
- 🏷️ **Part-of-Speech Tagging:** Identifying nouns, verbs, adjectives, and other grammatical categories.
- 📍 **Entity Extraction:** Identifying specific types of information within text.
- 🔍 **Information Extraction:** Finding important details from unstructured text.

### 🔄 How Token Classification Works

1. The user provides a sentence.
2. The tokenizer converts the sentence into tokens and token IDs.
3. The Transformer model processes the input.
4. The token classification head produces label scores for each token.
5. The model assigns a predicted label to each token.

**Basic Workflow:**

```text
        Input Text
             |
             ▼
          Tokenizer
             |
             ▼
          Token IDs
             |
             ▼
      Transformer Model
             |
             ▼
     Token Classification Head
             |
             ▼
      Label for Each Token
```

### 🤖 Hugging Face Example

Token classification can be performed using the `token-classification` pipeline.

```python
from transformers import pipeline

ner = pipeline(
    "token-classification",
    model="dslim/bert-base-NER",
    aggregation_strategy="simple"
)

text = "Lalit lives in India."

result = ner(text)

print(result)
```

**Example Output:**

```text
[
    {
        'entity_group': 'PER',
        'score': 0.99,
        'word': 'Lalit'
    },
    {
        'entity_group': 'LOC',
        'score': 0.99,
        'word': 'India'
    }
]
```

The output identifies entities in the sentence. Exact predictions and confidence scores may vary.

## ⚖️ Text Classification vs Token Classification

| Feature | Text Classification | Token Classification |
|---|---|---|
| Classification level | Entire text | Individual tokens |
| Output | One or more text labels | A label for each token |
| Main purpose | Understand overall text category | Identify token-level information |
| Model head | Sequence classification head | Token classification head |
| Common tasks | Sentiment analysis, spam detection | NER, POS tagging |
| Example output | POSITIVE | B-PER, O, B-LOC |

## 🧠 Understanding the Difference with One Example

Consider this sentence:

```text
Lalit works at Google in India.
```

**Text Classification:**

The model predicts a category for the complete sentence.

```text
Output:
PROFESSIONAL_INFORMATION
```

**Token Classification:**

The model predicts labels for individual tokens.

```text
Lalit    → B-PER
works    → O
at       → O
Google   → B-ORG
in       → O
India    → B-LOC
```

The first task identifies what the entire sentence represents, while the second identifies important entities within it.

## 🔧 Important Transformer Model Classes

Hugging Face Transformers provides different model classes for these tasks.

| Model Class | Purpose |
|---|---|
| `AutoModelForSequenceClassification` | Text Classification |
| `AutoModelForTokenClassification` | Token Classification |

Both model types use a Transformer architecture, but their prediction heads are designed for different output requirements.

**Example:**

```python
from transformers import AutoModelForSequenceClassification
```

Used when the model needs to classify an entire sentence or document.

```python
from transformers import AutoModelForTokenClassification
```

Used when the model needs to classify individual tokens.

A base Transformer model does not automatically perform either task. It needs an appropriate task-specific head and suitable fine-tuning.

## ⚠️ Important Considerations

- Text Classification predicts labels for the complete input sequence.
- Token Classification predicts labels at the token level.
- A single sentence can contain multiple entities or token labels.
- Tokenizers may split a word into multiple subword tokens.
- Token-level predictions sometimes need to be combined to produce word-level results.
- Both tasks require suitable labeled training data when fine-tuning a model.

## 📌 Key Takeaways

- Text Classification assigns categories to complete sentences or documents.
- Token Classification assigns labels to individual tokens.
- Sentiment Analysis and Spam Detection are examples of Text Classification.
- Named Entity Recognition and Part-of-Speech Tagging are examples of Token Classification.
- `AutoModelForSequenceClassification` is used for text-level predictions.
- `AutoModelForTokenClassification` is used for token-level predictions.
- The correct model architecture depends on the type of output required.
