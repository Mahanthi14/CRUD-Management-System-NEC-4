import pickle

model = pickle.load(open("models/age_group_model.pkl","rb"))

def predict_age_group(age):

    result = model.predict([[age]])[0]

    groups = {
        0:"Young",
        1:"Adult",
        2:"Senior"
    }

    return groups[result]