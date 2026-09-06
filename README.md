# IMDb Dataset Preprocessing

A data-cleaning pipeline that prepares the IMDb dataset for the rating-prediction models
built on top of it (see the [IMDb Rating Prediction](#) project).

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

## Running it

```bash
python preprocessing-imdb-dataset.py
```

Expects `Veri.xlsx` (the raw dataset) in the same folder; produces the intermediate and
final `.xlsx` files described above.

## Notes

- The repo currently holds the raw data, intermediate outputs, and a `.docx` report
  alongside the script — moving data files into a `data/` folder would make the repo
  structure clearer at a glance.
