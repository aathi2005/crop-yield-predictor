import pandas as pd
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Load crop data from a CSV file
def load_crop_data():
    df = pd.read_csv('crop_data.csv')
    crop_data = {}
    for index, row in df.iterrows():
        crop_data[row['crop'].lower()] = {
            'soil': row['soil'],
            'locations': row['locations'].split(', '),
            'temperature': row['temperature'],
            'season': row['season']
        }
    return crop_data

# Load the crop data once at startup
crop_data = load_crop_data()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    crop = data.get('crop').lower()
    print(f"Received crop: {crop}")  # Debugging line
    prediction = crop_data.get(crop)

    if prediction:
        print(f"Prediction found: {prediction}")  # Debugging line
        return jsonify(prediction)
    else:
        print("Crop not found!")  # Debugging line
        return jsonify({"error": "Crop not found!"}), 404

if __name__ == '__main__':
    app.run(debug=True)
