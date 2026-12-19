# ❓ Question Answering (QA)

## 📌 Introduction

**Question Answering (QA)** is an NLP task that allows computers to understand questions and generate or identify relevant answers.

Instead of simply classifying text, a Question Answering system attempts to provide an answer to a specific question.

### 🔍 Example

**Context:**

```text
BERT is a pretrained language model developed by Google.
It was introduced in 2018 and is based on the Transformer Encoder architecture.
```

**Question:**

```text
Who developed BERT?
```

**Answer:**

```text
Google
```

A Question Answering system uses the provided context to identify the relevant answer.

---

## 1️⃣ Types of Question Answering

Question Answering systems can be divided into different types depending on how they produce answers.

### 🔹 1. Extractive Question Answering

Extractive Question Answering identifies an answer directly from the given context.

The model selects a relevant portion of the input text as its answer.

**Example:**

```text
Context:
Python was created by Guido van Rossum in 1991.

Question:
Who created Python?

Answer:
Guido van Rossum
```

The answer already exists in the context.

**Common Model:** BERT-based Question Answering models.

### 🔹 2. Generative Question Answering

Generative Question Answering generates an answer using information from the input context.

Unlike extractive QA, the answer does not need to be an exact text span from the context.

**Example:**

```text
Context:
Python is a programming language.
It is widely used in machine learning and data science.

Question:
Why is Python popular?

Answer:
Python is popular because it is widely used
for machine learning and data science.
```

The model generates a natural-language response based on the provided information.

**Common Models:** T5, BART, and other text-generation models.

### 🔹 Comparison

| Feature | Extractive QA | Generative QA |
|---|---|---|
| Main Purpose | Extracts an answer | Generates an answer |
| Answer Source | Given context | Given context or other supplied information |
| Output | Text span | Generated text |
| Common Architecture | Encoder-only | Usually encoder-decoder or decoder-only |
| Example Models | BERT | T5, BART |

---

## 2️⃣ How Question Answering Works

A basic Question Answering system receives a question and a context, processes both, and produces an answer.

### ⚙️ Basic Workflow

```text
          Context
             |
             |
          Question
             |
             v
          Tokenizer
             |
             v
       Model Inputs
             |
             v
      Pretrained Model
             |
             v
       Answer Prediction
             |
             v
         Final Answer
```

### 🔹 Main Steps

1. **Context:** Provide the information from which the answer should be obtained.
2. **Question:** Provide the question related to the context.
3. **Tokenization:** Convert the question and context into model inputs.
4. **Model Processing:** The pretrained model analyzes the relationship between them.
5. **Answer Prediction:** The model identifies or generates the answer.
6. **Output:** Display the predicted answer.

---

## 3️⃣ Extractive Question Answering Architecture

Extractive QA models commonly use a pretrained Transformer encoder with a Question Answering head.

The model predicts two positions in the input sequence:

- **Start Position:** Indicates where the answer begins.
- **End Position:** Indicates where the answer ends.

### 🏗️ Architecture Flow

```text
         Context + Question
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
        Question Answering Head
              /       \
             v         v
       Start Scores  End Scores
             \         /
              v       v
          Answer Span
                 |
                 v
           Final Answer
```

### 🔍 Example

**Context:**

```text
The capital of India is New Delhi.
```

**Question:**

```text
What is the capital of India?
```

The model predicts:

```text
Start Position: New

End Position: Delhi

Answer: New Delhi
```

The answer is extracted from the original context using the predicted start and end positions.

---

## 4️⃣ Question Answering Using Hugging Face Transformers

Hugging Face provides pretrained Question Answering models through the `pipeline()` function.

For extractive Question Answering, we can use a BERT-based checkpoint such as:

`deepset/bert-base-cased-squad2`

This model is fine-tuned on the SQuAD 2.0 dataset and can also predict when an answer is not available in the context.

### 💻 Code

```python
from transformers import pipeline

# Load pretrained Question Answering model
qa = pipeline(
    "question-answering",
    model="deepset/bert-base-cased-squad2"
)

# Context
context = """
BERT is a pretrained language model developed by Google.
It was introduced in 2018 and uses the Transformer Encoder architecture.
"""

# Question
question = "Who developed BERT?"

# Perform Question Answering
result = qa(
    question=question,
    context=context
)

# Display answer
print("Question:", question)
print("Answer:", result["answer"])
print("Confidence:", round(result["score"], 4))
```

### 🔍 Explanation

**1. Load QA Pipeline**

```python
qa = pipeline(
    "question-answering",
    model="deepset/bert-base-cased-squad2"
)
```

- `pipeline("question-answering")` creates a Question Answering pipeline.
- `model` specifies the pretrained QA checkpoint.
- The checkpoint contains a Transformer model fine-tuned for extractive Question Answering.

**2. Provide Context**

```python
context = """
BERT is a pretrained language model developed by Google.
It was introduced in 2018 and uses the Transformer Encoder architecture.
"""
```

The context contains the information needed to answer the question.

**3. Provide Question**

```python
question = "Who developed BERT?"
```

The question specifies what information the model needs to find.

**4. Perform Question Answering**

```python
result = qa(
    question=question,
    context=context
)
```

The model processes both inputs and predicts an answer span.

**5. Display the Result**

```python
print(result["answer"])
```

The predicted answer is extracted from the context.

---

## 5️⃣ Understanding Question Answering Output

The Question Answering pipeline returns several fields.

| Field | Description |
|---|---|
| `score` | Model confidence score for the predicted answer |
| `start` | Starting character position of the answer |
| `end` | Ending character position of the answer |
| `answer` | Extracted answer text |

### 🔍 Example Output Structure

```python
{
    "score": 0.98,
    "start": 41,
    "end": 47,
    "answer": "Google"
}
```

**Note:** These values are illustrative. Actual predictions and confidence scores depend on the model and input.

---

## 6️⃣ Handling Questions Without an Answer

Not every question can be answered using the supplied context.

Some Question Answering models are trained to recognize when the answer is missing.

### 🔍 Example

**Context:**

```text
BERT is a pretrained language model developed by Google.
```

**Question:**

```text
Who created Python?
```

The context does not contain information about Python's creator.

A model fine-tuned on SQuAD 2.0 can learn to predict that no answer is available.

**Important:** A model's confidence score is not a guarantee that its answer is correct. Predictions should be checked against the context when accuracy matters.

---

## 7️⃣ Generative Question Answering Using Transformers

Generative Question Answering produces answers in natural language rather than extracting an exact text span.

We can use a pretrained text-to-text model such as T5.

### 💻 Code

```python
from transformers import pipeline

# Load pretrained text-to-text model
qa = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

# Context
context = """
Python is a programming language.
It is widely used in machine learning and data science.
"""

# Question
question = "Why is Python widely used?"

# Prepare input
text = f"""
Answer the question using the context.

Context: {context}

Question: {question}
"""

# Generate answer
result = qa(
    text,
    max_new_tokens=50
)

# Display answer
print(result[0]["generated_text"])
```

### 🔍 Explanation

- `text2text-generation` creates a text-to-text generation pipeline.
- `google/flan-t5-base` loads a pretrained instruction-tuned T5 checkpoint.
- The context and question are combined into one input.
- `max_new_tokens=50` limits the generated answer length.
- The model generates a natural-language response.

**Important:** Generative models can produce information that is not supported by the supplied context. Always verify answers when factual accuracy is important.

---

## 8️⃣ Applications of Question Answering

Question Answering is used in many real-world NLP applications.

### 🎯 Common Applications

- 💬 **Chatbots:** Answer questions asked by users.
- 📚 **Education:** Answer questions using study materials.
- 📄 **Document Understanding:** Extract information from documents.
- 🏥 **Healthcare:** Help retrieve information from medical documents.
- 🏢 **Customer Support:** Answer frequently asked questions.
- 🔎 **Information Retrieval:** Find relevant information from text collections.

---

## 9️⃣ Advantages and Limitations

### ✅ Advantages

- ❓ Provides direct answers to natural-language questions.
- 📄 Extracts useful information from long text.
- ⚡ Reduces manual searching through documents.
- 🤗 Pretrained models simplify implementation.
- 🔄 Supports both extractive and generative approaches.

### ⚠️ Limitations

- 🧩 Answers depend on the quality and relevance of the context.
- 📏 Long contexts may exceed the model's input length.
- 🎯 Extractive models cannot normally generate answers outside the supplied text.
- ⚠️ Generative models may produce incorrect or unsupported information.
- 🌍 Performance can vary across languages and domains.

---

## 🔟 Key Takeaways

- ❓ Question Answering allows computers to answer natural-language questions.
- 📄 Extractive QA selects answers directly from a given context.
- ✍️ Generative QA creates answers in natural language.
- 🧠 Extractive QA commonly uses a Transformer encoder with a Question Answering head.
- 🎯 Extractive models predict the start and end positions of an answer.
- 🤗 Hugging Face provides `pipeline("question-answering")` for extractive QA.
- 🔄 Text-to-text models such as T5 can be used for generative QA.
- 🚀 Question Answering is useful in chatbots, document processing, education, and information retrieval.
