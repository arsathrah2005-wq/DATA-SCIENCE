#kurtosis
import pandas as pd
from scipy.stats import kurtosis
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/hospital.csv")
numdata=data.select_dtypes(include=["number"])
kurt=numdata.apply(kurtosis)
for col,k in kurt.items():
    if k>3:
        print(col,"this is heavy tails")
    elif k<3:
        print(col,"this is light tails")
    else:
        print(col,"normal tails") 



#kurtosis
import pandas as pd
from scipy.stats import kurtosis
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/supermarket.csv")
numdata=data.select_dtypes(include=["number"])
kurt=numdata.apply(kurtosis)
for col,k in kurt.items():
    if k>3:
        print(col,"this is heavy tails")
    elif k<3:
        print(col,"this is light tails")
    else:
        print(col,"normal tails") 



#kurtosis
import pandas as pd
from scipy.stats import kurtosis
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/supermarket_transactions.csv")
numdata=data.select_dtypes(include=["number"])
kurt=numdata.apply(kurtosis)
for col,k in kurt.items():
    if k>3:
        print(col,"this is heavy tails")
    elif k<3:
        print(col,"this is light tails")
    else:
        print(col,"normal tails") 



#kurtosis
import pandas as pd
from scipy.stats import kurtosis
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/employee_supervised_dataset.csv")
numdata=data.select_dtypes(include=["number"])
kurt=numdata.apply(kurtosis)
for col,k in kurt.items():
    if k>3:
        print(col,"this is heavy tails")
    elif k<3:
        print(col,"this is light tails")
    else:
        print(col,"normal tails") 



#kurtosis
import pandas as pd
from scipy.stats import kurtosis
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/time_series_dataset.csv")
numdata=data.select_dtypes(include=["number"])
kurt=numdata.apply(kurtosis)
for col,k in kurt.items():
    if k>3:
        print(col,"this is heavy tails")
    elif k<3:
        print(col,"this is light tails")
    else:
        print(col,"normal tails") 



##demo kurtosis
import pandas as pd
from scipy.stats import kurtosis
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/skew_dataset.csv")
numdata=data.select_dtypes(include=["number"])
kurt=numdata.apply(kurtosis)
for col,k in kurt.items():
    if k>3:
        print(col,"this is heavy tails")
    elif k<3:
        print(col,"this is light tails")
    else:
        print(col,"normal tails") 