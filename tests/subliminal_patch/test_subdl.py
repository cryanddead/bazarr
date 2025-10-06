import os
import pytest

from subliminal_patch.providers.subdl import SubdlProvider


@pytest.fixture(scope="session")
def provider():
    if "SUBDL_TOKEN" not in os.environ:
        pytest.skip("SUBDL_TOKEN environment variable not set")
    with SubdlProvider(os.environ["SUBDL_TOKEN"]) as provider:
        yield provider


def test_list_subtitles_movie(provider, movies):
    video = movies["aquaman"]
    languages = {"en"}
    subtitles = provider.list_subtitles(video, languages)
    assert len(subtitles) > 0


def test_download_subtitle(provider, movies):
    video = movies["aquaman"]
    languages = {"en"}
    subtitles = provider.list_subtitles(video, languages)
    provider.download_subtitle(subtitles[0])
    assert subtitles[0].is_valid()