import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

data = {
    "age":[10,15,18,22,28,35,40,50,60,70],
    "group":[0,0,1,1,1,1,1,2,2,2]
}

df = pd.DataFrame(data)

X = df[['age']]
y = df['group']

model = DecisionTreeClassifier()
model.fit(X,y)

pickle.dump(model,open("models/age_group_model.pkl","wb"))

print("Model Saved")