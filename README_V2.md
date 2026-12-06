# SENTINEL-XAI V2
Offline network intrusion detection benchmark using UNSW-NB15. Research question: how do three classifiers compare on the official train/test split, and which features contribute to macro F1?

## Reproduce
Download the official training and testing CSV files from https://research.unsw.edu.au/projects/unsw-nb15-dataset and place them in `data/`. Do not redistribute the dataset without checking its terms.

```sh
python -m pip install -r requirements_v2.txt
python train_v2.py
python -m streamlit run app.py
```

## Method
Binary label prediction; exclude id and attack_cat from predictors to avoid direct label leakage. Fit imputation, scaling and categorical encoding on training data only. Compare logistic regression, random forest and histogram gradient boosting on the provided test split. Report macro F1, attack precision/recall, ROC-AUC, confusion matrices and per-category attack recall. Permutation importance uses a stratified 5% test subset with three repeats. The test set is for evaluation, not tuning.

## Limitations
Laboratory benchmark, not live network monitoring. No zero-day claim, SHAP, or cross-dataset validation. Permutation importance is not causal. Results must be generated before making performance claims. V1 synthetic experiments are separate in `results/`; V2 outputs are in `results_v2/`.

AI-assisted implementation; review and reproduce the experiments before presenting them as your work.
