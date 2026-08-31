'''
Tests the full pipeline end-to-end with 
TMDBClient faked out and output written to a 
temporary folder — confirms a valid movies_report.json
gets created with the right keys.
'''


import json
from unittest.mock import patch
import pytest

from tmdb.pipeline import Pipeline


FAKE_MOVIES = [
    {"title": "movie a", "vote_average": 7.0, "popularity": 50.0, "release_date": "2020-05-01"},
]


@pytest.fixture(autouse=True)
def fake_api_key(monkeypatch):
    monkeypatch.setenv("TMDB_API_KEY", "fake-test-key")


def test_pipeline_writes_a_valid_report(tmp_path):
    cfg_content = (
        "[TMDB]\n"
        "base_url = https://api.themoviedb.org/3\n"
        "language = en-US\n"
        "max_pages = 1\n"
    )
    cfg_file = tmp_path / "pipeline.cfg"
    cfg_file.write_text(cfg_content)

    output_file = tmp_path / "movies_report.json"

    with patch("tmdb.pipeline.TMDBClient") as MockClient:
        instance = MockClient.return_value
        instance.get_popular_movies.return_value = FAKE_MOVIES

        pipeline = Pipeline(config_path=str(cfg_file), output_path=str(output_file))
        report = pipeline.run()

    assert output_file.exists()
    assert report["total_movies_fetched"] == 1  # BLANK: how many movies are in your fake list?