# Educationer PRO: Autonomous Course Completion & Online Examination Security Research

Final project for the Building AI course project

## Summary

Educationer PRO is an autonomous agentic artificial intelligence framework designed for educational material ingestion and intelligent problem solving. It automatically structures course curricula into knowledge bases and completes complex algorithmic challenges with zero human manual intervention as a building ai course project.

## Background

Online education and certification platforms rely heavily on unproctored quizzes and automated code grading. As Large Language Models (LLMs) and autonomous browser agents advance, traditional assessment models face unprecedented security and fraud risks. 

This project explores:
* Autonomous course completion using Gemini 3.7 Flash.
* The threat of undetectable AI-driven examination fraud across MOOC platforms.
* Proposed countermeasure frameworks including keystroke dynamics, parametric question synthesis, and voice AI oral defense.

## How is it used?

The system operates across three structured pipelines:
1. **Curriculum Ingestion**: Automatically extracts and converts course content into searchable Markdown and SQLite FTS5 databases.
2. **AI Reasoning Engine**: Integrates Gemini 3.7 Flash with verified mathematical and algorithmic solvers (Hill Climbing, Bayes, KNN, Neural Networks).
3. **Automated Submission**: Simulates natural browser interactions via Playwright to validate and submit answers.

```python
# Sample snippet from Educationer PRO
from src.solver.llm_client import LLMClient

client = LLMClient(model_name="gemini-3.7-flash")
solution = client.generate_text("Solve Bayes Rule with spammers probability")
print(solution)
```

## Data sources and AI methods

* **Data Sources**: Structured course texts, HTML modules, and interactive code exercises.
* **AI & Machine Learning Methods**:
  - Optimization: Hill Climbing and Simulated Annealing.
  - Probability: Bayes Rule and Naive Bayes text classification.
  - Machine Learning: Linear Regression (Least Squares), K-Nearest Neighbors (KNN), TF-IDF vectorization.
  - Neural Networks: Multi-Layer Perceptrons with ReLU and Sigmoid activations.
  - LLMs: Google Gemini 3.7 Flash with multi-model fallback.

## Challenges

* Handling dynamic React SPA DOM lifecycles and WebAssembly (Pyodide) runtimes.
* Mitigating cloud LLM rate limits and temporary load spikes.
* Analyzing the pedagogical challenge of maintaining academic integrity against agentic AI tools.

## What next?

* Developing open-source AI proctor detection and telemetry benchmarks.
* Implementing interactive, voice-based AI tutoring that prioritizes human understanding over automated completion.

## Acknowledgments

* Elements of AI: Building AI (University of Helsinki & Reaktor / MinnaLearn) - Building AI course project
* Google DeepMind for Gemini 3.7 Flash API
