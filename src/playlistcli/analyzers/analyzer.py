"""Класс для управления музыкальным плейлистом."""

from typing import Any, Callable

Track = dict[str, Any]
Tracks = list[Track]


class Playlist:
    """Плейлист с возможностью фильтрации и историей операций."""

    def __init__(self, tracks: Tracks):
        self._tracks = list(tracks)
        self._history = []

    def __call__(self, filter_func: Callable[[Tracks], Tracks]) -> Tracks:
        """Применяет фильтр к плейлисту и записывает операцию в историю."""

        self._tracks = filter_func(self._tracks)
        self._history.append(filter_func.__name__)

        return self._tracks

    def __len__(self) -> int:
        """Возвращает количество треков."""

        return len(self._tracks)
    
    def __iter__(self):
        """Позволяет перебирать треки в цикле for."""
        return iter(self._tracks)

    def __str__(self) -> str:
        """Возвращает текстовое представление плейлиста."""

        if not self._tracks:
            return "Плейлист пуст"

        titles = [
            track["title"] for track in self._tracks[:3]
        ]

        result = ", ".join(titles)

        if len(self._tracks) > 3:
            result += ", ..."

        return f"Плейлист ({len(self._tracks)} треков): {result}"

    def history(self) -> list[str]:
        """Возвращает историю применённых фильтров."""

        return self._history.copy()


__all__ = ["Playlist"]