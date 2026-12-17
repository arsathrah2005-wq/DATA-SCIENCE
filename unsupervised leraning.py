# # Clustering =>  unsupervised  learing

# import pandas as pd
# from sklearn.cluster import KMeans
# from sklearn.preprocessing import StandardScaler
# import matplotlib.pyplot as plt

# data=pd.read_csv("dataset/employee_unsupervised_dataset.csv")
 
# X=data.drop(["EmployeeID","Department"],axis=1)
# print(X)
# scaler=StandardScaler()
# Xs=scaler.fit_transform(X)
# print(Xs)
# kmean=KMeans(n_clusters=5,random_state=42)
# data["cluster"]=kmean.fit_predict(Xs)
# print(data)

# plt.scatter(data["Age"],data["Salary"],c=data["cluster"],cmap="Set1",s=200,edgecolors="k")
# plt.colorbar(label="Cluster")
# plt.show() 


# #practice

# import pandas as pd
# from sklearn.cluster import KMeans
# from sklearn.preprocessing import StandardScaler
# import matplotlib.pyplot as plt

# # Load data
# data = pd.read_csv("dataset/employee_supervised_dataset.csv")

# print(data.dtypes)
# print(data.isnull().sum())

# X = data.drop(columns=["EmployeeID", "Department"], errors="ignore")
# X = pd.get_dummies(X, drop_first=True)
# X = X.fillna(X.mean())
# print(X)

# scaler = StandardScaler()
# Xs = scaler.fit_transform(X)
# print(Xs)

# kmean = KMeans(n_clusters=5, random_state=42, n_init=10)
# data["cluster"] = kmean.fit_predict(Xs)
# print(data)

# plt.figure(figsize=(8, 6))
# plt.scatter(data["Age"], data["Salary"], c=data["cluster"],
#             cmap="Set1", s=200, edgecolors="k")
# plt.colorbar(label="Cluster")
# plt.xlabel("Age")
# plt.ylabel("Salary")
# plt.title("Employee Clusters")
# plt.show()


# #practice

# import pandas as pd
# from sklearn.cluster import KMeans
# from sklearn.preprocessing import StandardScaler
# import matplotlib.pyplot as plt

# # Load data
# data = pd.read_csv("dataset/hospital.csv")

# print(data.dtypes)
# print(data.isnull().sum())

# X = data.drop(columns=["Facility.Name", "Facility.Type"], errors="ignore")
# X = pd.get_dummies(X, drop_first=True)
# X = X.fillna(X.mean())
# print(X)

# scaler = StandardScaler()
# Xs = scaler.fit_transform(X)
# print(Xs)

# kmean = KMeans(n_clusters=5, random_state=42, n_init=10)
# data["cluster"] = kmean.fit_predict(Xs)
# print(data)

# plt.figure(figsize=(8, 6))
# plt.scatter(data["Facility.City"], data["Procedure.Heart Attack.Cost"], c=data["cluster"],
#             cmap="Set1", s=200, edgecolors="k")
# plt.colorbar(label="Cluster")
# plt.xlabel("Facility.City")
# plt.ylabel("Procedure.Heart Attack.Cost")
# plt.title("Hospital Clusters")
# plt.show()


#practice

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("dataset/supermarket.csv")

print(data.dtypes)
print(data.isnull().sum())

X = data.drop(columns=["Invoice ID", "Product line"], errors="ignore")
X = pd.get_dummies(X, drop_first=True)
X = X.fillna(X.mean())
print(X)

scaler = StandardScaler()
Xs = scaler.fit_transform(X)
print(Xs)

kmean = KMeans(n_clusters=5, random_state=42, n_init=10)
data["cluster"] = kmean.fit_predict(Xs)
print(data)

plt.figure(figsize=(8, 6))
plt.scatter(data["City"], data["Customer type"], c=data["cluster"],
            cmap="Set1", s=200, edgecolors="k")
plt.colorbar(label="Cluster")
plt.xlabel("City")
plt.ylabel("Customer type")
plt.title("Supermarket Clusters")
plt.show()