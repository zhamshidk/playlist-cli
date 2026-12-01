import unittest

from playlistcli.analyzers import Playlist


class TestPlaylist(unittest.TestCase):

    def setUp(self):
        self.tracks = [
            {"title": "Song 1"},
            {"title": "Song 2"},
        ]
        self.playlist = Playlist(self.tracks)

    def test_playlist_length(self):
        self.assertEqual(len(self.playlist), 2)

    def test_playlist_filter_and_history(self):
        def remove_first(tracks):
            return tracks[1:]

        remove_first.__name__ = "remove_first"

        self.playlist(remove_first)

        self.assertEqual(len(self.playlist), 1)
        self.assertEqual(self.playlist.history(), ["remove_first"])


if __name__ == "__main__":
    unittest.main()