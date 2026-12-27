import unittest

import bincopy


class TestChunkBounds(unittest.TestCase):
    def test_partial_chunks(self):
        for width in (1, 2):
            data = bytes(range(6 * width))
            segment = bincopy.Segment(width, 7 * width, data, width)
            chunks = list(segment.chunks(size=4, alignment=2))
            self.assertEqual(b"".join(chunk.data for chunk in chunks), data)
            for chunk in chunks:
                self.assertEqual(chunk.maximum_address - chunk.minimum_address, len(chunk.data))
            self.assertEqual(chunks[-1].maximum_address, segment.maximum_address)
