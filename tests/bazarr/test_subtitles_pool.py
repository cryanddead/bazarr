import pytest
from bazarr.subtitles import pool


@pytest.mark.skip(reason="Depends on application state and settings object")
def test_init_pool():
    assert pool._init_pool("movie")


@pytest.mark.skip(reason="Depends on application state and settings object")
def test_pool_update():
    pool_ = pool._init_pool("movie")
    assert pool._pool_update(pool_, "movie")