import unittest
from unittest.mock import Mock

from case01_runbooks import main


class SearchTest(unittest.TestCase):
    def test_ranking(self):
        client = Mock()
        vectors = [[1, 0], [0, 1], [3, 0], [-1, 0]]
        client.embeddings.create.return_value.data = [
            Mock(index=i, embedding=v) for i, v in reversed(list(enumerate(vectors)))
        ]
        self.assertEqual(main.search(client, "memory")[0], (1, main.NOTES[1]))

    def test_zero_vector(self):
        with self.assertRaises(ValueError):
            main.cosine([0], [1])
