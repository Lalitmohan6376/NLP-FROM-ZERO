# 01 — Introduction to NLP Tasks

## 1. What Are NLP Tasks?

**Natural Language Processing (NLP) tasks** are specific operations that enable computers to process, analyze, understand, and generate human language.

Human language is unstructured data. NLP techniques help computers work with text and speech to perform useful operations.

For example, consider this sentence:

```text
I absolutely love this movie. The acting was amazing!
```

An NLP system can perform several tasks on this sentence:

- **Sentiment Analysis:** Identify whether the opinion is positive or negative.
- **Text Classification:** Assign the sentence to a category.
- **Named Entity Recognition:** Identify names, places, and organizations.
- **Text Summarization:** Generate a shorter version of the text.
- **Question Answering:** Answer questions based on the provided text.
- **Text Generation:** Generate new sentences.

Each operation represents a different NLP task.

---

## 2. Main Categories of NLP Tasks

NLP tasks can broadly be divided into three categories.

### A. Text Understanding

These tasks focus on analyzing existing text and extracting useful information.

Examples:

- Text Classification
- Sentiment Analysis
- Named Entity Recognition (NER)
- Part-of-Speech Tagging (POS)
- Intent Classification
- Semantic Similarity

### B. Text Transformation

These tasks take existing text and transform it into another form.

Examples:

- Machine Translation
- Text Summarization
- Text Simplification
- Paraphrasing
- Grammar Correction

### C. Text Generation

These tasks generate new text based on an input, instruction, or context.

Examples:

- Text Completion
- Question Answering
- Dialogue Generation
- Story Generation
- Content Generation

```text
                    NLP TASKS
                        |
          +-------------+-------------+
          |             |             |
     Understanding  Transformation  Generation
          |             |             |
      Sentiment      Translation    Text Completion
      Classification Summarization  Dialogue
      NER            Paraphrasing   Story Generation
      POS            Grammar Fix    Question Answering
      Intent
```

These categories are conceptual. Some NLP tasks can belong to more than one category depending on how they are implemented.

---

## 3. Important NLP Tasks

### 3.1 Text Classification

**Text Classification** is the process of assigning predefined categories or labels to a given text.

Example:

**Input:**

```text
The product quality is excellent.
```

**Output:**

```text
Category: Positive Review
```

Other examples:

| Input | Predicted Category |
|---|---|
| Win a free iPhone now! | Spam |
| Your order has been shipped. | Transaction |
| The movie was boring. | Negative Review |
| Python is easy to learn. | Education |

**Real-world applications:**
- Email spam detection
- News categorization
- Customer support ticket classification
- Topic detection
- Review categorization

### 3.2 Sentiment Analysis

**Sentiment Analysis** identifies the emotional tone or opinion expressed in a piece of text.

It commonly classifies text into positive, negative, or neutral sentiment.

Example:

| Input | Sentiment |
|---|---|
| I love this product. | Positive |
| This service is terrible. | Negative |
| The package arrived today. | Neutral |

**Real-world applications:**
- Product review analysis
- Customer feedback analysis
- Social media monitoring
- Brand reputation analysis
- Market research

**Important distinction:**

Text Classification is a broader task. Sentiment Analysis is one specific type of text classification when sentiment labels are used.

### 3.3 Named Entity Recognition (NER)

**Named Entity Recognition** identifies important entities in text and classifies them into predefined entity types.

Common entity types include:

- PERSON — Names of people
- LOCATION — Places and geographical locations
- ORGANIZATION — Companies and institutions
- DATE — Dates
- TIME — Time expressions
- MONEY — Monetary values

Example:

**Input:**

```text
Sundar Pichai works at Google in California.
```

**Output:**

| Entity | Type |
|---|---|
| Sundar Pichai | PERSON |
| Google | ORGANIZATION |
| California | LOCATION |

**Real-world applications:**
- Information extraction
- Document processing
- News analysis
- Search engines
- Resume and contract analysis

### 3.4 Part-of-Speech Tagging (POS)

**Part-of-Speech Tagging** identifies the grammatical role of each word in a sentence.

Common grammatical categories include:

| POS Tag | Meaning | Example |
|---|---|---|
| NOUN | Naming word | Apple |
| VERB | Action or state | Running |
| ADJ | Describes a noun | Beautiful |
| ADV | Modifies a verb, adjective, or adverb | Quickly |
| PRON | Pronoun | He |
| DET | Determiner | The |
| ADP | Adposition | In |

Example:

**Input:**

```text
The beautiful girl sings.
```

**Output:**

```text
The        → DET
beautiful  → ADJ
girl       → NOUN
sings      → VERB
```

**Real-world applications:**
- Grammar analysis
- Linguistic research
- Text processing
- Syntactic analysis
- Language learning applications

### 3.5 Machine Translation

**Machine Translation** automatically converts text from one language into another while attempting to preserve its meaning.

Example:

**Input (English):**

```text
How are you?
```

**Output (Hindi):**

```text
आप कैसे हैं?
```

Other examples:

- English → Hindi
- Hindi → English
- English → French
- Japanese → English

**Real-world applications:**
- Google Translate
- Multilingual communication
- Website translation
- International customer support
- Language accessibility

### 3.6 Text Summarization

**Text Summarization** generates a shorter version of a longer text while preserving its most important information.

There are two major approaches:

**1. Extractive Summarization**

Selects important sentences or phrases directly from the original text.

**2. Abstractive Summarization**

Generates new sentences that express the main ideas of the original text.

Example:

**Original Text:**

```text
Artificial Intelligence is transforming many industries.
It is being used in healthcare, education, transportation,
and finance. AI systems can automate repetitive tasks,
analyze large amounts of data, and support decision-making.
```

**Summarized Text:**

```text
AI is transforming industries by automating tasks,
analyzing data, and supporting decisions.
```

**Real-world applications:**
- News summarization
- Research paper summaries
- Meeting summaries
- Document summarization
- Report generation

### 3.7 Question Answering (QA)

**Question Answering** is the task of providing answers to questions expressed in natural language.

A system may answer using a given passage, a knowledge source, or information learned during training.

Example:

**Context:**

```text
The Eiffel Tower is located in Paris, France.
It was completed in 1889.
```

**Question:**

```text
Where is the Eiffel Tower located?
```

**Answer:**

```text
Paris, France.
```

Common approaches include:

- Extractive Question Answering
- Generative Question Answering
- Open-Domain Question Answering

**Real-world applications:**
- Customer support systems
- Educational applications
- Search systems
- Document-based question answering
- Virtual assistants

### 3.8 Text Generation

**Text Generation** is the process of automatically producing new text based on an input, prompt, or existing context.

Example:

**Input:**

```text
Artificial Intelligence is
```

**Generated Output:**

```text
Artificial Intelligence is changing the way people
work, communicate, and solve problems.
```

**Real-world applications:**
- Content generation
- Story writing
- Email drafting
- Code generation
- Conversational systems

Modern Large Language Models (LLMs) are widely used for text generation.

### 3.9 Semantic Similarity

**Semantic Similarity** measures how closely two pieces of text are related in meaning.

Two sentences can use different words but express similar ideas.

Example:

```text
Sentence 1: I want to purchase a new laptop.

Sentence 2: I am looking to buy a computer.
```

Although the words are different, the sentences have similar meanings.

A semantic similarity system estimates how closely related they are.

**Real-world applications:**
- Semantic search
- Duplicate question detection
- Recommendation systems
- Document matching
- Information retrieval

### 3.10 Intent Classification

**Intent Classification** identifies what a user wants to accomplish through a message.

Example:

| User Message | Predicted Intent |
|---|---|
| Book a flight to Delhi. | Book Flight |
| What is the weather today? | Weather Query |
| Cancel my order. | Cancel Order |
| I want to check my balance. | Check Balance |

**Real-world applications:**
- Virtual assistants
- Customer support systems
- Voice assistants
- Banking applications
- Automated service systems

---

## 4. Understanding Different NLP Tasks Through One Example

Consider the following sentence:

```text
Rahul bought a new smartphone from Samsung yesterday.
```

Different NLP tasks can process the same sentence in different ways.

| NLP Task | Result |
|---|---|
| Tokenization | Rahul, bought, a, new, smartphone, from, Samsung, yesterday |
| POS Tagging | Rahul (NOUN), bought (VERB), new (ADJ) |
| NER | Rahul (PERSON), Samsung (ORGANIZATION), yesterday (DATE) |
| Text Classification | Shopping / Purchase |
| Summarization | Rahul purchased a Samsung smartphone. |
| Translation | राहुल ने कल सैमसंग का नया स्मार्टफोन खरीदा। |
| Question Answering | What did Rahul buy? → A smartphone. |

The input remains the same, but each task produces a different result.

This is an important concept: **NLP tasks are defined by the operation a system performs, not simply by the text it receives.**

---

## 5. Traditional NLP vs Transformer-Based NLP

NLP tasks can be implemented using different techniques.

### Traditional NLP Approaches

Traditional NLP systems often use:

- Rule-based methods
- Statistical techniques
- TF-IDF
- Bag of Words
- Word embeddings
- Machine Learning algorithms
- Deep Learning models such as RNNs and LSTMs

Example:

```text
Text
  |
Text Preprocessing
  |
TF-IDF Features
  |
Machine Learning Model
  |
Predicted Category
```

### Transformer-Based Approaches

Modern NLP systems frequently use Transformer-based models such as BERT, RoBERTa, T5, and GPT-style models.

Example:

```text
Text
  |
Tokenizer
  |
Token IDs
  |
Transformer Model
  |
Task-Specific Output
```

Different Transformer architectures are suited to different tasks:

| Model | Common Uses |
|---|---|
| BERT | Classification, NER, extractive QA |
| RoBERTa | Text classification, language understanding |
| T5 | Translation, summarization, text-to-text tasks |
| GPT-style models | Text generation, dialogue, generative QA |

These are common uses, not strict limitations. Fine-tuning, prompting, and model architecture influence which tasks a model can perform.

---

## 6. NLP Tasks vs NLP Techniques

Do not confuse an NLP task with a technique used to perform it.

| NLP Task | Possible Techniques |
|---|---|
| Text Classification | TF-IDF, Logistic Regression, BERT |
| Sentiment Analysis | Naive Bayes, LSTM, BERT |
| NER | Rule-based methods, CRF, BERT |
| Machine Translation | Statistical MT, Seq2Seq, Transformers |
| Summarization | Extractive methods, T5, BART |
| Question Answering | Information retrieval, BERT, GPT |
| Text Generation | RNN, LSTM, GPT |
| Semantic Similarity | TF-IDF, Sentence Embeddings, Transformers |

**Task = What we want the system to do.**

**Technique = How we build the system to do it.**

For example:

- Sentiment Analysis is a task.
- Logistic Regression is a technique.
- BERT is a pretrained Transformer model that can be adapted for the task.

---

## 7. Important Concepts to Remember

1. NLP tasks define the operations performed on human language.
2. Text Classification assigns predefined labels to text.
3. Sentiment Analysis identifies opinions and emotional tone.
4. NER extracts entities such as people, organizations, and locations.
5. POS Tagging identifies grammatical roles.
6. Machine Translation converts text between languages.
7. Summarization produces shorter versions of longer text.
8. Question Answering generates or extracts answers to questions.
9. Text Generation produces new text.
10. Semantic Similarity compares the meanings of text.
11. Intent Classification identifies the purpose behind a user message.
12. The same text can be processed by multiple NLP tasks.
13. NLP tasks can be implemented using traditional ML, deep learning, or Transformer-based models.

---

## 8. Key Takeaways

| Concept | Meaning |
|---|---|
| NLP Task | An operation performed on human language |
| Text Understanding | Analyzing and extracting information from text |
| Text Transformation | Converting existing text into another form |
| Text Generation | Producing new text |
| Text Classification | Assigning categories to text |
| Sentiment Analysis | Identifying sentiment |
| NER | Extracting named entities |
| POS Tagging | Identifying grammatical roles |
| Machine Translation | Converting between languages |
| Summarization | Producing a shorter version of text |
| Question Answering | Answering natural-language questions |
| Semantic Similarity | Comparing meaning |
| Intent Classification | Identifying user intent |

**Final Mental Model:**

```text
                    HUMAN LANGUAGE
                           |
                           v
                      NLP SYSTEM
                           |
          +----------------+----------------+
          |                |                |
          v                v                v
     UNDERSTANDING    TRANSFORMATION    GENERATION
          |                |                |
      Classification   Translation      Text Completion
      Sentiment        Summarization    Dialogue
      NER              Paraphrasing     Story Generation
      POS              Grammar Fix      Question Answering
      Intent
          |                |                |
          +----------------+----------------+
                           |
                           v
                      NLP OUTPUT
```

NLP provides a collection of tasks for working with human language. Understanding these tasks helps us identify what problem we want to solve before selecting a model, algorithm, or technique.
