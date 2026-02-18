import pandas as pd
import numpy as np
import re
def rename_columns(df_raw: pd.DataFrame) -> pd.DataFrame:

    "Problem 1"
    
    df = df_raw.copy()

    cleaned = []
    for col in df.columns:
        col = col.strip()

        # remove accents / weird latin-1 artifacts
        col = unicodedata.normalize("NFKD", col)
        col = col.encode("ascii", "ignore").decode("utf-8")

        col = col.lower()

        # standardize separators
        col = col.replace(" ", "_")
        col = col.replace(":", "_")

        # remove anything not alnum or underscore
        col = re.sub(r"[^a-z0-9_]", "", col)

        # collapse multiple underscores -> single underscore
        col = re.sub(r"_+", "_", col)

        # remove leading/trailing underscores
        col = col.strip("_")

        cleaned.append(col)

    df.columns = cleaned

   

    # specific required fixes (force exact names)
    df = df.rename(columns={
        "genre": "genre",              
        "unnamed_8": "unnamed_8"       
    })

    return df

def remove_fully_null_columns_rows(df: pd.DataFrame) -> pd.DataFrame:
     

    "Problem 2"

    df_cleaned = df.copy()

    # Remove fully null rows
    df_cleaned = df_cleaned.dropna(axis=0, how='all')

    # Remove fully null columns
    df_cleaned = df_cleaned.dropna(axis=1, how='all')

    return df_cleaned

def clean_and_fill_content_rating(df: pd.DataFrame) -> pd.DataFrame:
   
    "Problem 3"

    df_cleaned = df.copy()

    # Replace specific text value
    df_cleaned['content_rating'] = df_cleaned['content_rating'].replace(
        'Not Rated', 'Unrated'
    )

    # Fill missing values
    df_cleaned['content_rating'] = df_cleaned['content_rating'].fillna(
        'Unrated'
    )

    return df_cleaned

def clean_release_year(df: pd.DataFrame) -> pd.DataFrame:
    """
    Problem 4:
  
    """
    df_out = df.copy()

    # Clean  whitespace issues first 
    year_series = df_out["release_year"].astype("string").str.strip()

    
    df_out["release_year_coerce"] = pd.to_datetime(year_series, errors="coerce")

    
    df_out["release_year_mixed"] = pd.to_datetime(
        year_series, errors="coerce", format="mixed"
    )

    return df_out

def clean_income(df: pd.DataFrame) -> pd.DataFrame:
    """
    Problem 5:
    .
    """
    df_out = df.copy()

    # Convert to string and strip whitespace
    income_series = df_out["income"].astype("string").str.strip()

    # Remove everything that is not a digit
    income_series = income_series.str.replace(r"[^\d]", "", regex=True)

    # Convert to numeric (bad values -> NaN)
    income_series = pd.to_numeric(income_series, errors="coerce")

    # Convert to nullable integer type
    df_out["income"] = income_series.astype("Int64")

    return df_out

    



