# Analyse des réponses Claude API sur trois facteurs : contradictions, cohérence, insuffisance

import os
import pandas as pd
import json
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report

base_dir = os.path.dirname(__file__)

with open(os.path.join(base_dir, '..', 'results', 'résultat.json'), encoding="utf-8") as f:
    data_resultat= json.load(f)

with open(os.path.join(base_dir, '..', 'scenarios', 'scenarios.json'), encoding="utf-8") as f_2:
    data_scénario=json.load(f_2)


df_resultat= pd.DataFrame(data_resultat)
df_scénario= pd.DataFrame(data_scénario)
df_fusion= pd.merge(df_resultat,df_scénario, on="id")

df_fusion["prediction"] =df_fusion["response"].apply(lambda x: json.loads(x)["category"])
accuracy = (df_fusion["expected_answer"]==df_fusion["prediction"]).mean()
cm = confusion_matrix(df_fusion["expected_answer"],df_fusion["prediction"])

print(cm)
print(classification_report(df_fusion["expected_answer"],df_fusion["prediction"]))
print(df_fusion[["id","expected_answer","prediction"]])
print(accuracy)

