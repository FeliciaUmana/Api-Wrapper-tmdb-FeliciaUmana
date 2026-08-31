'''
Confirms ConfigManager correctly reads 
settings from a temporary fake config file, 
and that max_pages comes back as an int.
'''

from tmdb.config import ConfigManager


def test_config_reads_base_url_and_language(tmp_path):
    cfg_content = (
        "[TMDB]\n"
        "base_url = https://api.themoviedb.org/3\n"
        "language = en-US\n"
        "max_pages = 3\n"
    )
    cfg_file = tmp_path / "pipeline.cfg"
    cfg_file.write_text(cfg_content)

    config = ConfigManager(str(cfg_file))

    assert config.base_url == "https://api.themoviedb.org/3"
    assert config.language == "en-US"


def test_config_max_pages_is_int(tmp_path):
    cfg_content = (
        "[TMDB]\n"
        "base_url = https://api.themoviedb.org/3\n"
        "language = en-US\n"
        "max_pages = 3\n"
    )
    cfg_file = tmp_path / "pipeline.cfg"
    cfg_file.write_text(cfg_content)

    config = ConfigManager(str(cfg_file))

    assert config.max_pages == 3
    assert isinstance(config.max_pages, int)