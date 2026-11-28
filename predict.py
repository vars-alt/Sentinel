import argparse
from pathlib import Path
import joblib,pandas as pd
from sentinel.data import FEATURES,NUMERIC_FEATURES
def predict(model_path,input_path,output_path):
    model=joblib.load(model_path); raw=pd.read_csv(input_path); missing=set(FEATURES)-set(raw.columns)
    if missing: raise ValueError(f"Missing features: {sorted(missing)}")
    X=raw.loc[:,FEATURES].copy()
    for c in NUMERIC_FEATURES: X[c]=pd.to_numeric(X[c],errors="coerce")
    X["endpoint"]=X["endpoint"].astype("string").fillna("unknown")
    if X[NUMERIC_FEATURES].isna().any().any(): raise ValueError("Invalid/missing numeric feature values")
    labels=model.predict(X); prob=model.predict_proba(X)[:,1]; result=raw.copy(); result["predicted_label"]=labels.astype(int); result["suspicious_probability"]=prob; result["prediction"]=result.predicted_label.map({0:"benign",1:"suspicious"})
    out=Path(output_path); out.parent.mkdir(parents=True,exist_ok=True); result.to_csv(out,index=False); print("Saved",out)
def main():
    p=argparse.ArgumentParser(); p.add_argument("--model",default="artifacts/sentinel_model.joblib"); p.add_argument("--input",required=True); p.add_argument("--output",default="predictions.csv"); a=p.parse_args(); predict(a.model,a.input,a.output)
if __name__=="__main__":main()
