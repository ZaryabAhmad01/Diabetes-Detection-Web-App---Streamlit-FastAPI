from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel , Field
from typing import Annotated
import pandas as pd
from joblib import load

try:
    model=load("diabetes_model.joblib")
    scale=load("scaler.joblib")
    print("succesfully model and scale is loaded ")
except Exception as e:
    print(f"model and scale is not loaded {e}")
    model=None
    scale=None


app=FastAPI()
# gender	age	hypertension	heart_disease	bmi	HbA1c_level	blood_glucose_level
# pydantic create
class user_input(BaseModel):
    gender:Annotated[int,Field(...,description="0 is select for female and 1 is for male")]
    age:Annotated[float,Field(...,gt=0.0,le=120.0,description="plese enter your age ")]
    hypertension:Annotated[int,Field(...,description="0= No hypertension (normal blood pressure,1 = Has hypertension")]
    heart_disease:Annotated[int,Field(...,description=" 0 = No heart disease ,1 = Has heart disease")]
    bmi:Annotated[float,Field(...,gt=5.0,le=99.9,description="how manay your bmi score example like 77.7")]
    HbA1c_level:Annotated[float,Field(..., gt=1.0,le=10.0,description="Average blood sugar over 3 months example 5.5")]
    blood_glucose_level:Annotated[int,Field(...,gt=50, le=300,description="example 120")]


@app.post("/predict")
def paitient(data:user_input):
    if model is  None or  scale is  None:
        return JSONResponse(status_code=500,content={"error":"model and scale is not loaded"})
    

    user_data=pd.DataFrame([[data.gender,
                             data.age,
                             data.hypertension,
                             data.heart_disease,
                             data.bmi,
                             data.HbA1c_level,
                             data.blood_glucose_level
                             ]],
                             columns=["gender","age","hypertension","heart_disease"	,"bmi"	,"HbA1c_level", "blood_glucose_level"]
                             )
    # make prediction
    try:
        scaleing=scale.transform(user_data)
        scaleing_df=pd.DataFrame(scaleing,columns=["gender","age","hypertension","heart_disease"	,"bmi"	,"HbA1c_level", "blood_glucose_level"])
        pedict=model.predict(scaleing_df)
        prediction_label= "The patient has diabetes" if pedict==1 else "The patient does not have diabetes"
        return JSONResponse(status_code=200,content={"prediction_label":prediction_label})
    except Exception as e:
        return JSONResponse(status_code=500,content={"server error":f"prediction is fail {e}"})
    






# 0 is female 1 is male
# 1 → The patient has diabetes.

# 0 → The patient does not have diabetes

# 0 = No hypertension (normal blood pressure)

# 1 = Has hypertension (persistently elevated blood pressure)

# 0 = No heart disease

# 1 = Has heart disease

