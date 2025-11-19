import os
import pandas as pd
from Dataset_Overview import df_netflix


##Identify missing data

#number of rows missing in each column
df_netflix.isnull().sum().sort_values(ascending=False)


#the director, cast, and country columns have the most missing values in the data set
#considering dropping them but we should first check the precentage of rows they consistute in the full dataset
df_netflix['director'].isnull().mean() * 100

#this means the null values in the 'dircctor' column constitute 30% of the dataset
#to check the rest we can use a for loop
for column in df_netflix.columns:
  percentage_null = df_netflix[column].isnull().mean()
  print(f'{column}: {round(percentage_null*100, 2)}% null values')




### Dealing with missing data
# A few options
# Remove a column or row with .drop, .dropna, or .isnull

#drop column
"""df_netflix.drop('director', axis=1, inplace=True)

not the most ideal because there might be useful data in the director column we'll miss out on
"""

#drop row
"""no_director = df_netflix[df_netflix['director'].isnull()].index
df_netflix.drop(no_director, axis=0, inplace=True)

this drops the rows where the director column is null
"""

# ~ + .isnull()
df_netflix[~(df_netflix['director'].isnull())]

#dropna()
df_netflix.dropna(subset=['director'], axis=0, inplace=True)

df_netflix.isnull().sum().sort_values(ascending=False)





#fillna() to replace NaN with the mean, median or mode

#lets use the rating column
df_netflix['rating'].mode() #most common value in the rating column
#fillna takes an int, so we need to convert the mode
mode = ''.join(df_netflix['rating'].mode())
df_netflix['rating'].fillna(mode, inplace=True)


#Replace with an arbitrary number with fillna()
#we'll use the duration column for examole sake. it has no null values

#df_netflix['duration'].fillna(0, inplace=True)

#backward, foward
#df_netflix.fillna(method='bfill')
#df_netflix.fillna(method='ffill')





#Extracting data from 'duration' column with split() and extract() method

#the 'type' column has both netflix movies and series, we can separate them by
df_movie = df_netflix[df_netflix['type'] == 'Movie']
df_movie['duration'] #this gives us the movies duration but theres an issue

#to remove the text from the 'duration' column leaving only int
df_movie['minutes'] = df_movie['duration'].str.split(' ').str.get(0).astype('int')

final_df = df_movie
df_movie.dtypes

#we can do the same for the 'date_added' column

#df_movie['date_added'].str.split(',').str.get(0)
#df_movie['date_added'].str.extract('(\d{4})')


# store the data inside data/processed
data_path = os.path.join("data","processed")

os.makedirs(data_path)

final_df.to_csv(os.path.join(data_path,"final_df.csv"))