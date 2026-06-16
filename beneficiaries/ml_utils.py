import os
import pickle

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODEL_PATH = os.path.join(BASE_DIR, 'ml_models', 'model.pkl')
ENCODER_PATH = os.path.join(BASE_DIR, 'ml_models', 'encoders.pkl')

model = pickle.load(open(MODEL_PATH, 'rb'))
encoders = pickle.load(open(ENCODER_PATH, 'rb'))


def predict_scheme(data):

    data = data.copy()

    data[2] = encoders['occupation'].transform([data[2]])[0]
    data[3] = encoders['education'].transform([data[3]])[0]
    data[4] = encoders['category'].transform([data[4]])[0]
    data[5] = encoders['disability'].transform([data[5]])[0]

    prediction = model.predict([data])

    scheme = encoders['scheme'].inverse_transform(prediction)[0]

    return scheme