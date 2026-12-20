# Particle Position Regression with a Resistive Silicon Detector (RSD)

Predicting where a particle crossed a silicon sensor, as `(x, y)` coordinates in µm, from the signals read by the sensor's metallic pads.

Project for the **Data Science Lab: Process and Methods** course at Politecnico di Torino (winter call, A.Y. 2023/2024). [Assignment (PDF)](https://dbdmg.polito.it/dbdmg_web/wp-content/uploads/2024/01/Data_Science_Lab__Project_Assignment_Winter_2024.pdf)

**[Read the full report (PDF)](report/report.pdf)**

**Best result:** Extra Trees (200 trees) with a mean Euclidean distance of **3.87 µm** (R² = 0.9992) on a held-out 20% of the development set.

![Positions of the recorded events on the sensor](docs/figures/event_positions.png)

*Positions of the development events. The empty regions are where pads and wires cover the sensor.*

## Problem

Each *event* is one particle crossing the sensor. Every event has 18 signal readings, each described by 5 features, so there are 90 inputs and 2 targets.

| Feature | Meaning |
|---|---|
| `pmax[i]` | Magnitude of the positive peak (mV) |
| `negpmax[i]` | Magnitude of the negative peak (mV) |
| `tmax[i]` | Delay of the positive peak from a reference time (ns) |
| `area[i]` | Area under the signal |
| `rms[i]` | Root mean square of the signal |

The sensor has only 12 pads, so 6 of the 18 readings contain noise. The evaluation metric is the mean Euclidean distance between predicted and true positions.

## Approach

1. **Exploration:** distributions, box plots, and Pearson and Spearman correlations. Readings 15, 16 and 17 have clearly different distributions from the others.
2. **Outlier removal:** DBSCAN and Local Outlier Factor (LOF) were compared. LOF with 15% contamination was chosen.
3. **Feature reduction:** iterative removal of features with a Spearman correlation above 0.7 in absolute value (90 to 60 features).
4. **Scaling:** standardization with `StandardScaler`.
5. **Models:** Linear, Lasso and Ridge regression, Decision Tree, Random Forest and Extra Trees, on an 80/20 split.

![DBSCAN and LOF outliers](docs/figures/outlier_detection.png)

*Outliers found by DBSCAN (left) and LOF (right). Darker points were flagged more often.*

![Strong Spearman correlations between features](docs/figures/spearman_correlations.png)

*Feature pairs with a Spearman correlation above 0.75 in absolute value.*

## Results

Mean Euclidean distance on the held-out split, in µm (lower is better):

| Model | Plain | Normalization | Outlier removal | Normalization + outlier removal |
|---|---:|---:|---:|---:|
| **Extra Trees** | **3.87** | **3.87** | **3.86** | **3.86** |
| Random Forest | 4.37 | 4.38 | 4.34 | 4.34 |
| Decision Tree | 6.91 | 6.93 | 7.06 | 7.03 |
| Ridge | 16.98 | 16.98 | 13.92 | 13.92 |
| Linear | 16.98 | 16.98 | 13.92 | 13.92 |
| Lasso | 17.89 | 29.74 | 16.22 | 28.56 |
| *Held-out events* | *77,100* | *77,100* | *65,535* | *65,535* |

All metrics for every run are in [`results/test_scores.csv`](results/test_scores.csv). The final predictions for the evaluation set are in [`results/submission.csv`](results/submission.csv), and earlier attempts are in [`results/earlier_submissions/`](results/earlier_submissions).

The choice of model matters far more than the preprocessing: tree ensembles clearly beat linear models, and scaling makes no real difference to them.

### Known limitations

- **Outlier-removal columns are not directly comparable with the other two.** LOF ran before the train/test split and also used the targets, so those test sets are smaller and easier.
- **The `reduced` and `sampled` runs do not measure feature reduction or sampling.** `TrainModels` reads the global `df_dev` instead of its `df` argument, so all three dataset variants were trained on the same full data. The small differences between them are random variation between tree models. The notebooks are kept as they were run.
- **`residual_standard_error` is the square root of the MAE**, not the usual residual standard error.

## Repository structure

```
├── data/                         dataset description (the CSV files are not included)
├── docs/
│   ├── figures/                  figures used in this README
│   ├── early_results/            scores from the first experiments on small samples
│   └── notes/                    working notes
├── notebooks/
│   ├── main.ipynb                full pipeline, comparison of all runs, final predictions
│   ├── outlier_exploration.ipynb early outlier-detection experiments
│   ├── 1_normalization_outlier/  scaling + outlier removal (notebook and scores)
│   ├── 2_normalization/          scaling only (notebook and scores)
│   ├── 3_outlier/                outlier removal only (scores)
│   └── 4_plain/                  no preprocessing (scores)
├── report/                       project report (PDF, LaTeX source and figures)
├── results/                      test metrics and evaluation-set predictions
└── scripts/prepare_data.py       unpacks and verifies the dataset archive
```

## Reproducing the results

```bash
git clone https://github.com/MahsaHashemzadeh/Particle-Position-Prediction.git
cd Particle-Position-Prediction
pip install -r requirements.txt
python scripts/prepare_data.py path/to/rsd-dataset.zip
jupyter notebook notebooks/main.ipynb
```

- The dataset is not public. See [Dataset](#dataset) before you start.
- The original runs used Python 3.12 and scikit-learn 1.3.2.
- As saved, `main.ipynb` runs the *outlier removal* variant. Skip section 3.0 for the *plain* variant.
- Trained models are not included because they take about 137 GB. A full run writes about 30 to 35 GB of models and intermediate files per variant, so check your disk space first.
- The last section of `main.ipynb` loads `3_outlier/models/reduced/extra_tree.joblib`. Train that variant first and place its `models/` folder in `notebooks/3_outlier/`.
- Section 6 (prediction) of the two variant notebooks is unfinished and uses undefined variables. The final predictions come from `main.ipynb`.

## Dataset

514,000 events: 385,500 for development and 128,500 for evaluation. The dataset was provided by the Database and Data Mining Group at Politecnico di Torino. It is not redistributed here because the assignment states no license. See [`data/README.md`](data/README.md) for its contents, checksums and source.

## Authors

- [Mahsa Hashemzadeh](https://github.com/MahsaHashemzadeh)
- [Arvin Esmaeily](https://github.com/arvinesmaeily)
