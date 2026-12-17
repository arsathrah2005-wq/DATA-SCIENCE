# #normal distribution [mean==median==mode]

import pandas as pd
from scipy.stats import skew
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/employee_supervised_dataset.csv")
numdata=data.select_dtypes(include=["number"])
skewness=numdata.apply(skew)
print(skewness)
for col,skews in skewness.items():
    if skews>0:
      print(f"{col} is a positive skewed")
    elif skews<0:
       print(f"{col} is a negative skewed")
    else:
       print(f"{col} is normally distributted")
sns.barplot(x=skewness.index,y=skewness.values,palette="coolwarm")
plt.show() 



# #skewness
import pandas as pd
from scipy.stats import skew
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/supermarket.csv")
numdata=data.select_dtypes(include=["number"])
skewness=numdata.apply(skew)
print(skewness)
for col,skews in skewness.items():
    if skews>0:
      print(f"{col} is a positive skewed")
    elif skews<0:
       print(f"{col} is a negative skewed")
    else:
       print(f"{col} is normally distributted")
sns.barplot(x=skewness.index,y=skewness.values,palette="coolwarm")
plt.show() 



#skewness
import pandas as pd
from scipy.stats import skew
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/time_series_data.csv")
numdata=data.select_dtypes(include=["number"])
skewness=numdata.apply(skew)
print(skewness)
for col,skews in skewness.items():
    if skews>0:
      print(f"{col} is a positive skewed")
    elif skews<0:
       print(f"{col} is a negative skewed")
    else:
       print(f"{col} is normally distributted")
sns.barplot(x=skewness.index,y=skewness.values,palette="coolwarm")
plt.show() 



#skweness
import pandas as pd
from scipy.stats import skew
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/forecasting_dataset.csv")
numdata=data.select_dtypes(include=["number"])
skewness=numdata.apply(skew)
print(skewness)
for col,skews in skewness.items():
    if skews>0:
      print(f"{col} is a positive skewed")
    elif skews<0:
       print(f"{col} is a negative skewed")
    else:
       print(f"{col} is normally distributted")
sns.barplot(x=skewness.index,y=skewness.values,palette="coolwarm")
plt.show() 



# #skewness
import pandas as pd
from scipy.stats import skew
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/hospital.csv")
numdata=data.select_dtypes(include=["number"])
skewness=numdata.apply(skew)
print(skewness)
for col,skews in skewness.items():
    if skews>0:
      print(f"{col} is a positive skewed")
    elif skews<0:
       print(f"{col} is a negative skewed")
    else:
       print(f"{col} is normally distributted")
sns.barplot(x=skewness.index,y=skewness.values,palette="coolwarm")
plt.show() 



#skewness
import pandas as pd
from scipy.stats import skew
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/supermarket_transactions.csv")
numdata=data.select_dtypes(include=["number"])
skewness=numdata.apply(skew)
print(skewness)
for col,skews in skewness.items():
    if skews>0:
      print(f"{col} is a positive skewed")
    elif skews<0:
       print(f"{col} is a negative skewed")
    else:
       print(f"{col} is normally distributted")
sns.barplot(x=skewness.index,y=skewness.values,palette="coolwarm")
plt.show() 



# #demo skewness
import pandas as pd
from scipy.stats import skew
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("dataset/skew_dataset.csv")
numdata=data.select_dtypes(include=["number"])
skewness=numdata.apply(skew)
print(skewness)
for col,skews in skewness.items():
    if skews>0:
      print(f"{col} is a positive skewed")
    elif skews<0:
       print(f"{col} is a negative skewed")
    else:
       print(f"{col} is normally distributted")
sns.barplot(x=skewness.index,y=skewness.values,palette="coolwarm")
plt.show() 
