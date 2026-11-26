# 02 — Text Classification

## 1. What Is Text Classification?

**Text Classification** is an NLP task that assigns one or more predefined categories (labels) to a given piece of text.

In simple terms, a text classification system reads text and predicts which category it belongs to.

For example:

**Input:**

```text
I absolutely love this movie!
```

**Output:**

```text
Predicted Category: Positive Review
```

Another example:

| Input Text | Predicted Category |
|---|---|
| Win a free iPhone now! | Spam |
| Your order has been shipped. | Transaction |
| The movie was boring. | Negative Review |
| Python is easy to learn. | Education |
| The match was exciting. | Sports |

The system learns patterns from labeled examples and uses those patterns to classify new, unseen text.

---

## 2. How Text Classification Works

A typical text classification system follows these steps:

1. Collect text data.
2. Assign labels to the training examples.
3. Preprocess the text when necessary.
4. Convert text into a numerical representation.
5. Train a classification model.
6. Provide new text to the trained model.
7. Predict the category.

### Basic Workflow

```text
          TEXT DATASET
                |
                v
        Labeled Examples
                |
                v
        Text Preprocessing
                |
                v
       Text Representation
                |
                v
       Classification Model
                |
                v
         Model Training
                |
                v
         Trained Model
                |
                v
          New Text Input
                |
                v
        Predicted Category
```

The exact workflow depends on the model. For example, Transformer models can perform much of the text representation internally.

---

## 3. Types of Text Classification

Text classification can be divided into different types based on how labels are assigned.

### 3.1 Binary Classification

Binary Classification assigns one of two possible labels to a text.

Example: Spam Detection.

| Input Text | Predicted Label |
|---|---|
| Congratulations! You won a prize. | Spam |
| Your meeting starts at 10 AM. | Not Spam |
| Claim your free reward now! | Spam |
| Please send me the project report. | Not Spam |

```text
              INPUT TEXT
                  |
                  v
          CLASSIFICATION MODEL
                  |
             +----+----+
             |         |
             v         v
           SPAM     NOT SPAM
```

**Real-world applications:**
- Spam detection
- Positive vs Negative reviews
- Fraudulent vs legitimate messages
- Relevant vs irrelevant documents

### 3.2 Multi-Class Classification

Multi-Class Classification assigns exactly one label from more than two possible categories.

Example: News Classification.

| Input Text | Predicted Category |
|---|---|
| India won the cricket match. | Sports |
| The stock market reached a new high. | Business |
| Scientists discovered a new planet. | Science |
| The government announced a new policy. | Politics |

Possible categories:

```text
Sports
Business
Science
Politics
Technology
Entertainment
```

The model selects one category as its prediction.

**Real-world applications:**
- News categorization
- Customer support ticket routing
- Topic classification
- Product category prediction

### 3.3 Multi-Label Classification

Multi-Label Classification allows one text to belong to multiple categories simultaneously.

Example:

**Input:**

```text
The new smartphone has an excellent camera
and powerful gaming performance.
```

**Output:**

```text
Technology: Yes
Photography: Yes
Gaming: Yes
Finance: No
Sports: No
```

Unlike multi-class classification, multiple labels can be assigned to the same text.

**Real-world applications:**
- News tagging
- Document categorization
- Movie genre classification
- Social media content tagging
- Research paper classification

### Comparison

| Type | Number of Labels Assigned | Example |
|---|---|---|
| Binary | One of two labels | Spam / Not Spam |
| Multi-Class | Exactly one among multiple labels | Sports / Business / Politics |
| Multi-Label | One or more labels | Technology + Gaming + Photography |

**Important:** Multi-class and multi-label classification are not the same. In multi-class classification, only one category is selected. In multi-label classification, several categories may be selected.

---

## 4. Real-World Applications

Text classification is widely used in applications that process large amounts of text.

### A. Email Spam Detection

Classifies incoming emails into:

- Spam
- Not Spam

### B. Sentiment Classification

Classifies opinions into:

- Positive
- Negative
- Neutral

Sentiment Analysis is a common application of text classification.

### C. News Classification

Automatically categorizes news articles into:

- Sports
- Politics
- Business
- Technology
- Entertainment

### D. Customer Support Routing

Classifies customer messages based on their purpose.

| Customer Message | Category |
|---|---|
| I cannot log in to my account. | Technical Support |
| I want to cancel my subscription. | Cancellation |
| My payment was deducted twice. | Billing |
| When will my order arrive? | Delivery |

### E. Intent Classification

Identifies what a user wants to do.

Example:

```text
User: Book a flight to Jaipur.

Predicted Intent: Flight Booking
```

### F. Document Classification

Automatically categorizes documents based on their content.

Examples:

- Legal Documents
- Financial Reports
- Research Papers
- Medical Documents
- Business Reports

---

## 5. Text Classification Using Traditional Machine Learning

Traditional machine learning models cannot directly understand raw text. Text must first be converted into numerical features.

Common text representation techniques include:

- Bag of Words (BoW)
- TF-IDF
- Word Embeddings

Common classification algorithms include:

- Naive Bayes
- Logistic Regression
- Support Vector Machine (SVM)
- Decision Trees
- Random Forest

### Traditional ML Workflow

```text
          RAW TEXT
              |
              v
       Text Preprocessing
              |
              v
       Text Vectorization
              |
              v
       Numerical Features
              |
              v
      Machine Learning Model
              |
              v
        Predicted Label
```

### Example

Suppose we want to classify movie reviews.

**Training Data:**

| Review | Label |
|---|---|
| This movie is amazing. | Positive |
| I really enjoyed the film. | Positive |
| This movie is terrible. | Negative |
| The film was boring. | Negative |

The model learns patterns associated with each category.

**New Input:**

```text
The movie was amazing and enjoyable.
```

**Prediction:**

```text
Positive
```

The model does not simply memorize the examples. It learns statistical patterns that can help classify new text.

---

## 6. Text Classification Using Transformer Models

Modern NLP systems frequently use pretrained Transformer models for text classification.

Examples include:

- BERT
- RoBERTa
- DistilBERT
- DeBERTa

A pretrained model has already learned language representations from large-scale training data. It can then be adapted to a classification task.

### Transformer Classification Workflow

```text
              INPUT TEXT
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
          Contextual Representation
                   |
                   v
          Classification Head
                   |
                   v
              Logits
                   |
                   v
        Predicted Class / Labels
```

### Example

**Input:**

```text
The customer service was excellent.
```

**Model Output:**

```text
Positive: 0.94
Negative: 0.03
Neutral:  0.03
```

These are illustrative probabilities.

The predicted category is:

```text
Positive
```

### What Is a Classification Head?

A **Classification Head** is a task-specific neural network layer or small group of layers attached to a pretrained model.

Its job is to convert the model's learned representation into scores for the target categories.

For example, if there are three categories:

```text
Positive
Negative
Neutral
```

The classification head produces three logits.

A softmax function can convert these logits into a probability distribution for a single-label multi-class task.

For multi-label classification, a sigmoid function is commonly applied independently to each label instead.

---

## 7. Important Components of a Classification Dataset

A labeled text classification dataset generally contains two important components.

### A. Text

The actual sentence, message, review, or document.

### B. Label

The correct category associated with that text.

Example:

| Text | Label |
|---|---|
| I love this product. | Positive |
| The product is disappointing. | Negative |
| The delivery arrived today. | Neutral |
| This product is amazing. | Positive |

In machine learning terminology:

- **X:** Input text or text features.
- **y:** Target labels.

```text
X = Input Text

y = Target Labels
```

The model learns a relationship between X and y during training.

### Dataset Splitting

A dataset is commonly divided into three parts:

| Dataset | Purpose |
|---|---|
| Training Set | Used to learn model parameters |
| Validation Set | Used to evaluate and tune the model during development |
| Test Set | Used for final evaluation on held-out data |

For example:

```text
             TOTAL DATASET
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Training Validation  Test
         70%       15%      15%
```

These percentages are only an example. The appropriate split depends on dataset size, class distribution, and the evaluation setup.

---

## 8. How Is Text Classification Evaluated?

A classification model must be evaluated to understand how accurately it predicts categories.

Common evaluation metrics include:

### 8.1 Accuracy

Accuracy measures the proportion of all predictions that are correct.

\[
Accuracy = \frac{Correct\ Predictions}{Total\ Predictions}
\]

Example:

- Total predictions: 100
- Correct predictions: 90

\[
Accuracy = \frac{90}{100}=0.90=90\%
\]

### 8.2 Precision

Precision measures how many examples predicted as a particular class actually belong to that class.

\[
Precision = \frac{TP}{TP+FP}
\]

Where:

- TP = True Positives
- FP = False Positives

### 8.3 Recall

Recall measures how many actual examples of a class the model correctly identifies.

\[
Recall = \frac{TP}{TP+FN}
\]

Where:

- TP = True Positives
- FN = False Negatives

### 8.4 F1-Score

F1-Score combines Precision and Recall using their harmonic mean.

\[
F1 = 2 \times \frac{Precision \times Recall}{Precision + Recall}
\]

### Evaluation Metrics Comparison

| Metric | What It Measures |
|---|---|
| Accuracy | Overall proportion of correct predictions |
| Precision | Correctness of positive predictions |
| Recall | Ability to identify actual positive examples |
| F1-Score | Balance between Precision and Recall |

**Important:** Accuracy alone can be misleading when classes are imbalanced. Precision, Recall, F1-Score, and a confusion matrix provide additional information.

For multi-class classification, these metrics can be calculated per class and combined using macro, micro, or weighted averaging.

---

## 9. Common Challenges in Text Classification

### A. Ambiguous Language

The same sentence can have different meanings depending on context.

Example:

```text
That movie was sick!
```

The word "sick" could express something negative or be used as slang for something impressive.

### B. Class Imbalance

Some categories may contain significantly more examples than others.

Example:

```text
Positive Reviews: 9000
Negative Reviews: 1000
```

A model may become biased toward the majority class.

### C. Sarcasm

Example:

```text
Wonderful! Another two hours of waiting.
```

The literal words appear positive, but the actual sentiment is negative.

### D. Domain Differences

A model trained on movie reviews may not perform equally well on financial news or medical documents.

### E. Limited Training Data

A model may struggle to learn reliable patterns when there are too few representative labeled examples.

### F. Vocabulary and Language Variations

Slang, spelling mistakes, abbreviations, multilingual text, and domain-specific terminology can make classification difficult.

---

## 10. Text Classification vs Sentiment Analysis

These two concepts are related but not identical.

| Text Classification | Sentiment Analysis |
|---|---|
| Broad NLP task | Specific application of text classification |
| Assigns categories to text | Identifies sentiment or opinion |
| Can classify any topic or category | Usually classifies positive, negative, or neutral sentiment |
| Example: Sports, Politics, Business | Example: Positive, Negative, Neutral |

**Example:**

```text
Input: The new phone has an excellent camera.
```

Text Classification:

```text
Category: Technology
```

Sentiment Analysis:

```text
Sentiment: Positive
```

The same input can be used for both tasks, but the prediction objective is different.

---

## 11. Important Concepts to Remember

1. Text Classification assigns predefined labels to text.
2. It is a supervised learning task when trained using labeled examples.
3. Binary Classification has two possible classes.
4. Multi-Class Classification selects one class from multiple categories.
5. Multi-Label Classification can assign multiple categories to one text.
6. Raw text must be represented numerically for traditional ML models.
7. TF-IDF and Bag of Words are common traditional text representation techniques.
8. BERT and RoBERTa are examples of pretrained Transformer models used for classification.
9. A classification head produces scores for target categories.
10. Accuracy, Precision, Recall, and F1-Score are common evaluation metrics.
11. Sentiment Analysis is one application of text classification.
12. Dataset quality, class balance, and domain differences affect model performance.

---

## 12. Key Takeaways

| Concept | Meaning |
|---|---|
| Text Classification | Assigning categories to text |
| Binary Classification | Choosing between two classes |
| Multi-Class Classification | Choosing one class from multiple classes |
| Multi-Label Classification | Assigning multiple possible labels |
| Training Data | Labeled examples used for learning |
| Text Vectorization | Converting text into numerical features |
| Classification Model | Model that predicts categories |
| Classification Head | Produces scores for target categories |
| Accuracy | Overall prediction correctness |
| Precision | Correctness of positive predictions |
| Recall | Coverage of actual positive examples |
| F1-Score | Balance between precision and recall |

**Final Mental Model:**

```text
              TEXT INPUT
                  |
                  v
          TEXT CLASSIFICATION
                  |
                  v
          NUMERICAL REPRESENTATION
                  |
                  v
          CLASSIFICATION MODEL
                  |
                  v
          PREDICTED CATEGORY
                  |
          +-------+-------+
          |       |       |
          v       v       v
        SPAM    SPORTS  POSITIVE
```

Text Classification is one of the fundamental NLP tasks. It allows computers to automatically organize and categorize large amounts of text, making it useful in email filtering, customer support, news categorization, sentiment analysis, and many other applications.
