# #Supervised Learning
# #Random Forest

# import pandas as pd
# from sklearn.linear_model import LinearRegression
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import mean_squared_error
# df=pd.read_csv("dataset/employee_supervised_dataset.csv")
# X=df[["Age","EducationLevel","YearsAtCompany","JobSatisfaction","WorkLifeBalance"]]
# y=df["Salary"]
# X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
# model=LinearRegression()
# model.fit(X_train,y_train)
# y_pred=model.predict(X_test)
# print(y_test,y_pred)
# print(mean_squared_error(y_test,y_pred)) 

# #practice
# #Supervised Learning
# #Random Forest

# import pandas as pd
# from sklearn.linear_model import LinearRegression
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import mean_squared_error
# df=pd.read_csv("dataset/employee_unsupervised_dataset.csv")
# X=df[["Age","EducationLevel","YearsAtCompany","JobSatisfaction","WorkLifeBalance"]]
# y=df["Salary"]
# X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
# model=LinearRegression()
# model.fit(X_train,y_train)
# y_pred=model.predict(X_test)
# print(y_test,y_pred)
# print(mean_squared_error(y_test,y_pred)) 


# #practice
# #Supervised Learning
# #Random Forest

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline

df = pd.read_csv("dataset/student_details.csv")
df.columns = df.columns.str.strip()
features = ["Age", "Tamil", "English", "Maths", "Science",
            "Social_Science", "Attendance_Percent"]
X = df[features].apply(pd.to_numeric, errors="coerce")
y = pd.to_numeric(df["Class"], errors="coerce")
mask = y.notna()
X, y = X[mask], y[mask]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
model = make_pipeline(
    SimpleImputer(strategy="mean"),
    RandomForestRegressor(n_estimators=100, random_state=42)
)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("Actual Values:", y_test.tolist())
print("Predicted Values:", y_pred.round(2))
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))
