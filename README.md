# Smart Personalized Learning Assistant (Educationer AI)

Final project for the Building AI course (Elements of AI)

## Summary

The Smart Personalized Learning Assistant (Educationer AI) is an AI-powered system designed to automate learning material ingestion, knowledge organization, and intelligent exercise guidance. It structures learning materials into searchable knowledge bases and assists students by generating contextual hints and step-by-step problem-solving paths.

## Background

Online learning platforms often present large volumes of static texts and coding challenges. Students frequently get stuck when studying complex algorithms (like Simulated Annealing, Naive Bayes, Linear Regression, and Neural Networks) without personalized 24/7 feedback.

This project addresses these challenges by:
* Indexing structured course modules into searchable vector/keyword databases (SQLite FTS5 + Markdown).
* Providing autonomous assessment and intelligent feedback using state-of-the-art LLMs (Gemini 3.7 Flash).
* Automating validation through sandbox environments before submission.

## How is it used?

The system is used in 3 simple phases:
1. **Ingestion & Knowledge Base Creation**: Automatically parses web-based course materials into formatted Markdown and SQLite databases.
2. **AI Solution Architecture**: Uses Large Language Models alongside verified mathematical solvers to analyze quiz queries and algorithmic challenges.
3. **Automated Validation**: Runs test sandboxes to verify code correctness before submission.

```python
# Sample snippet from the solver
from src.solver.llm_client import LLMClient

client = LLMClient(model_name="gemini-3.7-flash")
response = client.generate_text("Explain Bayes Rule in spam filtering")
print(response)
```

## Data sources and AI methods

* **Course Content**: Scraped structured modules, text descriptions, and exercise definitions.
* **LLM Engine**: Google Gemini 3.7 Flash API (`google-genai`).
* **Algorithms**:
  - Optimization: Hill Climbing & Simulated Annealing.
  - Probability: Bayes Rule & Naive Bayes classification.
  - Machine Learning: Linear Regression (Least Squares), K-Nearest Neighbors (KNN), TF-IDF vectorization.
  - Neural Networks: Multi-layer perceptron forward propagation with ReLU and Sigmoid activations.

## Challenges

* Rate limits and high-demand spikes on cloud LLM APIs (mitigated by automated multi-model fallback).
* Handling dynamic browser DOM states and web workers (solved with Playwright).
* Preventing hallucination in strict algorithmic exercises (solved with dual LLM + sandbox validation).

## What next?

* Expand support to additional online learning platforms.
* Implement interactive speech-to-speech tutoring.
* Integrate fine-tuned local models for offline study environments.

## Acknowledgments

* Elements of AI: Building AI (University of Helsinki & Reaktor / MinnaLearn)
* Google DeepMind & Google AI Studio (Gemini 3.7 Flash API)
