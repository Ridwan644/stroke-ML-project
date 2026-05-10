
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler,LabelEncoder
from sklearn.model_selection import train_test_split,cross_val_score
from sklearn.tree import DecisionTreeRegressor,DecisionTreeClassifier

import numpy as np 
import pandas as pd 
import sqlite3

conn = sqlite3.connect("stroke.db") 
cursor = conn.cursor() 

#this reads the data from the SQL database (sqlite) and stores it in a DataFrame 
df = pd.read_sql("SELECT * FROM patients", sqlite3.connect("stroke.db"))
print('Missing values: ',sum(df.isnull().sum()))

#creates a pipeline that first scales the data, 
#then runs a Decision Tree. 
#ranodm_state=42 makes results reporducibel 

#add a new column which is called bmi imputed, 
df["bmi_imputed"] = 0 

if sum(df.isnull().sum()) > 0: 
    DT_bmi_pipe = Pipeline( steps=[ 
                               ('scale',StandardScaler()),
                               ('lr',DecisionTreeRegressor(random_state=42))
                              ])

    #selects the three relevant columns into a new dataframe
    #.copy() prevents changes from affecting the original df 
    X = df[['age','gender','bmi']].copy()

    #converts gender text to numbers 
    #since ML models requirem numeric input 
    X.gender = X.gender.replace({'Male':0,'Female':1,'Other':-1}).astype(np.uint8)

    #a vraible which holds all rows where BMI is null-these are the rows need to predict 
    Missing = X[X.bmi.isna()]

    #keeps only rows where BMI is not null, these will be used for training ~means not 
    X = X[~X.bmi.isna()]

    
    #removes the bmi column X and saves it as Y. 
    #now x only has age and gender 
    #and y has the bmi values to predict 
    Y = X.pop('bmi')

    #trains the pipeline on the known data 
    #learns the relationship between age/gender and BMI 
    DT_bmi_pipe.fit(X,Y)

    #predicts BMI for missing rows only age and gender 
    #wraps the result in a Series with the orignal index so we know which rows the prediciton belongs t o
    predicted_bmi = pd.Series(DT_bmi_pipe.predict(Missing[['age','gender']]),index=Missing.index)

    #shows where the BMI imputed values are changed 
    df.loc[Missing.index,'bmi_imputed'] = 1 
    
    #writes the predicted BMI values back to the oringal dataframe, at exaclty the rows that had nulsl 
    df.loc[Missing.index,'bmi'] = predicted_bmi
    
    print(predicted_bmi) 

else: 
    print ('No missing values to predict') 


print('Missing values: ',sum(df.isnull().sum()))

df.to_sql('patients', conn, if_exists = 'replace', index=False)

cursor.execute(
    '''
        SELECT id,bmi,bmi_imputed FROM patients where bmi_imputed = 1; 
    '''
)

results = cursor.fetchall() 
print(results) 