"""Фабрики фильтров для музыкальных треков."""

from typing import Any, Callable, Iterable

Track = dict[str, Any]
Tracks = list[Track]
TrackFilter = Callable[[Tracks], Tracks]


def create_genre_filter(genre: str) -> TrackFilter:
    """Создаёт фильтр, оставляющий треки указанного жанра."""

    def filter_tracks(tracks: Tracks) -> Tracks:
        return [
            track for track in tracks
            if track["genre"].lower() == genre.lower()
        ]

    filter_tracks.__name__ = "genre_filter"
    return filter_tracks


def create_duration_filter(max_seconds: int) -> TrackFilter:
    """Создаёт фильтр, оставляющий треки не длиннее max_seconds."""

    def filter_tracks(tracks: Tracks) -> Tracks:
        return [
            track for track in tracks
            if track["duration"] <= max_seconds
        ]

    filter_tracks.__name__ = "duration_filter"
    return filter_tracks


def create_bpm_filter(min_bpm: int, max_bpm: int) -> TrackFilter:
    """Создаёт фильтр по диапазону темпа BPM."""

    def filter_tracks(tracks: Tracks) -> Tracks:
        return [
            track for track in tracks
            if min_bpm <= track["bpm"] <= max_bpm
        ]

    filter_tracks.__name__ = "bpm_filter"
    return filter_tracks


def create_pipeline(filters: Iterable[TrackFilter]) -> TrackFilter:
    """Создаёт функцию, последовательно применяющую фильтры."""
    filters = list(filters)

    def pipeline(tracks: Tracks) -> Tracks:
        result = tracks

        for filter_func in filters:
            result = filter_func(result)

        return result

    return pipeline


__all__ = [
    "create_genre_filter",
    "create_duration_filter",
    "create_bpm_filter",
    "create_pipeline",
]