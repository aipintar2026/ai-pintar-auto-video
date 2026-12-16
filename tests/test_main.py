import unittest
import main


class MesinAIVideoTests(unittest.TestCase):
    def test_topic_structure(self):
        main.validate_topics()
        self.assertGreaterEqual(len(main.TOPICS), 10)

    def test_narration_extension_is_long_enough(self):
        words = len(main.NARRATION_EXTENSION.split())
        self.assertGreaterEqual(words, 55)

    def test_every_topic_has_five_scenes_and_queries(self):
        for topic in main.TOPICS:
            self.assertEqual(len(topic["scenes"]), 5)
            self.assertEqual(len(topic["queries"]), 5)
            self.assertTrue(topic["voice"].strip())


if __name__ == "__main__":
    unittest.main()
