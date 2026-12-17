# #nlp and wordcloud
# import pandas as pd
# import matplotlib.pyplot as plt
# from wordcloud import WordCloud
# import nltk
# import string
# from nltk.corpus import stopwords

# nltk.download("stopwords")

# df=pd.read_csv("dataset/yelp.csv")

# def clean_text(text):
#     text = text.lower()
#     text = text.translate(str.maketrans('', '', string.punctuation))  # Remove punctuation
#     tokens = text.split()
#     tokens = [word for word in tokens if word not in stopwords.words('english')]  # Remove stopwords
#     return " ".join(tokens)

# # Apply to DataFrame
# df['CleanText'] = df['review_text'].apply(clean_text)
# print(df['CleanText'])

# fake=" ".join(df[df["Label"]==0]["CleanText"])
# Real=" ".join(df[df["Label"]==1]["CleanText"])

# fakewc=WordCloud(width=800,height=400,background_color="black",colormap="Reds").generate(fake)
# realwc=WordCloud(width=800,height=400,background_color="white",colormap="Reds").generate(Real)

# plt.subplot(1,2,1)
# plt.imshow(fakewc)
# plt.subplot(1,2,2)
# plt.imshow(realwc)
# plt.tight_layout()
# plt.show()

# # #demo
# # #nlp and wordcloud
# import pandas as pd
# import matplotlib.pyplot as plt
# from wordcloud import WordCloud
# import nltk
# import string
# from nltk.corpus import stopwords

# nltk.download("stopwords")

# df=pd.read_csv("dataset/product_reviews.csv")

# def clean_text(text):
#     text = text.lower()
#     text = text.translate(str.maketrans('', '', string.punctuation))  # Remove punctuation
#     tokens = text.split()
#     tokens = [word for word in tokens if word not in stopwords.words('english')]  # Remove stopwords
#     return " ".join(tokens)

# # Apply to DataFrame
# df['CleanText'] = df['review_text'].apply(clean_text)
# print(df['CleanText'])

# fake=" ".join(df[df["Label"]==0]["CleanText"])
# Real=" ".join(df[df["Label"]==1]["CleanText"])

# fakewc=WordCloud(width=800,height=400,background_color="black",colormap="Reds").generate(fake)
# realwc=WordCloud(width=800,height=400,background_color="white",colormap="Reds").generate(Real)

# plt.subplot(1,2,1)
# plt.imshow(fakewc)
# plt.subplot(1,2,2)
# plt.imshow(realwc)
# plt.tight_layout()
# plt.show()


# #demo
# #nlp and wordcloud
import string

import matplotlib.pyplot as plt
import nltk
import pandas as pd
from nltk.corpus import stopwords
from wordcloud import WordCloud

nltk.download("stopwords")
df = pd.read_csv("dataset/Msg_pos_and_neg.csv")
neg_reviews = df["negative"].dropna().astype(str)
pos_reviews = df["positive"].dropna().astype(str)
pos_reviews = pos_reviews[pos_reviews.str.strip().str.lower() != "positive"]

print("Negative reviews:", len(neg_reviews))
print("Positive reviews:", len(pos_reviews))

stop_words = set(stopwords.words("english"))  


def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    tokens = [w for w in text.split() if w not in stop_words]
    return " ".join(tokens)


neg_clean = neg_reviews.apply(clean_text)
pos_clean = pos_reviews.apply(clean_text)

print(neg_clean.head())
print(pos_clean.head())

negative_text = " ".join(neg_clean)
positive_text = " ".join(pos_clean)

neg_wc = WordCloud(
    width=800, height=400, background_color="black", colormap="Reds"
).generate(negative_text)

pos_wc = WordCloud(
    width=800, height=400, background_color="white", colormap="Greens"
).generate(positive_text)

plt.figure(figsize=(14, 6))

plt.subplot(1, 2, 1)
plt.imshow(neg_wc, interpolation="bilinear")
plt.title("Negative Reviews")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(pos_wc, interpolation="bilinear")
plt.title("Positive Reviews")
plt.axis("off")

plt.tight_layout()
plt.show()


