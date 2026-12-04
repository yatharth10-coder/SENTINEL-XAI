# SENTINEL-XAI

## Network intrusion detection and permutation explainability

**Status: synthetic-data research prototype.**

Compare logistic regression and random forest on simulated network features under distribution shift. Permutation importance measures feature reliance. This is not zero-day detection or real network validation. Future work: CICIDS2017, SHAP and attack-family holdouts.

## Reproduce

```bash
python -m pip install -r requirements.txt
python run.py
```

Results are written to `results/`. JSON reports include precision, recall, F1 and confusion matrices. CSV files provide additional experiment metrics. Random seed: 42. Synthetic data is generated locally; no external dataset is needed.

## Limitations

Synthetic features are simplified and cannot establish operational cybersecurity effectiveness. Results are illustrative only. Review the code and reproduce the experiments before presenting this project.
