
import pandas as pd
import joblib
from flask import Flask, render_template_string, request

model = joblib.load('iris_model.pkl')

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string("""
    <h1>Iris Flower Prediction</h1>
    <form action="/predict" method="POST">
        <input type="number" step="any" name="sepal_length" placeholder="Sepal Length" required><br><br>
        <input type="number" step="any" name="sepal_width" placeholder="Sepal Width" required><br><br>
        <input type="number" step="any" name="petal_length" placeholder="Petal Length" required><br><br>
        <input type="number" step="any" name="petal_width" placeholder="Petal Width" required><br><br>
        <button type="submit">Predict</button>
    </form>
    """)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        values = [
            float(request.form['sepal_length']),
            float(request.form['sepal_width']),
            float(request.form['petal_length']),
            float(request.form['petal_width'])
        ]

        input_data = pd.DataFrame(
            [values],
            columns=['sepal_length', 'sepal_width',
                     'petal_length', 'petal_width']
        )

        prediction = model.predict(input_data)[0]

        return f"""
        <h1>Prediction Result</h1>
        <h2>Predicted Species: {prediction}</h2>
        <a href="/">Go Back</a>
        """

    except (ValueError, KeyError):
        return """
        <h2>Invalid Input! Please enter valid numeric values.</h2>
        <a href="/">Go Back</a>
        """

if __name__ == '__main__':
    app.run(debug=False)
