'''
Six small, pure-Python functions that take a list of movie 
dictionaries and answer simple questions: 
what are the titles, which movies meet a rating threshold, 
which are most popular, what's the average rating, 
how many released each year, and a one-movie summary. 
No pandas, no external calls — just loops and dictionaries.
'''


def get_titles(movies):
    return [movie.get("title", "") for movie in movies]

def filter_by_min_rating(movies, min_rating):
    # Return only movies where movie["vote_average"] >= min_rating
    # Use the same list comprehension shape as get_titles above
    return [movie for movie in movies if movie.get('vote_average', 0) >= min_rating]

def top_n_by_popularity(movies, n):
    sorted_movies = sorted(movies, key=lambda m: m.get("popularity", 0), reverse=True)
    return sorted_movies[:n]

def average_rating(movies):
    # Return 0.0 if movies is empty (don't crash!)
    # Otherwise: sum all vote_average values, divide by len(movies)
    if not movies:
        return 0.0 
    total = sum(movie.get("vote_average", 0) for movie in movies)
    return total / len(movies)

def count_by_release_year(movies):
    counts = {}
    for movie in movies:
        release_date = movie.get("release_date", "")
        if not release_date or len(release_date) < 4:
            continue
        year = release_date[:4]
        counts[year] = counts.get(year, 0) + 1
    return counts

def summarise_movie(movie):
    return {
        "title": movie.get("title", "Unknown Title"),
        "year": movie.get("release_date","")[:4],
        "rating": movie.get("vote_average", 0),
        "popularity": movie.get("popularity", 0),
    }