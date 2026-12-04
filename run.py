import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.metrics import classification_report, confusion_matrix
import json
OUT=Path(__file__).resolve().parent/'results'; OUT.mkdir(exist_ok=True)
def report(y,p,name):
    r=classification_report(y,p,output_dict=True,zero_division=0)
    r['confusion_matrix']=confusion_matrix(y,p,labels=[0,1]).tolist()
    (OUT/(name+'.json')).write_text(json.dumps(r,indent=2))
    print(name, 'macro F1:',round(r['macro avg']['f1-score'],3))
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.inspection import permutation_importance
rng=np.random.default_rng(42)
cols=['duration','bytes','packets','connection_rate','error_rate','destination_count']
def sample(n,shift=0):
    y=rng.integers(0,2,n); X=rng.normal(size=(n,6)); X[:,0]+=y*(1.5-shift); X[:,3]+=y*(2-shift); X[:,4]+=y*.8
    return pd.DataFrame(X,columns=cols),y
X,y=sample(4000); T,z=sample(1000); S,w=sample(1000,1.2)
for name,model in [('logistic',make_pipeline(StandardScaler(),LogisticRegression())),('forest',RandomForestClassifier(n_estimators=80,random_state=42,n_jobs=2))]:
    model.fit(X,y); report(z,model.predict(T),name+'_standard'); report(w,model.predict(S),name+'_shifted')
    imp=permutation_importance(model,T,z,n_repeats=5,random_state=42,scoring='f1_macro')
    pd.DataFrame({'feature':cols,'importance':imp.importances_mean}).to_csv(OUT/(name+'_importance.csv'),index=False)
