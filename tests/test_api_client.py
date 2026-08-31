'''
The most important test file. 
Fakes out requests.get entirely so no real 
network call ever happens — proves pagination 
combines pages correctly, respects the max_pages 
cap, and converts API failures into your custom TMDBError.
'''


from unittest.mock import patch, MagicMock
import requests
import pytest

from tmdb.api_client import TMDBClient, TMDBError


MOVIE_A = {"id": 1, "title": "Movie A"}
MOVIE_B = {"id": 2, "title": "Movie B"}
MOVIE_C = {"id": 3, "title": "Movie C"}

def make_response(page, total_pages, results):
    mock_response = MagicMock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {"page": page, "total_pages": total_pages, "results": results}
    return mock_response

@patch("tmdb.api_client.requests.get")
def test_pagination_combines_pages(mock_get):
    mock_get.side_effect = [
        make_response(1, 2, [MOVIE_A, MOVIE_B]),
        make_response(2, 2, [MOVIE_C])  # BLANK 1: the second page's fake response — page 2, total_pages 2, results [MOVIE_C]
    ]

    client = TMDBClient(api_key="fake-key")
    results = client.get_popular_movies(max_pages=5)

    assert mock_get.call_count == 2  # BLANK 2: how many times should requests.get have been called?
    assert results == [MOVIE_A, MOVIE_B, MOVIE_C]
    
@patch('tmdb.api_client.requests.get')
def test_pagination_max_pages(mock_get):
    mock_get.side_effect = [
        make_response(1, 500, [MOVIE_A, MOVIE_B]),
        ]
    client = TMDBClient(api_key='fake-key')
    results = client.get_popular_movies(max_pages=1)
    
    assert mock_get.call_count == 1
    
@patch('tmdb.api_client.requests.get')
def test_bad_response_raises_tmdb_error(mock_get):
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = requests.HTTPError('401 error')
    mock_get.return_value = mock_response
    
    client= TMDBClient(api_key='fake-key')
    
    with pytest.raises(TMDBError):
        client.get_popular_movies(max_pages=1)
    