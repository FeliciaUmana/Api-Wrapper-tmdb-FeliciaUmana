'''
Tests all six data utility functions 
against a small sample list of movies you
built yourself — including edge cases like an empty list.
'''


import pytest
from tmdb import data_tools

@pytest.fixture
def sample_movies():
    return [
        {'title': 'movie a', 'popularity': 10.0, 'vote_average': 7.5, 'release_date': '2020-01-01'},
        {'title': 'movie b', 'popularity': 8.0, 'vote_average': 6.0, 'release_date': '2020-02-01'},
        {'title': 'movie c', 'popularity': 12.0, 'vote_average': 8.0, 'release_date': '2021-01-01'},
    ]
    
def test_filter_by_min_rating(sample_movies):
    data = data_tools.filter_by_min_rating(sample_movies, 7.0)
    assert len(data) == 2
    
def test_top_n_by_popularity(sample_movies):
    top_movies = data_tools.top_n_by_popularity(sample_movies, 2)
    assert len(top_movies) == 2
    titles = [movie["title"] for movie in top_movies]
    assert titles == ['movie c', 'movie a']
    
def test_average_rating(sample_movies):
    avg = data_tools.average_rating(sample_movies)
    assert avg == pytest.approx((7.5 + 6.0 + 8.0) / 3)
    
def test_average_rating_empty():
    avg = data_tools.average_rating([])
    assert avg == 0.0
    
def test_count_by_release_year(sample_movies):
    counts = data_tools.count_by_release_year(sample_movies)
    assert counts == {'2020': 2, '2021': 1}
    
