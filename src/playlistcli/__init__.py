"""Playlist CLI — пакет для обработки музыкальных плейлистов."""

__version__ = "1.0.0"

from .factories import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
    create_pipeline,
)
from .decorators import log_calls, count_calls, retry
from .analyzers import Playlist
from .pipeline import MusicPipeline

__all__ = [
    "__version__",
    "create_genre_filter",
    "create_duration_filter",
    "create_bpm_filter",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "retry",
    "Playlist",
    "MusicPipeline",
]