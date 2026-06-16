import pickle
import numpy as np

# Load model and encoders
model = pickle.load(open("model.pkl", "rb"))
encoders = pickle.load(open("encoders.pkl", "rb"))

def predict_scheme(data):
    """
    data = [
        age,
        income,
        occupation,
        education,
        category,
        disability
    ]
    """

    data[2] = encoders['occupation'].transform([data[2]])[0]
    data[3] = encoders['education'].transform([data[3]])[0]
    data[4] = encoders['category'].transform([data[4]])[0]
    data[5] = encoders['disability'].transform([data[5]])[0]

    prediction = model.predict([data])

    scheme = encoders['scheme'].inverse_transform(prediction)[0]

    return scheme