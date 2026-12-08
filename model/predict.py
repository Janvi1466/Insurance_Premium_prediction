import pickle
import pandas as pd 

# import the ml model
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)
    
#usually it comes from MLflow or any other model registry, but for now we will hardcode it
MODEL_VERSION = "1.0.0"

#Get class labels from the model (important for matching probabilities to class names)
class_labels = model.classes_.tolist()

def predict_output(user_input: dict):
    df = pd.DataFrame([user_input])
    output = model.predict(df)[0]
    
    # Get probabilities for each class
    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)
    
    #create mapping: {class_name : probability}
    class_probs = dict(zip(class_labels, map(lambda p: round(p,4), probabilities)))
    
    return {
        "predicted_category" : output,
        "confidence" : round(confidence, 4),
        "class_probabilities" : class_probs
    }