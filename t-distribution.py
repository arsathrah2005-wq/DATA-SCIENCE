# # t-distribution

import pandas as pd
import numpy as np
from scipy import stats
data=pd.read_csv("dataset/data.csv")
data=data["Salary"]
mean=np.mean(data)
sem=stats.sem(data)
confidence=0.95
n=len(data)
tdis=stats.t.ppf((1+confidence)/2,df=n-1)
marginerror=tdis*sem
l=mean-marginerror
u=mean+marginerror
print(mean,sem,tdis,l,u,sep="\n")


# # t-distribution

import pandas as pd
import numpy as np
from scipy import stats
data=pd.read_csv("dataset/dim_reduction_dataset.csv")
data=data["feature_0"]
mean=np.mean(data)
sem=stats.sem(data)
confidence=0.95
n=len(data)
tdis=stats.t.ppf((1+confidence)/2,df=n-1)
marginerror=tdis*sem
l=mean-marginerror
u=mean+marginerror
print(mean,sem,tdis,l,u,sep="\n")


# # practice t-distribution

import pandas as pd
import numpy as np
from scipy import stats
data=pd.read_csv("dataset/dim_reduction_dataset.csv")
data=data["feature_1"]
mean=np.mean(data)
sem=stats.sem(data)
confidence=0.95
n=len(data)
tdis=stats.t.ppf((1+confidence)/2,df=n-1)
marginerror=tdis*sem
l=mean-marginerror
u=mean+marginerror
print(mean,sem,tdis,l,u,sep="\n")


# # practice t-distribution

import pandas as pd
import numpy as np
from scipy import stats
data=pd.read_csv("dataset/employee_supervised_dataset.csv")
data=data["Salary"]
mean=np.mean(data)
sem=stats.sem(data)
confidence=0.95
n=len(data)
tdis=stats.t.ppf((1+confidence)/2,df=n-1)
marginerror=tdis*sem
l=mean-marginerror
u=mean+marginerror
print(mean,sem,tdis,l,u,sep="\n")


# practice t-distribution

import pandas as pd
import numpy as np
from scipy import stats

data=pd.read_csv("dataset/employee_unsupervised_dataset.csv")
data=data["Salary"]
mean=np.mean(data)
sem=stats.sem(data)
confidence=0.95
n=len(data)
tdis=stats.t.ppf((1+confidence)/2,df=n-1)
marginerror=tdis*sem
l=mean-marginerror
u=mean+marginerror
print(mean,sem,tdis,l,u,sep="\n")
