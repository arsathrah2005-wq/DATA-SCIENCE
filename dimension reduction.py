# from sklearn.decomposition import PCA
# from sklearn.preprocessing import StandardScaler
# import pandas as pd
# import matplotlib.pyplot as plt

# df=pd.read_csv(r"D:\Arsath Rahman\dataset\dim_reduction_dataset.csv")
# X=df.drop(columns=["target"])
# print(X)

# xs=StandardScaler().fit_transform(X)
# print(xs)

# pca=PCA(n_components=2)
# xp=pca.fit_transform(xs)
# print(xp)

# plt.scatter(xp[:,0],xp[:,1])
# plt.show() 


# #practice dimension reduction
# from sklearn.decomposition import PCA
# from sklearn.preprocessing import StandardScaler
# import pandas as pd
# import matplotlib.pyplot as plt

# df = pd.read_csv(r"D:\Arsath Rahman\dataset\hospital.csv")

# X = df.select_dtypes(include="number")   
# print(X.columns.tolist())

# xs = StandardScaler().fit_transform(X)

# pca = PCA(n_components=2)
# xp = pca.fit_transform(xs)
# print("Explained variance:", pca.explained_variance_ratio_)

# plt.scatter(xp[:, 0], xp[:, 1], alpha=0.5)
# plt.xlabel("PC1")
# plt.ylabel("PC2")
# plt.show()


# #practice dimension reduction

# from sklearn.decomposition import PCA
# from sklearn.preprocessing import StandardScaler
# import pandas as pd
# import matplotlib.pyplot as plt

# df = pd.read_csv(r"D:\Arsath Rahman\dataset\College.csv")
# df.columns = df.columns.str.strip()

# X = df.drop(columns=["District", "University Name", "College Name",
#                      "Address", "Website", "Unnamed: 12", "Specialised in"])

# X["Upload Year"] = pd.to_numeric(X["Upload Year"], errors="coerce")

# num_cols = X.select_dtypes(include="number").columns
# X[num_cols] = X[num_cols].fillna(X[num_cols].median())

# cat_cols = X.select_dtypes(exclude="number").columns
# X[cat_cols] = X[cat_cols].fillna("Unknown").apply(lambda s: s.str.strip())

# X = pd.get_dummies(X, columns=cat_cols, dtype=float)
# print(X.shape)

# xs = StandardScaler().fit_transform(X)
# print(xs)

# pca = PCA(n_components=2)
# xp = pca.fit_transform(xs)
# print(xp)
# print("Explained variance:", pca.explained_variance_ratio_)

# plt.scatter(xp[:, 0], xp[:, 1], alpha=0.3, s=5)
# plt.xlabel("PC1")
# plt.ylabel("PC2")
# plt.show()

