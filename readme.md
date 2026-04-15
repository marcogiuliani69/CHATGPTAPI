# Building Systems with the ChatGPT API

A collection of exercises and notes from the [DeepLearning.AI](https://www.deeplearning.ai/) course **"Building Systems with the ChatGPT API"**.

This repo is part of my AI Engineering learning path.

---

## 🧠 Topics Covered

### 1. Classification

Classifying customer service queries into primary and secondary categories using a structured system prompt and JSON output.

### 2. Moderation

Using the OpenAI Moderation API to detect harmful or inappropriate content in user inputs and model outputs.

### 3. Prompt Injection Detection

Building a classifier that detects whether a user is attempting to override system instructions (prompt injection), using few-shot prompting.

### 4. Chain of Thought Reasoning

Prompting the model to reason step-by-step before producing a final answer, improving accuracy on complex tasks.

### 5. Chained Prompts

Splitting a complex task into sequential subtasks, where the output of each step feeds into the next. Includes product lookup from a catalog based on user queries.

### 6. Output Evaluation

Using rubrics and structured criteria to evaluate model outputs for relevance, factual accuracy, and completeness before presenting them to users.

---

## 🔑 Key Concepts

| Concept                | Description                                                          |
| ---------------------- | -------------------------------------------------------------------- |
| **Few-shot prompting** | Providing example input/output pairs to guide model behavior         |
| **Delimiters**         | Using tokens like `####` to isolate user input and prevent injection |
| **Chained prompts**    | Breaking tasks into subtasks across multiple model calls             |
| **Chain of thought**   | Asking the model to show step-by-step reasoning in a single response |
| **Input evaluation**   | Filtering harmful or inappropriate queries before processing         |
| **Output evaluation**  | Verifying model responses are accurate, relevant, and safe           |

---

## 📝 Quiz — Key Questions & Answers

**Q: What best describes a large language model-based multi-step system?**  
A: A system that processes inputs through sequential steps, often using multiple model calls and tools.

**Q: How can rubrics effectively evaluate ambiguous LLM outputs?**  
A: By providing clear criteria to systematically judge outputs for relevance, factual accuracy, and completeness.

**Q: What is the difference between chain of thought and chained prompts?**  
A: Chain of thought prompts the model to show step-by-step reasoning; chained prompts split tasks into separate subtasks across multiple calls.

**Q: What is the main role of input evaluation?**  
A: To identify and filter harmful or inappropriate queries, maintaining AI system quality and user safety.

**Q: Why evaluate both inputs and outputs?**  
A: To ensure safety, quality, and appropriate behavior end-to-end in AI-powered applications.

**Q: Which strategies help detect and mitigate prompt injection?**  
A: Using the Moderation API, delimiters with clear instructions, and prompts that classify injection attempts.

**Q: Why check model outputs before showing them to users?**  
A: To ensure responses are accurate, relevant, and safe.

---

## 🚀 Setup

### 1. Clone the repo

```bash
git clone https://github.com/marcogiuliani69/CHATGPTAPI.git
cd CHATGPTAPI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

### 3. Install dependencies

### 4. Configure your API key

```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 5. Run a script

```bash
python <namescript>.py
```

---

## 👤 Author

**Marco** — Physics graduate & Software Developer transitioning to AI Engineering.

- 📍 Italy
- 🔗 [GitHub](https://github.com/marcogiuliani69)
