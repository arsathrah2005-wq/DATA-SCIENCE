# import pandas as pd
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder
# from sklearn.naive_bayes import GaussianNB
# from sklearn.metrics import accuracy_score

# df=pd.read_csv("dataset/employee_supervised_dataset.csv")
# df_encode=df.copy()
# print(df_encode)
# le=LabelEncoder()
# df_encode["Department"]=le.fit_transform(df_encode["Department"])
# print(df_encode)
# df_encode["Attrition"]=le.fit_transform(df_encode["Attrition"])
# print(df_encode)

# X=df_encode.drop(["EmployeeID","Attrition"],axis=1)
# y=df_encode["Attrition"]
# X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
# model = GaussianNB()                                   
# model.fit(X_train,y_train)
# y_pred=model.predict(X_test)
# accuracy=accuracy_score(y_test,y_pred)
# print(accuracy)



# #practice class 7


# import pandas as pd
# import numpy as np
# from sklearn.preprocessing import LabelEncoder, StandardScaler
# from sklearn.cluster import KMeans
# from sklearn.metrics import silhouette_score

# df = pd.read_csv("dataset/employee_unsupervised_dataset.csv")
# print("Original Dataset:")
# print(df.head())
# df_encode = df.copy()
# le = LabelEncoder()
# df_encode["Department"] = le.fit_transform(df_encode["Department"])
# print("\nEncoded Dataset:")
# print(df_encode.head())
# X = df_encode.drop(["EmployeeID"], axis=1)
# scaler = StandardScaler()
# X_scaled = scaler.fit_transform(X)
# model = KMeans(n_clusters=3, random_state=42, n_init=10)
# df_encode["Cluster"] = model.fit_predict(X_scaled)
# print("\nEmployee Clustering Results:")
# print(df_encode[["EmployeeID", "Department", "Salary", "Cluster"]])
# score = silhouette_score(X_scaled, df_encode["Cluster"])
# print("\nSilhouette Score:", score)
# df_encode.to_csv("employee_clustering_results.csv", index=False)
# print("\nResults saved successfully!")



# #practice 

# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder
# from sklearn.naive_bayes import GaussianNB
# from sklearn.metrics import accuracy_score

# df = pd.read_csv("dataset/hospital.csv")
# df_encode = df.copy()
# print(df_encode.head())
# le = LabelEncoder()
# for col in df_encode.select_dtypes(include=["object"]).columns:
#     df_encode[col] = le.fit_transform(df_encode[col].astype(str))
# print(df_encode.head())
# X = df_encode.drop(["Facility.Name", "Facility.Type"], axis=1)
# y = df_encode["Facility.Type"]
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )
# model = GaussianNB()
# model.fit(X_train, y_train)
# y_pred = model.predict(X_test)
# accuracy = accuracy_score(y_test, y_pred)
# print("Accuracy:", accuracy)


# #practice studendent

# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder
# from sklearn.naive_bayes import GaussianNB
# from sklearn.metrics import accuracy_score

# df = pd.read_csv("dataset/student_details.csv")
# df_encode = df.copy()
# print(df_encode.head())
# le = LabelEncoder()
# for col in df_encode.select_dtypes(include=["object"]).columns:
#     df_encode[col] = le.fit_transform(df_encode[col].astype(str))
# print(df_encode.head())
# X = df_encode.drop(["Name", "Gender"], axis=1)
# y = df_encode["Gender"]
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )
# model = GaussianNB()
# model.fit(X_train, y_train)
# y_pred = model.predict(X_test)
# accuracy = accuracy_score(y_test, y_pred)
# print("Accuracy:", accuracy)



# #practice studendent big details

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

df = pd.read_csv("dataset/student_details_big.csv")
df_encode = df.copy()
print(df_encode.head())
le = LabelEncoder()
for col in df_encode.select_dtypes(include=["object"]).columns:
    df_encode[col] = le.fit_transform(df_encode[col].astype(str))
print(df_encode.head())
X = df_encode.drop(["Name", "Gender","City","Course","Department"], axis=1)
y = df_encode["Department"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = GaussianNB()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

