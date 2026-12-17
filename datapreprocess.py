# data preprocess

import pandas as pd
from sklearn.preprocessing import * #scikit-learn

data=pd.read_csv("dataset/supermarket.csv")
data["Date"]=pd.to_datetime(data["Date"])
print(data["Date"])
data["Time"]=pd.to_datetime(data["Time"],format="%H:%M").dt.time
print(data["Time"])

#encode categorical columns to numeric

cat=["Branch","City","Customer type","Gender","Product line","Payment"]
label_encode=LabelEncoder()
for  c in cat:
    data[c]=label_encode.fit_transform(data[c])
    print(data[c])
num=["Unit price","Quantity","Tax 5%","Total","cogs","gross income","Rating"]
scaler=MinMaxScaler()
data[num]=scaler.fit_transform(data[num])
print(data[num]) 


# practice data preprocess

import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler

data = pd.read_csv("dataset/employee_supervised_dataset.csv")
cat = ["Department", "Attrition"]

for c in cat:
    label_encoder = LabelEncoder()
    data[c] = label_encoder.fit_transform(data[c].astype(str))
    print(data[c])
num = [
    "EmployeeID",
    "Age",
    "EducationLevel",
    "Salary",
    "WorkLifeBalance"
]

scaler = MinMaxScaler()
data[num] = scaler.fit_transform(data[num])

print(data[num])
print(data.head())



# practice data preprocess

import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
data = pd.read_csv("dataset/employee_unsupervised_dataset.csv")
cat = ["Department"]

for c in cat:
    label_encoder = LabelEncoder()
    data[c] = label_encoder.fit_transform(data[c].astype(str))
    print(data[c])
num = [
    "EmployeeID",
    "Age",
    "EducationLevel",
    "YearsAtCompany",
    "Salary",
    "WorkLifeBalance"
]
scaler = MinMaxScaler()
data[num] = scaler.fit_transform(data[num])
print(data[num])
print(data.head())
