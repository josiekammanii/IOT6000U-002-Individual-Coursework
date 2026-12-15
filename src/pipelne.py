"""Location intelligence pipeline: load -> clean -> strip PII -> aggregate -> features."""

import numpy as np

import pandas as pd

from sklearn.preprocessing import StandardScaler

 

# Columns that can identify a business or person. Removed before any aggregation.

# EDIT these to match your raw data.

FSA_PII_COLS = ["BusinessName", "AddressLine1", "AddressLine2",

                "AddressLine3", "AddressLine4"]

HMLR_PII_COLS = ["paon", "saon", "street"]

 

 

def load(path):

    """Load a raw CSV file."""

    return pd.read_csv(path)

 

 

def to_district(postcode):

    """Convert a full postcode to its outward code (postcode district), e.g. 'E8 3RL' -> 'E8'."""

    if pd.isna(postcode):

        return np.nan

    return str(postcode).strip().upper().split()[0]

 

 

def clean_fsa(df):

    """Keep restaurants with numeric ratings and valid postcodes."""

    df = df[df["BusinessType"] == "Restaurant/Cafe/Canteen"].copy()

    df["RatingValue"] = pd.to_numeric(df["RatingValue"], errors="coerce")

    df = df.dropna(subset=["RatingValue", "PostCode"])

    df["district"] = df["PostCode"].apply(to_district)

    return df

 

 

def clean_hmlr(df):

    """Keep valid prices and postcodes."""

    df = df.dropna(subset=["price", "postcode"]).copy()

    df["district"] = df["postcode"].apply(to_district)

    return df

 

 

def strip_pii(df, pii_cols):

    """Remove identifying columns, plus the full postcode once the district is derived."""

    to_drop = [c for c in pii_cols + ["PostCode", "postcode"] if c in df.columns]

    return df.drop(columns=to_drop)

 

 

def aggregate(fsa, hmlr):

    """Aggregate to postcode-district level. Only district-level data leaves this step."""

    rest = fsa.groupby("district").agg(

        restaurants=("RatingValue", "size"),

        avg_rating=("RatingValue", "mean"),

    )

    price = hmlr.groupby("district").agg(median_price=("price", "median"))

    return rest.join(price, how="inner")

 

 

def build_features(area):

    """Log-transform price and standardise all features."""

    area = area.copy()

    area["log_median_price"] = np.log(area["median_price"])

    cols = ["restaurants", "avg_rating", "log_median_price"]

    area[[c + "_scaled" for c in cols]] = StandardScaler().fit_transform(area[cols])

    return area

 

 

def run(fsa_path, hmlr_path, districts=None):

    fsa = strip_pii(clean_fsa(load(fsa_path)), FSA_PII_COLS)

    hmlr = strip_pii(clean_hmlr(load(hmlr_path)), HMLR_PII_COLS)

    area = aggregate(fsa, hmlr)

    if districts is not None:  # restrict to your 70 study districts

        area = area.loc[area.index.intersection(districts)]

    return build_features(area)
