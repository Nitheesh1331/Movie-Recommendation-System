# Find average rating per movie
print(data.groupby('title')['rating'].mean().sort_values(ascending=False).head())

# Find count of ratings per movie
print(data.groupby('title')['rating'].count().sort_values(ascending=False).head())
