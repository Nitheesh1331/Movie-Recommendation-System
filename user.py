# Create a user-movie ratings matrix
user_movie_ratings = data.pivot_table(index='user_id', columns='title', values='rating')
