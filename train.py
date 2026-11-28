import argparse,json
from pathlib import Path
import joblib,pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split
from sklearn.inspection import permutation_importance
from sklearn.metrics import f1_score,confusion_matrix
from sentinel.data import load_dataset,feature_frame,TARGET,NUMERIC_FEATURES,CATEGORICAL_FEATURES
from sentinel.evaluate import metrics_for,save_cm
def preprocessor():
    num=Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler())]); cat=Pipeline([("imputer",SimpleImputer(strategy="most_frequent")),("onehot",OneHotEncoder(handle_unknown="ignore"))])
    return ColumnTransformer([("num",num,NUMERIC_FEATURES),("cat",cat,CATEGORICAL_FEATURES)])
def pipeline(model): return Pipeline([("preprocess",preprocessor()),("classifier",model)])
def train(data,output,seed=42):
    out=Path(output); out.mkdir(parents=True,exist_ok=True); df=load_dataset(data); X=feature_frame(df); y=df[TARGET]
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=seed,stratify=y)
    models={"dummy":pipeline(DummyClassifier(strategy="prior")),"logistic_regression":pipeline(LogisticRegression(max_iter=1500,class_weight="balanced")),"hist_gradient_boosting":pipeline(HistGradientBoostingClassifier(max_iter=120,learning_rate=.08,max_leaf_nodes=15,random_state=seed))}
    Xfit,Xval,yfit,yval=train_test_split(Xtr,ytr,test_size=.2,random_state=seed,stratify=ytr); scoresval={}
    for name,m in models.items(): m.fit(Xfit,yfit); scoresval[name]=float(f1_score(yval,m.predict(Xval),zero_division=0))
    chosen=max(scoresval,key=scoresval.get); model=models[chosen]; model.fit(Xtr,ytr); pred=model.predict(Xte); proba=model.predict_proba(Xte)[:,1]
    metrics=metrics_for(yte,pred,proba); metrics.update(selected_model=chosen,validation_f1_by_model=scoresval,test_rows=int(len(yte)),train_rows=int(len(Xtr)),random_seed=seed)
    joblib.dump(model,out/"sentinel_model.joblib"); (out/"metrics.json").write_text(json.dumps(metrics,indent=2)); save_cm(confusion_matrix(yte,pred),out/"confusion_matrix.png")
    err=Xte.copy(); err["true_label"]=yte.values; err["predicted_label"]=pred; err["probability_suspicious"]=proba; err=err[err.true_label!=err.predicted_label]; err.to_csv(out/"error_analysis.csv",index=False)
    try:
        pi=permutation_importance(model,Xte,yte,n_repeats=5,random_state=seed,scoring="f1"); pd.DataFrame({"feature":X.columns,"importance_mean":pi.importances_mean,"importance_std":pi.importances_std}).sort_values("importance_mean",ascending=False).to_csv(out/"feature_importance.csv",index=False)
    except Exception as e: print("Permutation importance skipped:",e)
    print(json.dumps(metrics,indent=2)); print("Outputs:",out.resolve())
def main():
    p=argparse.ArgumentParser(); p.add_argument("--data",default="data/telemetry.csv"); p.add_argument("--output",default="artifacts"); p.add_argument("--seed",type=int,default=42); a=p.parse_args(); train(a.data,a.output,a.seed)
if __name__=="__main__":main()
