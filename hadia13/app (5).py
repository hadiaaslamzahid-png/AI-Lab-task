
from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load('titanic_best_pipeline.pkl')

@app.route('/')
def home():
    return "Titanic Survival Prediction App is Running!"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        required_features = [
            'pclass', 'sex', 'age', 'sibsp',
            'parch', 'fare', 'embarked'
        ]

        for feature in required_features:
            if feature not in data:
                return jsonify({
                    'error': f'Missing field: {feature}'
                }), 400

        input_data = pd.DataFrame([data])
        prediction = model.predict(input_data)[0]

        result = "Survived" if prediction == 1 else "Not Survived"

        return jsonify({'prediction': result})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
