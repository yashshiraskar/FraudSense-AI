# FraudSense AI

**Intelligent Fraud Detection & Investigation System**  
*Detect. Explain. Investigate. Protect.*

FraudSense AI is a learning and portfolio project for exploring transaction fraud detection.
It will estimate fraud likelihood from transaction data, identify unusual patterns, explain
model predictions, and support human investigation.

## Important scope

- Model outputs are estimates, not proof of fraud.
- Anomaly detection identifies unusual behaviour, not confirmed fraud.
- The LLM assistant must explain supplied evidence and retrieved guidance; it must not invent evidence.
- A human reviewer remains responsible for investigation decisions.
- This starter repository is intentionally incomplete. We will implement and test modules progressively.

## Planned technology

Python, NumPy, Pandas, scikit-learn, XGBoost, SHAP, FastAPI, Streamlit,
an LLM provider, Sentence Transformers, FAISS or Chroma, LangGraph, Pytest and Docker.

## Repository structure

```text
FraudSense-AI/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
├── notebooks/
├── src/
│   └── fraudsense/
│       ├── data/
│       ├── features/
│       ├── models/
│       ├── explainability/
│       ├── api/
│       ├── assistant/
│       └── workflows/
├── tests/
├── app/
├── scripts/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup (Windows PowerShell)

1. Extract this ZIP.
2. Open PowerShell in the extracted `FraudSense-AI` folder.
3. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

4. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Upgrade pip and install the starter dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Run the first NumPy exercise:

   ```powershell
   python scripts/fraudsense_numpy.py
   ```

## Dataset

We plan to use the synthetic PaySim financial transaction dataset:
https://www.kaggle.com/datasets/ealaxi/paysim1

Download the dataset yourself and place the CSV in `data/raw/`.
Do not commit a large dataset or private financial information to GitHub.

## Current progress

- [x] Initial project structure
- [x] NumPy practice script from Day 1, Lesson 3
- [ ] PaySim dataset loading and inspection
- [ ] Data preprocessing and feature engineering
- [ ] Baseline fraud classification model
- [ ] Model evaluation and anomaly detection
- [ ] Explainability, API, LLM/RAG, workflow and UI
- [ ] Tests, Docker and final documentation

We will update this checklist as each milestone is implemented and tested.
