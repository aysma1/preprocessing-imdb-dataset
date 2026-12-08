# IMDb Dataset Preprocessing

A data-cleaning pipeline that prepares the IMDb dataset for the rating-prediction models
built on top of it (see also the [IMDb Top 1000 EDA](https://github.com/aysma1/imdb-top1000-eda) project).

## Pipeline steps

1. **Outlier handling** — for every numeric column, the IQR (interquartile range) method
   is used to compute lower/upper bounds; values outside those bounds are clipped rather
   than dropped, preserving row count. Result saved as `Veri_AykiriDuzeltilmis.xlsx`.
2. **Missing value analysis** — counts and percentages of missing values are reported per
   column.
3. **Missing value imputation** — numeric columns are filled with their median, categorical
   columns with their mode. Result saved as `Veri_EksikDuzeltilmis.xlsx`.
4. **Categorical encoding** — remaining categorical columns are one-hot encoded
   (`pd.get_dummies`, dropping the first category to avoid collinearity), producing the
   final model-ready dataset.

At each step, row/column counts and summary statistics are printed so the effect of each
transformation is visible.

## Tech stack

- **Language:** Python
- **Libraries:** pandas, scikit-learn (`LabelEncoder`)

## Project structure

```
preprocessing.py     # the full pipeline
data/
  Veri.xlsx                    # raw dataset
  Veri_AykiriDuzeltilmis.xlsx  # after outlier handling
  Veri_EksikDuzeltilmis.xlsx   # after imputation
  Veri_Tam_Islenmis.xlsx       # final, model-ready dataset
report.docx          # project report (Turkish)
```

## Running it

```bash
pip install pandas scikit-learn openpyxl
python preprocessing.py
```

Reads `data/Veri.xlsx` and writes the intermediate outputs back to `data/`.
