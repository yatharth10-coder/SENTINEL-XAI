# SENTINEL-XAI V2

### Explainable Machine Learning for Network Intrusion Detection

![Python](https://img.shields.io/badge/Python-3-blue)
![Cybersecurity](https://img.shields.io/badge/Domain-Cybersecurity-red)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-orange)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B)
![Status](https://img.shields.io/badge/Status-Research_Prototype-green)

## Live Interactive Research Dashboard

[Launch SENTINEL-XAI V2 Dashboard](https://sentinel-xai.streamlit.app)

Explore model performance, confusion matrices, permutation feature importance, and attack-category recall directly in your browser. No local installation is required.

## Abstract

SENTINEL-XAI is an undergraduate cybersecurity research prototype investigating machine learning-based network intrusion detection and model interpretability.

The project benchmarks three machine learning algorithms using the UNSW-NB15 cybersecurity dataset, evaluates attack detection performance, and visualizes experimental findings through an interactive Streamlit dashboard.

The research focuses on detection effectiveness, false-positive analysis, attack-category recall, and explainable artificial intelligence through permutation feature importance.

## Research Objectives

- Evaluate machine learning algorithms for network intrusion detection.
- Compare detection performance using multiple evaluation metrics.
- Investigate false positives and false negatives.
- Identify influential network traffic features.
- Evaluate detection recall across different attack categories.
- Present experimental findings through an interactive research dashboard.

## Dataset

**UNSW-NB15 Cybersecurity Benchmark**

| Dataset Property | Value |
|---|---:|
| Total Records | 257,673 |
| Training Records | 175,341 |
| Testing Records | 82,332 |
| Input Features | 42 |
| Attack Categories | 9 |
| Classification Task | Binary Classification |

The dataset includes normal network traffic and nine attack categories:

- Analysis
- Backdoor
- Denial of Service (DoS)
- Exploits
- Fuzzers
- Generic
- Reconnaissance
- Shellcode
- Worms

## System Architecture

```mermaid
flowchart TD
    A[UNSW-NB15 Dataset] --> B[Data Preprocessing]
    B --> C[Feature Preparation]
    C --> D[Logistic Regression]
    C --> E[Random Forest]
    C --> F[Gradient Boosting]
    D --> G[Performance Evaluation]
    E --> G
    F --> G
    G --> H[Confusion Matrix]
    G --> I[Permutation Feature Importance]
    G --> J[Attack Category Recall]
    H --> K[Streamlit Research Dashboard]
    I --> K
    J --> K
```

## Experimental Results

| Model | Macro F1 | Attack Precision | Attack Recall | ROC-AUC |
|---|---:|---:|---:|---:|
| Logistic Regression | 79.49% | 75.28% | 97.22% | 95.52% |
| Random Forest | 86.06% | 81.13% | **98.93%** | 98.31% |
| Gradient Boosting | **86.74%** | **82.11%** | 98.44% | **98.53%** |

## Key Research Findings

- Gradient Boosting achieved the highest macro F1-score of 86.74%.
- Random Forest achieved the highest attack recall of 98.93%.
- Gradient Boosting achieved a ROC-AUC of 98.53%.
- Logistic Regression demonstrated high attack recall but also produced substantial false positives.
- Permutation importance provides insight into model reliance on individual network features.

These findings highlight the trade-off between attack detection effectiveness and false alarms.

## Explainable Artificial Intelligence

The project uses permutation feature importance to investigate how individual network features influence model performance.

This technique measures changes in model performance after shuffling individual features.

Feature importance represents model reliance and should not be interpreted as causal evidence.

## Interactive Research Dashboard

The Streamlit dashboard provides:

- Dataset statistics
- Machine learning model comparison
- Interactive model selection
- Confusion matrix visualization
- Permutation feature importance
- Attack-category recall analysis

## Technology Stack

- Python
- NumPy
- Pandas
- Scikit-learn
- Streamlit
- Machine Learning
- Explainable AI
- Network Security
- Git and GitHub

## Repository Structure

```text
SENTINEL-XAI/
├── app.py
├── train_v2.py
├── requirements_v2.txt
├── README_V2.md
├── results_v2/
│   ├── dataset.json
│   ├── details.json
│   ├── importance.csv
│   └── metrics.csv
├── run.py
├── requirements.txt
├── results/
├── .gitignore
└── README.md
```

## Installation and Dashboard Execution

Clone the repository:

```bash
git clone https://github.com/yatharth10-coder/SENTINEL-XAI.git
cd SENTINEL-XAI
```

Install the V2 dependencies:

```bash
python -m pip install -r requirements_v2.txt
```

Launch the dashboard using the included experimental results:

```bash
python -m streamlit run app.py
```

Open the local dashboard:

```text
http://localhost:8501
```

## Reproducing the Experiments

Download the official UNSW-NB15 training and testing datasets.

Follow the dataset placement instructions in [README_V2.md](README_V2.md).

Execute the training pipeline:

```bash
python train_v2.py
```

Experimental results are stored in the `results_v2/` directory.

The raw dataset is not included in this repository.

## Version History

### Version 1

- Synthetic network traffic experiments
- Logistic Regression and Random Forest
- Simulated distribution-shift evaluation
- Permutation feature importance

### Version 2

- UNSW-NB15 benchmark integration
- Three machine learning algorithms
- Comparative performance evaluation
- Attack-category recall analysis
- Interactive research dashboard

## Research Limitations

- This project performs offline binary classification.
- It does not perform real-time network monitoring.
- Attack-category recall does not imply multiclass attack classification.
- Benchmark performance does not establish zero-day detection capability.
- Further validation is required before operational deployment.
- Feature importance does not establish causality.

## Future Research Directions

- Cross-dataset generalization
- Adversarial robustness evaluation
- Concept drift detection
- SHAP-based model interpretation
- False-positive reduction
- Real-time network traffic analysis in controlled environments

## Dataset Reference

Moustafa, N., and Slay, J. (2015).

UNSW-NB15: A Comprehensive Data Set for Network Intrusion Detection Systems.

Military Communications and Information Systems Conference (MilCIS).

## Author

**Yatharth Ganeshe**

Undergraduate Computer Applications Student

Research Interests: Cybersecurity, Network Security, Machine Learning and Explainable Artificial Intelligence.

GitHub: https://github.com/yatharth10-coder

---

**Project Status:** Undergraduate cybersecurity research prototype.

This repository is intended for educational and experimental research purposes.

## Research Dashboard Screenshots

### 1. Dashboard Overview
![Dashboard Overview](screenshots/Screenshot%202026-12-06%20141710.png)

### 2. Machine Learning Model Comparison
![Model Comparison](screenshots/Screenshot%202026-12-06%20141734.png)

### 3. Confusion Matrix Analysis
![Confusion Matrix](screenshots/Screenshot%202026-12-06%20141756.png)

### 4. Explainable AI - Permutation Feature Importance
![Feature Importance](screenshots/Screenshot%202026-12-06%20141813.png)

### 5. Attack Category Recall
![Attack Recall](screenshots/Screenshot%202026-12-06%20141834.png)
