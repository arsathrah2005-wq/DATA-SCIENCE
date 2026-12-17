# #linear regression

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

# #practice linear regression

# import pandas as pd
# from sklearn.linear_model import LinearRegression
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import mean_squared_error
# df = pd.read_csv("dataset/student_performance_linear_regression.csv")
# X = df[["StudyHours", "Attendance", "AssignmentScore",
#         "PreviousScore", "SleepHours"]]
# y = df["FinalScore"]
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )
# model = LinearRegression()
# model.fit(X_train, y_train)
# y_pred = model.predict(X_test)
# print("Actual Values:")
# print(y_test)
# print("Predicted Values:")
# print(y_pred)
# print("Mean Squared Error:")
# print(mean_squared_error(y_test, y_pred))



# practice linear regression

# import pandas as pd
# from sklearn.linear_model import LinearRegression
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import mean_squared_error

# df = pd.read_csv("dataset/college_placement_linear_regression.csv")
# X = df[["CGPA", "TenthPercentage", "TwelfthPercentage",
#         "AttendancePercentage", "Internships",
#         "Projects", "AptitudeScore"]]

# y = df["PlacementPackageLPA"]
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# model = LinearRegression()
# model.fit(X_train, y_train)
# y_pred = model.predict(X_test)
# print("Actual Package:")
# print(y_test)
# print("Predicted Package:")
# print(y_pred)
# print("Mean Squared Error:")
# print(mean_squared_error(y_test, y_pred))


#randomforest and linear reggression
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("dataset/college_placement_linear_regression.csv")
print(df.head())
X = df[["CGPA", "TenthPercentage", "TwelfthPercentage",
        "AttendancePercentage", "Internships",
        "Projects", "AptitudeScore"]]
y = df["PlacementPackageLPA"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)
lr_pred = lr_model.predict(X_test)
rf_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
print("\n--- Linear Regression ---")
print("Mean Squared Error:",
      mean_squared_error(y_test, lr_pred))
print("R2 Score:", r2_score(y_test, lr_pred))
print("\n--- Random Forest Regression ---")
print("Mean Squared Error:",
      mean_squared_error(y_test, rf_pred))
print("R2 Score:", r2_score(y_test, rf_pred))
result = pd.DataFrame({
    "Actual Package": y_test.values,
    "Linear Regression": lr_pred,
    "Random Forest": rf_pred
})
print("\n--- Model Comparison ---")
print(result)