# Merge user ratings with movie titles
data = pd.merge(df, movie_titles, on='item_id')
print(data.head())
