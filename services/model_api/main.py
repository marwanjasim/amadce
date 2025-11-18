
from flask import Flask, jsonify
app = Flask(__name__)
@app.route('/predict')
def predict():
    return jsonify({"stage":"recon","confidence":0.42})
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
