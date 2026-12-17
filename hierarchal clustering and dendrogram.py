# #Hierarchal clustering =>  unsupervised learning

# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.preprocessing import StandardScaler
# from scipy.cluster.hierarchy import dendrogram,linkage

# data=pd.read_csv("dataset/employee_unsupervised_dataset.csv")       
# X=data.drop(["EmployeeID","Department"],axis=1)
# print(X)
# scaler=StandardScaler()
# X_scaled=scaler.fit_transform(X)
# print(X_scaled)
# linked=linkage(X_scaled,method="ward")

# dendrogram(linked,orientation="top",distance_sort="descending")
# plt.show()


#practice
#Hierarchal clustering =>  unsupervised learning

# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.preprocessing import StandardScaler
# from scipy.cluster.hierarchy import dendrogram, linkage

# data = pd.read_csv("dataset/employee_supervised_dataset.csv")

# X = data.drop(columns=["EmployeeID", "Department"], errors="ignore")


# X = pd.get_dummies(X, drop_first=True)

# X = X.fillna(X.mean())

# print(X)
# scaler = StandardScaler()
# X_scaled = scaler.fit_transform(X)
# print(X_scaled)

# linked = linkage(X_scaled, method="ward")

# plt.figure(figsize=(12, 6))
# dendrogram(
#     linked,
#     orientation="top",
#     distance_sort="descending",
#     truncate_mode="lastp", 
#     p=30,
#     show_leaf_counts=True
# )
# plt.title("Employee Hierarchical Clustering Dendrogram")
# plt.xlabel("Cluster (number of employees)")
# plt.ylabel("Distance")
# plt.show()

#practic supermarket

# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.preprocessing import StandardScaler
# from scipy.cluster.hierarchy import dendrogram, linkage

# data = pd.read_csv("dataset/supermarket.csv")

# X = data.drop(columns=["Invoice ID", "Product line"], errors="ignore")


# X = pd.get_dummies(X, drop_first=True)

# X = X.fillna(X.mean())

# print(X)
# scaler = StandardScaler()
# X_scaled = scaler.fit_transform(X)
# print(X_scaled)

# linked = linkage(X_scaled, method="ward")

# plt.figure(figsize=(12, 6))
# dendrogram(
#     linked,
#     orientation="top",
#     distance_sort="descending",
#     truncate_mode="lastp", 
#     p=30,
#     show_leaf_counts=True
# )
# plt.title("supermarket Hierarchical Clustering Dendrogram")
# plt.xlabel("Cluster (number of employees)")
# plt.ylabel("Distance")
# plt.show()

# practice hospital

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import dendrogram, linkage

data = pd.read_csv("dataset/hospital.csv")

X = data.drop(columns=["Facility.Name", "Facility.Type"], errors="ignore")


X = pd.get_dummies(X, drop_first=True)

X = X.fillna(X.mean())

print(X)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print(X_scaled)

linked = linkage(X_scaled, method="ward")

plt.figure(figsize=(12, 6))
dendrogram(
    linked,
    orientation="top",
    distance_sort="descending",
    truncate_mode="lastp", 
    p=30,
    show_leaf_counts=True
)
plt.title("Hospital Hierarchical Clustering Dendrogram")
plt.xlabel("Cluster (number of employees)")
plt.ylabel("Distance")
plt.show()