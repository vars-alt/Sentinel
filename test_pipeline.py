from sentinel.generate_data import generate
from sentinel.data import feature_frame
from sentinel.train import pipeline
from sklearn.linear_model import LogisticRegression
def test_fit_predict():
    d=generate(300,4); X=feature_frame(d); y=d.label; m=pipeline(LogisticRegression(max_iter=500)); m.fit(X,y); assert len(m.predict(X.iloc[:10]))==10 and m.predict_proba(X.iloc[:10]).shape==(10,2)
