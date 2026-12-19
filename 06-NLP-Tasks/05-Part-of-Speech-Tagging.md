# 📝 Part-of-Speech (POS) Tagging

## 📌 Introduction

**Part-of-Speech (POS) Tagging** is an NLP task that identifies the grammatical category of each word in a sentence.

It assigns labels to words based on their role in a sentence.

Common grammatical categories include:

- 📌 Noun
- 🏃 Verb
- 🎨 Adjective
- ⚡ Adverb
- 🔗 Preposition
- 👤 Pronoun
- 🔄 Conjunction
- 💬 Interjection

### 🔍 Example

**Input Sentence:**

```text
The intelligent student studies regularly.
```

**POS Tagged Output:**

| Word | POS Tag | Category |
|---|---|---|
| The | DET | Determiner |
| intelligent | ADJ | Adjective |
| student | NOUN | Noun |
| studies | VERB | Verb |
| regularly | ADV | Adverb |

POS tagging helps computers understand the grammatical structure of sentences.

---

## 1️⃣ Common Parts of Speech

Each word performs a grammatical function in a sentence.

| Part of Speech | Description | Example |
|---|---|---|
| Noun | Names a person, place, thing, or idea | Student, India |
| Verb | Describes an action or state | Run, Study |
| Adjective | Describes a noun | Beautiful, Intelligent |
| Adverb | Modifies a verb, adjective, or another adverb | Quickly, Very |
| Pronoun | Replaces a noun | He, She, They |
| Preposition | Shows relationships between words | In, On, Under |
| Conjunction | Connects words or sentences | And, But, Because |
| Interjection | Expresses sudden emotion | Wow, Oh |
| Determiner | Introduces or specifies a noun | The, A, Some |

---

## 2️⃣ How POS Tagging Works

POS tagging analyzes a sentence and assigns a grammatical label to each token.

### ⚙️ Basic Workflow

```text
           Input Sentence
                  |
                  v
               Tokenizer
                  |
                  v
             Word Tokens
                  |
                  v
          Pretrained NLP Model
                  |
                  v
          Contextual Processing
                  |
                  v
             POS Prediction
                  |
                  v
             Tagged Words
```

### 🔹 Main Steps

1. **Input Text:** The model receives a sentence.
2. **Tokenization:** The sentence is divided into tokens.
3. **Model Processing:** The model analyzes the tokens using their context.
4. **POS Prediction:** A grammatical label is predicted for each word.
5. **Output:** The words and their corresponding POS tags are displayed.

---

## 3️⃣ Understanding POS Tags

POS tagging commonly uses standardized tag sets to represent grammatical categories.

One widely used tag set is **Universal POS Tags (UPOS)**.

### 📚 Universal POS Tags

| Tag | Meaning | Example |
|---|---|---|
| ADJ | Adjective | Beautiful |
| ADP | Adposition | In, On |
| ADV | Adverb | Quickly |
| AUX | Auxiliary Verb | Is, Have |
| CCONJ | Coordinating Conjunction | And, But |
| DET | Determiner | The, A |
| INTJ | Interjection | Wow |
| NOUN | Noun | Book, Student |
| NUM | Numeral | One, Two |
| PART | Particle | Not, To |
| PRON | Pronoun | He, They |
| PROPN | Proper Noun | India, Rahul |
| PUNCT | Punctuation | ., ! |
| SCONJ | Subordinating Conjunction | Because, Although |
| SYM | Symbol | $, % |
| VERB | Verb | Run, Study |
| X | Other | Unclassified token |

**Note:** Different POS models may use different tag sets. For example, some models use Universal POS tags, while others use the more detailed Penn Treebank tag set.

---

## 4️⃣ Context Matters in POS Tagging

The same word can have different grammatical roles depending on how it is used in a sentence.

### 🔍 Example 1: Book as a Noun

```text
I read a book.
```

| Word | POS |
|---|---|
| I | PRON |
| read | VERB |
| a | DET |
| book | NOUN |

### 🔍 Example 2: Book as a Verb

```text
I will book a ticket.
```

| Word | POS |
|---|---|
| I | PRON |
| will | AUX |
| book | VERB |
| a | DET |
| ticket | NOUN |

The word `book` is a noun in the first sentence but a verb in the second.

This is why POS tagging needs contextual understanding rather than simply assigning a fixed label to every word.

---

## 5️⃣ POS Tagging Using Hugging Face Transformers

Hugging Face Transformers provides pretrained models for POS tagging.

One example is:

`QCRI/bert-base-multilingual-cased-pos-english`

This is a BERT-based model fine-tuned for English POS tagging.

We can use the Transformers `pipeline()` function to perform POS tagging.

### 💻 Code

```python
from transformers import pipeline

# Load pretrained POS tagging model
pos_tagger = pipeline(
    "token-classification",
    model="QCRI/bert-base-multilingual-cased-pos-english",
    aggregation_strategy="simple"
)

# Input sentence
text = "The intelligent student studies regularly."

# Perform POS tagging
results = pos_tagger(text)

# Display POS tags
for word in results:
    print("Word:", word["word"])
    print("POS Tag:", word["entity_group"])
    print("Confidence:", round(word["score"], 4))
    print()
```

### 🔍 Explanation

**1. Load POS Tagging Pipeline**

```python
pos_tagger = pipeline(
    "token-classification",
    model="QCRI/bert-base-multilingual-cased-pos-english",
    aggregation_strategy="simple"
)
```

- `pipeline("token-classification")` creates a token classification pipeline.
- `model` specifies the pretrained POS tagging checkpoint.
- `aggregation_strategy="simple"` combines related subword predictions where appropriate.

**2. Provide Input Sentence**

```python
text = "The intelligent student studies regularly."
```

The sentence is passed to the pretrained model.

**3. Perform POS Tagging**

```python
results = pos_tagger(text)
```

The model predicts a grammatical category for each recognized token.

**4. Display Results**

```python
for word in results:
    print("Word:", word["word"])
    print("POS Tag:", word["entity_group"])
```

This displays each recognized word and its predicted POS category.

---

## 6️⃣ Understanding POS Tagging Output

The pipeline returns information about each predicted token or grouped word.

A typical result contains:

| Field | Description |
|---|---|
| `entity_group` | Predicted POS category |
| `score` | Model confidence score |
| `word` | Recognized word or token |
| `start` | Starting character position |
| `end` | Ending character position |

### 🔍 Example Output Structure

```python
[
    {
        "entity_group": "DET",
        "score": 0.99,
        "word": "The",
        "start": 0,
        "end": 3
    },
    {
        "entity_group": "ADJ",
        "score": 0.98,
        "word": "intelligent",
        "start": 4,
        "end": 14
    },
    {
        "entity_group": "NOUN",
        "score": 0.99,
        "word": "student",
        "start": 15,
        "end": 22
    }
]
```

**Note:** These values are illustrative. Actual labels and confidence scores depend on the checkpoint and input sentence.

---

## 7️⃣ POS Tagging vs Named Entity Recognition

Both POS tagging and Named Entity Recognition are token classification tasks, but they identify different types of information.

| Feature | POS Tagging | NER |
|---|---|---|
| Full Form | Part-of-Speech Tagging | Named Entity Recognition |
| Main Purpose | Identifies grammatical categories | Identifies named entities |
| Prediction | Grammatical label | Entity category |
| Example | NOUN, VERB, ADJ | PERSON, ORG, LOC |
| Input | Sentence or document | Sentence or document |
| Output | Word-level grammatical tags | Entity labels and boundaries |

### 🔍 Example

**Input:**

```text
Rahul works at Google.
```

**POS Tagging:**

| Word | POS Tag |
|---|---|
| Rahul | PROPN |
| works | VERB |
| at | ADP |
| Google | PROPN |

**NER:**

| Entity | Entity Type |
|---|---|
| Rahul | PERSON |
| Google | ORGANIZATION |

POS tagging identifies grammatical roles, while NER identifies meaningful real-world entities.

---

## 8️⃣ Applications of POS Tagging

POS tagging is useful in several NLP applications.

### 🎯 Common Applications

- 📖 **Grammar Analysis:** Identifies grammatical structures in sentences.
- 🌳 **Text Parsing:** Helps analyze sentence structure.
- 🔍 **Information Extraction:** Helps identify nouns, verbs, and other important words.
- 🌐 **Machine Translation:** Provides grammatical information for translation.
- ✍️ **Text Understanding:** Helps models analyze the roles of words.
- 📚 **Linguistic Analysis:** Supports language research and grammatical analysis.

---

## 9️⃣ Advantages and Limitations

### ✅ Advantages

- 🧠 Helps understand grammatical structure.
- 🔍 Identifies the role of each word.
- 📊 Supports other NLP tasks.
- 🔄 Uses surrounding context to distinguish word categories.
- 🤗 Pretrained Transformer models simplify implementation.

### ⚠️ Limitations

- 🧩 A word can have different grammatical roles depending on context.
- 🌍 POS tagging accuracy varies across languages.
- 📚 Domain-specific text can be difficult to classify.
- 🔤 Tokenization differences can affect word-level predictions.
- 🎯 Incorrect predictions can affect downstream NLP tasks.

---

## 🎯 Key Takeaways

- 📝 POS tagging identifies the grammatical category of each word.
- 📚 Common categories include nouns, verbs, adjectives, adverbs, and pronouns.
- 🧠 Context helps determine the correct grammatical role of a word.
- 🏷️ Universal POS Tags provide standardized grammatical labels.
- ⚙️ POS tagging is a token classification task.
- 🤗 Hugging Face provides pretrained POS tagging models through the token classification pipeline.
- 🔍 POS tagging identifies grammatical roles, whereas NER identifies named entities.
- 🚀 POS tagging is useful in grammar analysis, text parsing, machine translation, and language understanding.
