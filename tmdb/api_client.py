'''
The core wrapper around the TMDB API. 
Handles authentication, builds requests, 
and provides three clean methods: get_popular_movies(), 
search_movies(), and get_movie_details(). 
Internally, _paginate() loops through result pages 
automatically (stopping at whichever comes first: 
your max_pages limit or the API's real total_pages).
Any bad key, missing resource, or network failure gets
converted into a clear custom TMDBError, instead of letting a raw crash escape.
'''

import requests

class TMDBError(Exception):
    '''custom exception class for TMDB API errors'''
    pass


class TMDBClient:
    def __init__(self, api_key, base_url="https://api.themoviedb.org/3", language="en-US"):
        self.api_key = api_key
        self.base_url = base_url
        self.language = language

    def _get(self, path, params=None):
        url = self.base_url + path
        request_params = {"api_key": self.api_key, "language": self.language}
        if params:
            request_params.update(params)

        try:
            resp = requests.get(url, params=request_params, timeout=10)
            resp.raise_for_status()
        except requests.HTTPError as e:
            status = resp.status_code
            if status == 401:
                raise TMDBError("Invalid API key.") from e
            if status == 404:
                raise TMDBError(f"Resource not found: {path}") from e
            raise TMDBError(f"HTTP error: {e}") from e
        except requests.RequestException as e:
            raise TMDBError(f"Network problem: {e}") from e

        return resp.json()

    def _paginate(self, path, max_pages, extra_params=None):
        all_results = []
        page = 1
        total_pages = None

        while page <= max_pages:
            params = {"page": page}
            if extra_params:
                params.update(extra_params)

            data = self._get(path, params=params)
            all_results.extend(data["results"])

            total_pages = data["total_pages"]
            page += 1

            if page > total_pages:
                break

        return all_results

    def get_popular_movies(self, max_pages):
        return self._paginate("/movie/popular", max_pages)

    def search_movies(self, query, max_pages=1):
        return self._paginate("/search/movie", max_pages, extra_params={"query": query})

    def get_movie_details(self, movie_id):
        return self._get(f"/movie/{movie_id}")


if __name__ == "__main__":
    client = TMDBClient(api_key="a1ea8f3b21363b9bd47a5971c6497b1b")
    movies = client.get_popular_movies(max_pages=2)
    print("Fetched:", len(movies), "movies")