import unittest
from engine.production import make_story

class NarrationLengthTests(unittest.TestCase):
    def test_template_is_compact(self):
        topic={"title":"Cara menggunakan AI dengan efektif","angle":"penggunaan AI secara praktis"}
        script=make_story(topic).narration()
        self.assertLessEqual(len(script.split()),100)
        self.assertGreaterEqual(len(script.split()),45)

if __name__ == "__main__": unittest.main()
