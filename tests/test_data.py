import pytest
from sentinel.generate_data import generate
from sentinel.data import feature_frame,FEATURES,load_dataset
def test_generated_data():
    d=generate(200,1); assert len(d)==200 and set(d.label.unique())=={0,1}
def test_metadata_excluded():
    x=feature_frame(generate(200,2)); assert list(x.columns)==FEATURES and "technique" not in x and "framework_id" not in x
def test_invalid_label(tmp_path):
    d=generate(200,3); d.loc[0,"label"]=7; p=tmp_path/"bad.csv"; d.to_csv(p,index=False)
    with pytest.raises(ValueError): load_dataset(p)
