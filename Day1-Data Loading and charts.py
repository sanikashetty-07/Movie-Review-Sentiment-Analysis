#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# In[2]:


df=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive (1).zip")


# In[3]:


df.head()


# In[4]:


df.shape


# In[12]:


df.info()


# df.describe()

# In[6]:


import matplotlib.pyplot as plt
import seaborn as sns
plt.figure(figsize=(8,5))

sns.countplot(data=df, x='sentiment')
plt.title("Distribution of movie review sentiments")
plt.xlabel("Sentiment")
plt.ylabel("No. of review")
plt.show()


# In[7]:


df['review_length'] = df['review'].apply(lambda x: len(x.split()))


# In[11]:


plt.figure(figsize=(8,5))

sns.histplot(df['review_length'])

plt.title("Distribution of Movie Review Length")
plt.xlabel("Number of Words")
plt.ylabel("Frequency")

plt.show()


# In[10]:


plt.figure(figsize=(7,5))

sns.boxplot(data=df, x='sentiment', y='review_length')

plt.title("Review Length by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Number of Words")

plt.show()


# In[ ]:




