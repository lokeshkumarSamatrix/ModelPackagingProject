# import the required library

from flask import Flask , request ,jsonify
import mlflow.sklearn
import pandas as pd

# load the trained model

model=mlflow.sklearn.load_model("model_rf")

# Initilize the flask app

app=Flask(__name__) # create a intance of flask app

# define the route for the predictions (API endpoint)

@app.route("/predict",methods=["POST"])
def predict():
    # get the input data from the request
    data=request.get_json(force=True)
    input_df=pd.DataFrame([data])
    # make predictions using the loaded model
    prediction=model.predict(input_df)[0]
    return jsonify({"prediction":int(prediction)})


@app.route('/')
def home():
    return "Api is working"

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)