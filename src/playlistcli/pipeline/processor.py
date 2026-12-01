"""Класс конвейера обработки музыкальных треков."""

from typing import Any, Callable, Iterable

Track = dict[str, Any]
Tracks = list[Track]
TrackFilter = Callable[[Tracks], Tracks]


class MusicPipeline:
    """Последовательно применяет фильтры к музыкальным трекам."""

    def __init__(self, filters: Iterable[TrackFilter]):
        self._filters = list(filters)

    def process(self, tracks: Tracks) -> Tracks:
        """Применяет все фильтры по очереди."""

        result = tracks

        for filter_func in self._filters:
            result = filter_func(result)

        return result

    def __len__(self) -> int:
        """Возвращает количество фильтров в конвейере."""

        return len(self._filters)

    def __iter__(self):
        """Позволяет перебирать фильтры в цикле."""

        return iter(self._filters)


__all__ = ["MusicPipeline"]