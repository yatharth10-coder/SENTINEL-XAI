from pathlib import Path
import json
import pandas as pd
import streamlit as st
import plotly.express as px
st.set_page_config(page_title='SENTINEL-XAI V2',layout='wide')
st.title('SENTINEL-XAI V2 | Network intrusion research')
st.caption('UNSW-NB15 benchmark • offline binary classification • not live monitoring')
p=Path(__file__).resolve().parent/'results_v2'
if not (p/'dataset.json').exists():
    st.warning('Run python train_v2.py to finish the experiments first.'); st.stop()
d=json.loads((p/'dataset.json').read_text()); m=pd.read_csv(p/'metrics.csv'); details=json.loads((p/'details.json').read_text()); imp=pd.read_csv(p/'importance.csv')
a,b,c=st.columns(3); a.metric('Training rows',d['training_rows']); b.metric('Testing rows',d['testing_rows']); c.metric('Features',d['features'])
st.subheader('Model benchmark'); st.dataframe(m); st.plotly_chart(px.bar(m,x='model',y=['macro_f1','roc_auc','attack_recall'],barmode='group',range_y=[0,1]))
name=st.selectbox('Inspect model',m.model.tolist()); info=details[name]
st.subheader('Confusion matrix'); st.plotly_chart(px.imshow(info['matrix'],x=['Normal','Attack'],y=['Normal','Attack'],text_auto=True,labels={'x':'Predicted','y':'Actual'}))
st.subheader('Permutation feature importance'); st.plotly_chart(px.bar(imp[imp.model==name].nlargest(15,'importance').sort_values('importance'),x='importance',y='feature',orientation='h'))
if 'category_recall' in info:
    st.subheader('Attack category recall'); st.bar_chart(pd.Series(info['category_recall']))
st.info('Feature importance measures score change after shuffling a feature; it is not causal. Benchmark results do not establish live or zero-day detection capability.')
