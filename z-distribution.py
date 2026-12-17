# # z-distribution

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/supermarket.csv")
total=data["Total"]
mean=total.mean()
std=total.std()
data["z-distri"]=(total-mean)/std
print(mean,std,total,data["z-distri"],sep="\n")
plt.subplot(1,2,1)
sns.histplot(total,kde=True,color="skyblue")
plt.subplot(1,2,2)
sns.histplot(data["z-distri"],kde=True,color="red")
plt.show() 

# # z-distribution

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/employee_supervised_dataset.csv")
total=data["Salary"]
mean=total.mean()
std=total.std()
data["z-distri"]=(total-mean)/std
print(mean,std,total,data["z-distri"],sep="\n")
plt.subplot(1,2,1)
sns.histplot(total,kde=True,color="skyblue")
plt.subplot(1,2,2)
sns.histplot(data["z-distri"],kde=True,color="red")
plt.show() 


# #practice z-distribution

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/employee_unsupervised_dataset.csv")
total=data["Salary"]
mean=total.mean()
std=total.std()
data["z-distri"]=(total-mean)/std
print(mean,std,total,data["z-distri"],sep="\n")
plt.subplot(1,2,1)
sns.histplot(total,kde=True,color="skyblue")
plt.subplot(1,2,2)
sns.histplot(data["z-distri"],kde=True,color="red")
plt.show() 

# #practice z-distribution

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/skew_dataset.csv")
total=data["Salary"]
mean=total.mean()
std=total.std()
data["z-distri"]=(total-mean)/std
print(mean,std,total,data["z-distri"],sep="\n")
plt.subplot(1,2,1)
sns.histplot(total,kde=True,color="skyblue")
plt.subplot(1,2,2)
sns.histplot(data["z-distri"],kde=True,color="red")
plt.show() 



# z-distribution

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/dim_reduction_dataset.csv")
total=data["feature_0"]
mean=total.mean()
std=total.std()
data["z-distri"]=(total-mean)/std
print(mean,std,total,data["z-distri"],sep="\n")
plt.subplot(1,2,1)
sns.histplot(total,kde=True,color="skyblue")
plt.subplot(1,2,2)
sns.histplot(data["z-distri"],kde=True,color="red")
plt.show() 
