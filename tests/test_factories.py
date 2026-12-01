import unittest

from playlistcli.factories import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
)


class TestFactories(unittest.TestCase):

    def setUp(self):
        self.tracks = [
            {"title": "A", "genre": "Rock", "duration": 200, "bpm": 120},
            {"title": "B", "genre": "Pop", "duration": 250, "bpm": 100},
            {"title": "C", "genre": "Rock", "duration": 400, "bpm": 140},
        ]

    def test_genre_filter(self):
        result = create_genre_filter("Rock")(self.tracks)
        self.assertEqual(len(result), 2)

    def test_duration_filter(self):
        result = create_duration_filter(250)(self.tracks)
        self.assertEqual(len(result), 2)

    def test_bpm_filter(self):
        result = create_bpm_filter(110, 130)(self.tracks)
        self.assertEqual(len(result), 1)


if __name__ == "__main__":
    unittest.main()