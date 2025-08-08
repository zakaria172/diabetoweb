# import joblib  # ou pickle si nécessaire
import pickle
# modele = joblib.load("appdiabet/diabetes_risk_prediction_model_v1.0.pkl")
with open("C:/Users/Administrator/Desktop/diabetoweb/appdiabet/data\diabetes_risk_prediction_model_v1.0.pkl", "rb") as f:
    modele = pickle.load(f)
print(type(modele))

