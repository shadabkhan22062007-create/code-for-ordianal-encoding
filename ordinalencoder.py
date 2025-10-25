import pandas as pd
import numpy as np
#importing required encoder
from sklearn.preprocessing import OrdinalEncoder
#creating data for this
d = {'sales': [100000,222000,1000000,522000,111111,222222,1111111,20000,75000,90000,1000000,10000],
'city': ['Tampa','Tampa','Orlando','Jacksonville','Miami','Jacksonville','Miami','Miami','Orlando','Orlando','Orlando','Orlando'],
'size': ['Small', 'Medium','Large','Large','Small','Medium','Large','Small','Medium','Medium','Medium','Small',]}
df = pd.DataFrame(data=d)
#printing first 5
df.head()
#getting all unique sizes
df['size'].unique()
sizes = ['Small', 'Medium', 'Large']
#making sizes to 1,2,3
enc = OrdinalEncoder(categories = [sizes])
Print(enc.fit_transform(df[['size']]))