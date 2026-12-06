from pathlib import Path
import json
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
import joblib
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results_v2'; OUT.mkdir(exist_ok=True)
def load(kind):
    files=list((ROOT/'data').glob('*.csv'))
    matches=[p for p in files if kind in p.name.lower()]
    if len(matches)!=1: raise ValueError(f'Expected one {kind} CSV, found {matches}')
    df=pd.read_csv(matches[0]); df.columns=df.columns.str.strip().str.lower()
    return df

def main():
    tr,te=load('training'),load('testing')
    y=tr.label.astype(int); yt=te.label.astype(int)
    X=tr.drop(columns=['id','label','attack_cat'],errors='ignore'); Xt=te[X.columns]
    cat=X.select_dtypes(exclude='number').columns.tolist(); num=[c for c in X if c not in cat]
    def prep(): return ColumnTransformer([('num',make_pipeline(SimpleImputer(strategy='median'),StandardScaler()),num),('cat',make_pipeline(SimpleImputer(strategy='most_frequent'),OneHotEncoder(handle_unknown='ignore',max_categories=32,sparse_output=False)),cat)])
    models={'Logistic Regression':LogisticRegression(max_iter=500), 'Random Forest':RandomForestClassifier(n_estimators=100,max_depth=18,n_jobs=-1,random_state=42), 'Gradient Boosting':HistGradientBoostingClassifier(max_iter=100,random_state=42)}
    rows=[]; details={}; importance=[]
    sample,_=train_test_split(te,test_size=0.95,random_state=42,stratify=yt)
    for name,est in models.items():
        print('Training',name,flush=True); model=make_pipeline(prep(),est); model.fit(X,y)
        pred=model.predict(Xt); prob=model.predict_proba(Xt)[:,1]; report=classification_report(yt,pred,output_dict=True,zero_division=0)
        rows.append({'model':name,'macro_f1':report['macro avg']['f1-score'],'attack_precision':report['1']['precision'],'attack_recall':report['1']['recall'],'roc_auc':roc_auc_score(yt,prob)})
        details[name]={'matrix':confusion_matrix(yt,pred,labels=[0,1]).tolist(),'report':report}
        if 'attack_cat' in te:
            details[name]['category_recall']={str(k):float((pred[g.index]==1).mean()) for k,g in te[yt==1].groupby('attack_cat')}
        pi=permutation_importance(model,sample[X.columns],sample.label.astype(int),scoring='f1_macro',n_repeats=3,random_state=42)
        importance.extend({'model':name,'feature':c,'importance':float(v)} for c,v in zip(X.columns,pi.importances_mean))
        pd.DataFrame(rows).to_csv(OUT/'metrics.csv',index=False); pd.DataFrame(importance).to_csv(OUT/'importance.csv',index=False)
        (OUT/'details.json').write_text(json.dumps(details,indent=2)); print(rows[-1],flush=True)
    (OUT/'dataset.json').write_text(json.dumps({'training_rows':len(tr),'testing_rows':len(te),'features':len(X.columns)},indent=2))
if __name__=='__main__': main()
