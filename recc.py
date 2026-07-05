def recommend_movies(movie_name, min_ratings=100):
    # Find movies similar to the given movie
    movie_ratings = user_movie_ratings[movie_name]
    similar_movies = user_movie_ratings.corrwith(movie_ratings)
    corr_movies = pd.DataFrame(similar_movies, columns=['Correlation'])
    corr_movies.dropna(inplace=True)

    # Add number of ratings
    rating_counts = data.groupby('title')['rating'].count()
    corr_movies = corr_movies.join(rating_counts)
    
    # Filter movies with enough ratings
    recommendations = corr_movies[corr_movies['rating'] > min_ratings].sort_values('Correlation', ascending=False)
    return recommendations.head(10)

# Usage Example:
print(recommend_movies('Toy Story (1995)', min_ratings=50))
