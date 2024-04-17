import pandas as pd
import numpy as np

missing_values = ['-', 'NA']
df = pd.read_csv('iris_with_errors.csv', na_values=missing_values)

# a
print(df.isnull().sum())

# b
for column in df.loc[:, df.columns != 'variety']:
    df.loc[(df[column] > 15) | (df[column] <= 0), column] = df[column].median()

# c
print(df.loc[~df['variety'].isin(['Setosa', 'Versicolor', 'Virginica']), 'variety'])
df.loc[df['variety'] == 'setosa', 'variety'] = 'Setosa'
df.loc[df['variety'] == 'virginica', 'variety'] = 'Virginica'
df.loc[df['variety'] == 'Versicolour', 'variety'] = 'Versicolor'

# print(df.values)

