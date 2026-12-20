# Dataset

The CSV files are not included in this repository. If you have the dataset archive, run this from the repository root to unpack and verify it:

```bash
python scripts/prepare_data.py path/to/rsd-dataset.zip
```

| File | Rows | Columns | Size | SHA-256 |
|---|---:|---:|---:|---|
| `development.csv` | 385,500 | 92 (`x`, `y` and 90 features) | 593 MB | `1665e566f9f98faca9d779ed495b477cc8d8c58f090addd0632a6f3db7546bd4` |
| `evaluation.csv` | 128,500 | 91 (`Id` and 90 features) | 197 MB | `6b31fc04fec167f3a4e227d7fe79cb51e6d48dfdbc5c01972a33350aff1cbd2e` |
| `sample_submission.csv` | 128,500 | 2 (`Id`, `Predicted`) | 2 MB | `f35135c5c4623dda5c298a1b0da07d2f97d9ebca65b7d23acb0ffcedf8ed4098` |

## Source

The dataset was provided by the Database and Data Mining Group (DBDMG), Politecnico di Torino, for the Data Science Lab [winter 2024 project assignment](https://dbdmg.polito.it/dbdmg_web/wp-content/uploads/2024/01/Data_Science_Lab__Project_Assignment_Winter_2024.pdf).

The Google Drive link in the assignment no longer worked when checked on 20 December 2026. The assignment does not state a license, so the files are not redistributed here. To request access to the data, contact the course staff at DBDMG.
