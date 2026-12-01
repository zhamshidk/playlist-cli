import unittest

from playlistcli.pipeline import MusicPipeline


class TestMusicPipeline(unittest.TestCase):

    def test_process(self):
        def rock_filter(tracks):
            return [track for track in tracks if track["genre"] == "Rock"]

        def short_filter(tracks):
            return [track for track in tracks if track["duration"] <= 300]

        tracks = [
            {"title": "Song 1", "genre": "Rock", "duration": 200},
            {"title": "Song 2", "genre": "Pop", "duration": 250},
            {"title": "Song 3", "genre": "Rock", "duration": 400},
        ]

        pipeline = MusicPipeline([rock_filter, short_filter])
        result = pipeline.process(tracks)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["title"], "Song 1")

    def test_pipeline_length(self):
        pipeline = MusicPipeline([lambda x: x, lambda x: x])

        self.assertEqual(len(pipeline), 2)


if __name__ == "__main__":
    unittest.main()