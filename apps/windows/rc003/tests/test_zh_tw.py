import unittest
from ovb_rc003.zh_tw import to_traditional

class TraditionalChineseTests(unittest.TestCase):
    def test_terms(self):
        self.assertEqual(to_traditional("鼠标软件程序界面"), "滑鼠軟體程式介面")

    def test_shortcut(self):
        self.assertEqual(to_traditional("Win + H"), "Win + H")

    def test_empty(self):
        self.assertEqual(to_traditional(""), "")
