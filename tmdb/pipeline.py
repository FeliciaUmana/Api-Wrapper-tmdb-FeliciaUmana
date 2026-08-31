'''
The orchestrator. Reads config, reads the secret 
API key from the environment, creates a TMDBClient, 
fetches popular movies, runs them through the data_tools 
functions to build a report, and saves that report 
as movies_report.json.
'''

import json
import os

from tmdb.config import ConfigManager
from tmdb.api_client import TMDBClient
from tmdb import data_tools


class Pipeline:
    def __init__(self, config_path="pipeline.cfg", output_path="movies_report.json"):
        self.config_path = config_path
        self.output_path = output_path

    def run(self):
        config = ConfigManager(self.config_path)

        api_key = os.environ.get("TMDB_API_KEY")
        if not api_key:
            raise EnvironmentError("TMDB_API_KEY environment variable is not set.")

        client = TMDBClient(api_key=api_key, base_url=config.base_url, language=config.language)
        movies = client.get_popular_movies(max_pages=config.max_pages)

        report = {
            "total_movies_fetched": len(movies),
            "average_rating": data_tools.average_rating(movies),
            "top_10_by_popularity": [data_tools.summarise_movie(m) for m in data_tools.top_n_by_popularity(movies, 10)],
            "count_by_release_year": data_tools.count_by_release_year(movies),
        }

        with open(self.output_path, "w") as f:
            json.dump(report, f, indent=2)

        return report