# 📝 Text Summarization

## 📌 What is Text Summarization?

Text summarization is an NLP task that converts a long piece of text into a shorter version while preserving its most important information.

The goal is to make lengthy content easier and faster to understand without losing its main meaning.

**Example:**

**Original Text:**

> Artificial Intelligence is transforming many industries. It is used in healthcare to support medical diagnosis, in education to personalize learning, and in transportation to improve navigation. AI systems can analyze large amounts of data and help people make better decisions.

**Summarized Text:**

> Artificial Intelligence is transforming industries such as healthcare, education, and transportation by analyzing data and supporting better decisions.

The summary is shorter but retains the central message.

## 🎯 Why is Text Summarization Used?

Text summarization is useful when people need to understand large amounts of information quickly.

Common applications include:

- 📰 **News Summarization:** Creating short versions of lengthy news articles.
- 📄 **Document Summarization:** Extracting important information from reports and documents.
- 📚 **Research Summarization:** Summarizing research papers and academic articles.
- 💬 **Conversation Summarization:** Generating summaries of meetings and conversations.
- 🌐 **Content Summarization:** Shortening blogs, articles, and online content.

## 🔍 Types of Text Summarization

There are two main types of text summarization:

### 1. Extractive Summarization

Extractive summarization selects important sentences or phrases directly from the original text and combines them to create a shorter version.

It does not generate completely new sentences. It uses the original wording.

**Example:**

**Original Text:**

> Machine Learning is a branch of Artificial Intelligence. It allows computers to learn from data. Machine Learning is used in healthcare, finance, and transportation. It helps systems make predictions and decisions.

**Extractive Summary:**

> Machine Learning is a branch of Artificial Intelligence. It allows computers to learn from data. It helps systems make predictions and decisions.

The summary contains sentences selected from the original text.

### 2. Abstractive Summarization

Abstractive summarization understands the main ideas of the original text and generates a shorter version using new words and sentences.

Unlike extractive summarization, it does not need to copy complete sentences from the original text.

**Example:**

**Original Text:**

> Machine Learning is a branch of Artificial Intelligence. It allows computers to learn from data. Machine Learning is used in healthcare, finance, and transportation. It helps systems make predictions and decisions.

**Abstractive Summary:**

> Machine Learning enables computers to learn from data and make useful predictions across different industries.

The summary expresses the original meaning using different wording.

## ⚖️ Extractive vs Abstractive Summarization

| Feature | Extractive | Abstractive |
|---|---|---|
| Approach | Selects original sentences | Generates new sentences |
| Original wording | Mostly preserved | Can be changed |
| New sentences | No | Yes |
| Main focus | Important sentence selection | Understanding and rewriting |
| Complexity | Generally simpler | Generally more complex |

## 🤖 How Text Summarization Works with Transformers

Transformer-based models can perform text summarization by understanding the input text and generating a shorter output.

Models such as **T5, BART, and PEGASUS** are commonly used for summarization.

A typical summarization workflow involves:

1. **Input Text:** Provide a long article, document, or paragraph.
2. **Tokenization:** Convert the input text into token IDs.
3. **Text Encoding:** The model processes the input and builds contextual representations.
4. **Summary Generation:** The model generates a shorter sequence of tokens.
5. **Decoding:** Convert the generated tokens into readable text.

### 🔄 Basic Workflow

```text
       Long Input Text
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
      Summary Generation
              |
              ▼
        Generated Tokens
              |
              ▼
           Decoder
              |
              ▼
        Short Summary
```

## 🧠 Popular Transformer Models for Summarization

### 1. BART

BART is an encoder-decoder Transformer model developed by Meta.

- Uses a bidirectional encoder and an autoregressive decoder.
- Pretrained by reconstructing corrupted text.
- Commonly used for abstractive summarization.
- Can generate fluent summaries from longer input text.

Example checkpoint: `facebook/bart-large-cnn`

### 2. T5

T5 stands for Text-to-Text Transfer Transformer.

It treats NLP tasks as text-to-text problems. Both input and output are represented as text.

For summarization, the input can begin with the instruction `summarize:`.

**Example:**

```text
Input:
summarize: Artificial Intelligence is used in healthcare,
education, and transportation...

Output:
Artificial Intelligence supports several industries
through intelligent data analysis.
```

Example checkpoint: `google-t5/t5-small`

### 3. PEGASUS

PEGASUS is an encoder-decoder Transformer model designed for abstractive summarization.

- Uses a pretraining objective called Gap Sentence Generation.
- Learns to generate missing important sentences from documents.
- Designed with summarization tasks in mind.

Example checkpoint: `google/pegasus-cnn_dailymail`

## ⚙️ Important Summarization Parameters

When generating summaries with Transformers, some parameters control the output.

| Parameter | Purpose |
|---|---|
| `max_length` | Maximum number of generated tokens |
| `min_length` | Minimum number of generated tokens |
| `num_beams` | Number of beams used during beam search |
| `length_penalty` | Controls preference for shorter or longer sequences |
| `early_stopping` | Stops beam search when enough complete candidates are found |

These parameters help control the length and generation behavior of a summary.

## ⚠️ Challenges in Text Summarization

Text summarization has several challenges:

- **Information Loss:** Important details may be removed from the summary.
- **Meaning Preservation:** The summary must maintain the original meaning.
- **Hallucination:** Abstractive models may generate information that is not present in the original text.
- **Long Documents:** Processing very long documents can exceed a model's input token limit.
- **Summary Quality:** A summary should be concise, readable, and relevant.

## 📌 Key Takeaways

- Text summarization converts lengthy text into shorter versions.
- Extractive summarization selects sentences from the original text.
- Abstractive summarization generates new sentences while preserving the main meaning.
- Transformer models such as BART, T5, and PEGASUS can perform summarization.
- Summary quality depends on relevance, accuracy, readability, and information preservation.
