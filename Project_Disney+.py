import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 

# LOAD THE DATASET
df = pd.read_csv("disney_plus_titles.csv",encoding = "utf-8")

# SHOW 1ST 5 ROWS
print(df.head())

# SHOW DATA INFO 
print(df.info())

# SHOW MISSING AND COUNT
print(df.isnull().sum())

# COUNT MOVIE AND TV SHOWS
type_counts = df['type'].value_counts()
print(type_counts)

             # HANDLE MISSING VALUES

# DROP ROWS WHERE ALL VALUES ARE MISSINGS
#df = df.dropna() 

#FILL MISSING VALUES
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Not Sure')
df['rating'] = df['rating'].fillna('Not Available')
df['country'] = df['country'].fillna('Not mention')
df['date_added'] = df['date_added'].fillna('No date')
df['type'] = df['type'].fillna("Not Declared")
df['release_year'] = pd.to_numeric(df['release_year'], errors = 'coerce')
df['release_year'] = df['release_year'].interpolate(method = 'linear')

# SAVE EDITED FILE
#df.to_csv('output_csv',index=False)

# SEARCH NAME OF CAST / DIRECTOR
name = input("Enter Cast / Director / Release Year : ").strip()
result = df[(df['cast'].str.contains(name, case = False, na=False)) | 
         (df['director'].str.contains(name, case = False, na=False)) | 
         (df['release_year'].astype(str) == name)]
print(result[['cast','country','director','release_year']])

             # VISUALIZATION PARTS

# MOVIE VS TV SHOW
plt.bar(type_counts.index,type_counts.values, color = ['green','blue'])
plt.title("Compare b/w Movie / TV Show", fontweight = 'bold')
plt.xlabel('Movie Or TV Show')
plt.ylabel('Total No. Of Movie Or Show')
plt.show()

# CONTENT GROWTH PER YEAR
df['release_year'] = pd.to_numeric(df['release_year'], errors = 'coerce')
year_counts = df['release_year'].value_counts().sort_index()

plt.plot(year_counts.index, year_counts.values, marker = 'o')
plt.title("Content Growth Per Year", fontweight = 'bold')
plt.xlabel("Years")
plt.ylabel("Number Of Movies")
plt.grid(True)
plt.show()

# TOP 20 COUNTRIES
country_counts = df['country'].value_counts().head(20)
plt.barh(country_counts.index,country_counts.values, color = 'purple')
plt.title('Top 20 Countries With Most Contents')
plt.xlabel("Countries")
plt.show()

# RATING DISTRIBUTION
rating_counts = df['rating'].value_counts()

plt.pie(rating_counts.values,labels = rating_counts.index, autopct = '%1.1f%%')
plt.title("Rating Distribution %", fontweight = 'bold')
plt.show()


                      # FINAL DASHBOARD 
fig, ax = plt.subplots(2,2 , figsize = (12,10))
ax = ax.flatten()

# MOVIE VS TV
ax[0].bar(type_counts.index,type_counts.values, color = ['green','blue'])
ax[0].set_title("Movie Vs TV Show")
ax[0].set_xlabel("Number of Contents")
ax[0].set_ylabel("Total Contents")
#ax[0].legend(loc = 'upper right', facecolor = 'red')

# CONTENT GROWTH PER YEAR
ax[1].plot(year_counts.index,year_counts.values,marker = 'o')
ax[1].set_title("Content Growth Per Year")
ax[1].set_xlabel("Years")
ax[1].set_ylabel("Contents")
ax[1].grid(True)
#ax[1].legend(loc = 'upper left', facecolor = "red")

# RATING DISTRIBUTION
ax[2].pie(rating_counts.values, labels = rating_counts.index, autopct = '%1.1f%%')
ax[2].set_title("Rating Distribution")

# TOP 20 COUNTRIES
ax[3].barh(country_counts.index, country_counts.values, color="purple")
ax[3].set_title("Top 20 Countries with Most Content")
ax[3].set_xlabel("Number od Contents")
ax[3].set_ylabel("Countries")
# ax[3].tick_params(axis='x', rotation=45)
 
                    # MAIN TITLE
plt.suptitle("Disney+ Hotstar Data Analysis Dashboard", fontweight = 'extra bold')

# ADJUST TO AVOID OVERLAPPING
plt.tight_layout(rect = [0,0,1,0.96])
plt.show()