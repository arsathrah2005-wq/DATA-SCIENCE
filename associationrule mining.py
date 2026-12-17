# # Association rule mining
# import pandas as pd
# from mlxtend.preprocessing import TransactionEncoder
# from mlxtend.frequent_patterns import apriori,association_rules

# df=pd.read_csv(r"D:\Arsath Rahman\dataset\supermarket_transactions.csv")
# print(df)
# transactions=df["Items"].apply(lambda x:x.split(","))
# print(transactions)


# te=TransactionEncoder()
# te_data=te.fit_transform(transactions)
# df_encoded=pd.DataFrame(te_data,columns=te.columns_)
# print(df_encoded)

# freq=apriori(df_encoded,min_support=0.05,use_colnames=True)
# rule=association_rules(freq,metric="lift",min_threshold=1)

# print(rule[["antecedents","consequents","support","confidence","lift"]]
#       .sort_values(by="lift",ascending=False).head(10))



# Association rule mining - College dataset
# import pandas as pd
# from mlxtend.preprocessing import TransactionEncoder
# from mlxtend.frequent_patterns import apriori, association_rules

# # 1. Load data
# df = pd.read_csv(r"D:\Arsath Rahman\dataset\College.csv")
# df.columns = df.columns.str.strip()      # removes the hidden newline in 'Year of Establishment\n'

# # 2. Choose the categorical columns to use as "items"
# cols = ["State", "University Type", "College Type",
#         "Management", "Specialised in", "Location"]
# df = df[cols].dropna()
# print(df)

# # 3. Each college = one transaction, e.g. ["State=Tamil Nadu", "Location=Urban", ...]
# transactions = df.apply(
#     lambda row: [f"{c}={str(row[c]).strip()}" for c in cols], axis=1
# )
# print(transactions)

# # 4. One-hot encode the transactions
# te = TransactionEncoder()
# te_data = te.fit_transform(transactions.tolist())
# df_encoded = pd.DataFrame(te_data, columns=te.columns_)
# print(df_encoded)

# # 5. Frequent itemsets and association rules
# freq = apriori(df_encoded, min_support=0.05, use_colnames=True)
# rule = association_rules(freq, metric="lift", min_threshold=1)

# # 6. Top 10 rules by lift
# print(rule[["antecedents", "consequents", "support", "confidence", "lift"]]
#       .sort_values(by="lift", ascending=False).head(10))

#practice

# Association rule mining - Amazon electronics
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

df = pd.read_csv(r"D:\Arsath Rahman\dataset\amazon_transactions.csv")
print(df)
transactions = df["Items"].apply(lambda x: x.split(","))
print(transactions)

te = TransactionEncoder()
te_data = te.fit_transform(transactions)
df_encoded = pd.DataFrame(te_data, columns=te.columns_)
print(df_encoded)

freq = apriori(df_encoded, min_support=0.05, use_colnames=True)
rule = association_rules(freq, metric="lift", min_threshold=1)

print(rule[["antecedents", "consequents", "support", "confidence", "lift"]]
      .sort_values(by="lift", ascending=False).head(10))