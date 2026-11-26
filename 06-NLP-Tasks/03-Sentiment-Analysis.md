# 03 — Sentiment Analysis

## 1. What Is Sentiment Analysis?

**Sentiment Analysis** is an NLP task that identifies the opinion, emotion, or attitude expressed in a piece of text.

It helps computers determine whether a person expresses a positive, negative, or neutral opinion.

In simple terms, Sentiment Analysis tries to answer:

**What feeling or opinion does this text express?**

For example:

**Input:**

```text
I absolutely love this smartphone. Its camera is amazing!
```

**Output:**

```text
Sentiment: Positive
```

Another example:

| Input Text | Predicted Sentiment |
|---|---|
| This product is excellent. | Positive |
| The service was terrible. | Negative |
| The package arrived yesterday. | Neutral |
| I am very disappointed. | Negative |
| Everything was perfect. | Positive |

Sentiment Analysis is commonly used to understand customer opinions, product reviews, social media posts, and feedback.

---

## 2. Why Is Sentiment Analysis Important?

Organizations receive large amounts of text from customers every day.

Manually reading and analyzing every message is time-consuming.

Sentiment Analysis helps automatically identify opinions and understand customer feedback at scale.

For example, an online shopping company may receive thousands of product reviews.

A sentiment analysis system can categorize them into positive, negative, and neutral opinions.

**Example:**

```text
              CUSTOMER REVIEWS
                     |
                     v
              SENTIMENT MODEL
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Positive   Negative   Neutral
          |          |          |
          v          v          v
       7500        1800        700
```

These numbers are illustrative.

**Benefits:**

- Understand customer satisfaction.
- Identify product problems.
- Monitor brand reputation.
- Analyze social media opinions.
- Evaluate customer feedback.
- Support business decisions.

---

## 3. Types of Sentiment Analysis

Sentiment Analysis can be performed at different levels of detail.

### 3.1 Binary Sentiment Analysis

Binary Sentiment Analysis classifies text into two sentiment categories.

Common categories:

- Positive
- Negative

Example:

| Input | Sentiment |
|---|---|
| I love this product. | Positive |
| This product is useless. | Negative |
| Amazing customer service! | Positive |
| I regret buying this. | Negative |

**Use cases:**

- Basic product review analysis
- Positive vs negative feedback
- Customer satisfaction classification

### 3.2 Three-Class Sentiment Analysis

This approach uses three common sentiment categories:

- Positive
- Negative
- Neutral

Example:

| Input | Sentiment |
|---|---|
| The movie was fantastic. | Positive |
| The movie was disappointing. | Negative |
| The movie started at 7 PM. | Neutral |

Neutral text generally expresses no clear positive or negative opinion.

### 3.3 Fine-Grained Sentiment Analysis

Fine-Grained Sentiment Analysis identifies more detailed sentiment levels.

One common classification uses five categories:

| Sentiment | Meaning |
|---|---|
| Very Positive | Extremely favorable opinion |
| Positive | Favorable opinion |
| Neutral | Neither clearly positive nor negative |
| Negative | Unfavorable opinion |
| Very Negative | Extremely unfavorable opinion |

Example:

```text
"This is the best phone I have ever used."
→ Very Positive

"The phone is good."
→ Positive

"The phone arrived yesterday."
→ Neutral

"The battery life is disappointing."
→ Negative

"This is the worst phone I have ever purchased."
→ Very Negative
```

The exact number and names of sentiment categories depend on the application and dataset.

### 3.4 Aspect-Based Sentiment Analysis (ABSA)

Aspect-Based Sentiment Analysis identifies opinions about specific features or aspects of a product, service, or experience.

A single review may contain positive and negative opinions about different aspects.

Example:

```text
The camera is excellent, but the battery life is terrible.
```

An ordinary sentiment classifier might predict an overall mixed or neutral sentiment.

Aspect-Based Sentiment Analysis provides more detailed information:

| Aspect | Sentiment |
|---|---|
| Camera | Positive |
| Battery Life | Negative |

**Real-world applications:**

- Product feature analysis
- Restaurant reviews
- Hotel feedback
- Customer experience analysis
- Product improvement

### Comparison

| Type | Main Purpose |
|---|---|
| Binary | Positive vs Negative |
| Three-Class | Positive, Negative, Neutral |
| Fine-Grained | More detailed sentiment levels |
| Aspect-Based | Sentiment toward individual aspects |

---

## 4. How Sentiment Analysis Works

A sentiment analysis system processes text and predicts its sentiment.

A general workflow looks like this:

```text
              INPUT TEXT
                   |
                   v
            Text Preprocessing
                   |
                   v
           Text Representation
                   |
                   v
           Sentiment Classifier
                   |
                   v
           Sentiment Prediction
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Positive Negative Neutral
```

Let's understand the major steps.

### Step 1: Collect Text Data

First, collect text that expresses opinions.

Examples:

- Product reviews
- Customer feedback
- Social media comments
- Restaurant reviews
- Movie reviews

Example dataset:

| Review | Sentiment |
|---|---|
| I love this phone. | Positive |
| The camera is terrible. | Negative |
| The delivery arrived today. | Neutral |
| Excellent performance. | Positive |

### Step 2: Text Preprocessing

Raw text may contain unnecessary spaces, inconsistent formatting, URLs, or other elements.

Preprocessing can help prepare the text.

Common operations include:

- Lowercasing
- Removing unnecessary whitespace
- Handling URLs and special characters
- Tokenization
- Handling emojis and punctuation
- Normalization

Example:

**Original Text:**

```text
"THIS PHONE IS AMAZING!!! 😊"
```

**Possible Processed Text:**

```text
"this phone is amazing"
```

Preprocessing is task-dependent. Removing punctuation, emojis, or negation words can destroy useful sentiment information.

For example:

```text
I do NOT like this product.
```

Removing the word `NOT` would change the meaning.

Transformer tokenizers generally handle many text-formatting details internally, so traditional preprocessing is not always necessary.

### Step 3: Text Representation

Machine learning models need numerical input.

Traditional NLP systems convert text into numerical features using techniques such as:

- Bag of Words
- TF-IDF
- Word Embeddings

Transformer-based systems use tokenizers to convert text into token IDs and then generate contextual representations internally.

Example:

```text
Input Text
    |
    v
Tokenization
    |
    v
Token IDs
    |
    v
Numerical Representations
```

### Step 4: Model Prediction

The numerical representation is passed to a trained sentiment classification model.

The model produces scores for sentiment categories.

Example:

```text
Positive: 0.92
Negative: 0.03
Neutral:  0.05
```

These are illustrative probabilities.

The predicted sentiment is:

```text
Positive
```

### Step 5: Output

The system returns the predicted sentiment, and an application may use it for further analysis.

---

## 5. Traditional Approaches to Sentiment Analysis

Before modern Transformer models became widely used, sentiment analysis was commonly performed using rule-based methods and traditional machine learning.

### 5.1 Rule-Based Sentiment Analysis

Rule-based systems use predefined words, dictionaries, and linguistic rules to estimate sentiment.

For example:

```text
Positive Words:
good, excellent, amazing, wonderful, beautiful

Negative Words:
bad, terrible, poor, disappointing, awful
```

A simple rule-based system may count positive and negative words.

Example:

```text
"This phone is amazing and excellent."
```

Positive words: 2

Negative words: 0

Predicted Sentiment: Positive

**Limitations:**

- Struggles with sarcasm.
- May misunderstand context.
- Cannot reliably interpret complex sentences.
- Depends heavily on predefined dictionaries and rules.

### 5.2 Machine Learning-Based Sentiment Analysis

Traditional machine learning models learn sentiment patterns from labeled examples.

Common algorithms include:

- Naive Bayes
- Logistic Regression
- Support Vector Machine (SVM)
- Decision Trees

Common text representation techniques include:

- Bag of Words
- TF-IDF

**Workflow:**

```text
             Labeled Reviews
                    |
                    v
             Text Preprocessing
                    |
                    v
              TF-IDF
                    |
                    v
          Machine Learning Model
                    |
                    v
             Trained Classifier
                    |
                    v
               New Review
                    |
                    v
          Positive / Negative
```

Example:

| Review | Label |
|---|---|
| This movie is amazing. | Positive |
| I love this film. | Positive |
| This movie is boring. | Negative |
| The film is terrible. | Negative |

The model learns statistical relationships between the text features and sentiment labels.

---

## 6. Sentiment Analysis Using Transformer Models

Modern sentiment analysis systems frequently use pretrained Transformer models.

Examples include:

- BERT
- RoBERTa
- DistilBERT
- DeBERTa

These models learn contextual relationships between words and can be adapted to sentiment classification.

### Transformer-Based Workflow

```text
                INPUT REVIEW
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
             Sentiment Prediction
```

### What Does Context Mean Here?

Consider these two sentences:

```text
Sentence 1:
The camera is good, but the battery is bad.

Sentence 2:
The camera is bad, but the battery is good.
```

Both sentences contain the same positive and negative words.

However, the sentiment associated with each product aspect is different.

Contextual representations help Transformer models capture relationships between words and their surrounding text.

This is one reason Transformer-based approaches can perform better than simple word-counting methods on many sentiment tasks.

However, performance depends on the model, training data, and task.

---

## 7. What Is a Sentiment Classification Head?

A **Classification Head** is a task-specific component attached to a model to produce classification scores.

For example, suppose a model has three sentiment categories:

```text
Positive
Negative
Neutral
```

The classification head produces three logits.

A softmax function can convert these logits into probabilities:

\[
P(y_i)=\frac{e^{z_i}}{\sum_j e^{z_j}}
\]

Where:

- \(z_i\) = Logit for a sentiment category.
- \(P(y_i)\) = Predicted probability for that category.
- \(e\) = Exponential function.

Example:

| Category | Probability |
|---|---:|
| Positive | 0.85 |
| Negative | 0.10 |
| Neutral | 0.05 |

The probabilities sum to 1.

The model predicts:

```text
Positive
```

The classification head is usually trained or fine-tuned using labeled sentiment data.

**Important:** A high predicted probability does not guarantee that the prediction is correct or that the model is well calibrated.

---

## 8. Aspect-Based Sentiment Analysis in Detail

Ordinary sentiment classification usually predicts an overall sentiment for a complete text.

Aspect-Based Sentiment Analysis goes further by identifying sentiment toward individual aspects.

Consider this review:

```text
The hotel location is excellent.
The rooms are clean, but the food is expensive.
The staff is very helpful.
```

An overall sentiment classifier might label the review as Positive.

However, aspect-based analysis provides more detailed results:

| Aspect | Sentiment |
|---|---|
| Location | Positive |
| Rooms | Positive |
| Food Price | Negative |
| Staff | Positive |

### Main Components of ABSA

**1. Aspect Extraction**

Identifies the feature being discussed.

Example:

```text
The battery life is poor.
```

Extracted Aspect:

```text
Battery Life
```

**2. Aspect Sentiment Classification**

Identifies the sentiment associated with that aspect.

```text
Aspect: Battery Life
Sentiment: Negative
```

**3. Aspect-Sentiment Pairing**

Connects each identified aspect with its corresponding sentiment.

```text
Camera      → Positive
Battery     → Negative
Performance → Positive
```

ABSA is useful when an organization needs to understand exactly which features customers like or dislike.

---

## 9. Sentiment Analysis Evaluation Metrics

A sentiment model must be evaluated to understand how well it classifies opinions.

Common metrics include:

### 9.1 Accuracy

Measures the percentage of correct predictions.

\[
Accuracy=\frac{Correct\ Predictions}{Total\ Predictions}
\]

Example:

- Total reviews: 100
- Correct predictions: 90

\[
Accuracy=\frac{90}{100}=90\%
\]

### 9.2 Precision

Measures how many reviews predicted as a particular sentiment actually belong to that sentiment.

\[
Precision=\frac{TP}{TP+FP}
\]

### 9.3 Recall

Measures how many actual examples of a sentiment the model correctly identifies.

\[
Recall=\frac{TP}{TP+FN}
\]

### 9.4 F1-Score

Combines precision and recall.

\[
F1=2\times\frac{Precision\times Recall}{Precision+Recall}
\]

### 9.5 Confusion Matrix

A confusion matrix shows correct and incorrect predictions for each sentiment category.

Example:

| Actual / Predicted | Positive | Negative | Neutral |
|---|---:|---:|---:|
| Positive | 45 | 2 | 3 |
| Negative | 4 | 40 | 6 |
| Neutral | 3 | 5 | 42 |

The diagonal values represent correct predictions.

The other values represent misclassifications.

**Important:** Sentiment datasets can be imbalanced. Accuracy alone may hide poor performance on less frequent sentiment categories.

---

## 10. Challenges in Sentiment Analysis

Sentiment Analysis is more difficult than simply identifying positive and negative words.

### A. Sarcasm

Example:

```text
Wonderful! My internet stopped working again.
```

The word "Wonderful" is positive, but the overall meaning is negative.

### B. Negation

Example:

```text
I do not like this product.
```

The word "like" is positive, but the negation changes the meaning.

### C. Mixed Sentiment

Example:

```text
The camera is excellent, but the battery life is disappointing.
```

The review contains both positive and negative opinions.

### D. Context Dependency

Example:

```text
The plot was unpredictable.
```

Depending on the context, this could be positive or negative.

### E. Domain Dependency

Words can express different sentiments in different domains.

For example:

```text
"The movie has a dark atmosphere."
```

This may be a positive artistic observation or a negative opinion.

### F. Slang and Informal Language

Example:

```text
This phone is sick!
```

The word "sick" may express a positive opinion in informal language.

### G. Emojis and Emoticons

Example:

```text
The service was amazing 😍
```

Emojis can carry important sentiment information.

Ignoring them may remove useful signals.

### H. Multilingual Text

Example:

```text
This phone bahut accha hai.
```

A model trained only on English text may not understand this Hinglish sentence correctly.

Multilingual models and suitable training data can help address this challenge.

---

## 11. Sentiment Analysis vs Text Classification

These concepts are related, but they are not interchangeable.

| Text Classification | Sentiment Analysis |
|---|---|
| Broad NLP task | Specific NLP application |
| Assigns categories to text | Identifies opinions or sentiment |
| Can classify topics, intents, or spam | Usually predicts positive, negative, neutral, or detailed sentiment |
| Example: Sports, Politics, Business | Example: Positive, Negative, Neutral |

Example:

**Input:**

```text
The new smartphone has an excellent camera.
```

Text Classification:

```text
Category: Technology
```

Sentiment Analysis:

```text
Sentiment: Positive
```

Sentiment Analysis can be implemented as a text classification problem when the output consists of predefined sentiment labels.

---

## 12. Important Concepts to Remember

1. Sentiment Analysis identifies opinions and emotional tone in text.
2. It is commonly used to classify text as positive, negative, or neutral.
3. Binary sentiment analysis uses two categories.
4. Fine-grained sentiment analysis uses more detailed sentiment levels.
5. Aspect-Based Sentiment Analysis identifies opinions about individual features.
6. Rule-based systems use predefined words and linguistic rules.
7. Traditional ML systems commonly use TF-IDF with classifiers such as Naive Bayes and Logistic Regression.
8. Transformer models use contextual representations for sentiment classification.
9. A classification head produces scores for sentiment categories.
10. Softmax is commonly used for mutually exclusive sentiment categories.
11. Accuracy, Precision, Recall, F1-Score, and Confusion Matrix are common evaluation methods.
12. Sarcasm, negation, mixed opinions, and domain differences make sentiment analysis challenging.

---

## 13. Key Takeaways

| Concept | Meaning |
|---|---|
| Sentiment Analysis | Identifying opinions and emotional tone |
| Binary Sentiment | Positive vs Negative |
| Three-Class Sentiment | Positive, Negative, Neutral |
| Fine-Grained Sentiment | Detailed sentiment categories |
| Aspect-Based Sentiment | Sentiment toward individual aspects |
| Rule-Based Approach | Uses predefined words and rules |
| ML-Based Approach | Learns from labeled examples |
| Transformer-Based Approach | Uses contextual language representations |
| Classification Head | Produces sentiment classification scores |
| Accuracy | Overall prediction correctness |
| Precision | Correctness of positive predictions |
| Recall | Ability to identify actual positive examples |
| F1-Score | Balance between precision and recall |

**Final Mental Model:**

```text
                CUSTOMER TEXT
                      |
                      v
               SENTIMENT ANALYSIS
                      |
            +---------+---------+
            |         |         |
            v         v         v
         Positive  Negative  Neutral
            |         |         |
            +---------+---------+
                      |
                      v
              SENTIMENT INSIGHTS
                      |
                      v
          CUSTOMER FEEDBACK ANALYSIS
```

Sentiment Analysis helps machines identify opinions expressed in human language. It is an important NLP application used in customer feedback analysis, product reviews, social media monitoring, and business intelligence.
