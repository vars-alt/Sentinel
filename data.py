from pathlib import Path
import pandas as pd
TARGET="label"
NUMERIC_FEATURES=["request_rate_1m","http_status","payload_entropy","latency_ms","payload_bytes","auth_failures_5m","unique_tokens_1m"]
CATEGORICAL_FEATURES=["endpoint"]
FEATURES=NUMERIC_FEATURES+CATEGORICAL_FEATURES
REQUIRED=set(FEATURES+[TARGET])
def load_dataset(path):
    df=pd.read_csv(path); missing=REQUIRED-set(df.columns)
    if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
    df=df.dropna(subset=[TARGET]).copy(); df[TARGET]=pd.to_numeric(df[TARGET],errors="raise").astype(int)
    if not set(df[TARGET].unique()).issubset({0,1}): raise ValueError("label must be 0 or 1")
    for c in NUMERIC_FEATURES: df[c]=pd.to_numeric(df[c],errors="coerce")
    df["endpoint"]=df["endpoint"].astype("string").fillna("unknown"); df=df.dropna(subset=NUMERIC_FEATURES)
    if len(df)<20 or df[TARGET].nunique()!=2: raise ValueError("Need >=20 valid rows and both classes")
    return df
def feature_frame(df): return df.loc[:,FEATURES].copy()
