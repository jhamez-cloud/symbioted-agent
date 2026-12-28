import unittest

from symbioted_agent import registry, rules

TOOLS = registry.load()


class Build(unittest.TestCase):
    def test_house_is_ordered_bottom_up_with_a_door(self):
        step = rules.plan(TOOLS, {"text": "build a stone house"})[0]
        heights = [b[1] for b in step["blocks"]]
        self.assertEqual(heights, sorted(heights))
        self.assertNotIn([2, 0, 0, "stone"], step["blocks"])

    def test_huge_build_is_rejected(self):
        with self.assertRaises(ValueError):
            rules.plan(TOOLS, {"text": "build a house 16x16x16"})


if __name__ == "__main__":
    unittest.main()
