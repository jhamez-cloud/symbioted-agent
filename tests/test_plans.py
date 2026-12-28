import unittest

from symbioted_agent import registry, rules

TOOLS = registry.load()


def names(text, **state):
    return [s["tool"] for s in rules.plan(TOOLS, {"text": text, **state})]


class Plans(unittest.TestCase):
    def test_chain_keeps_order(self):
        self.assertEqual(names("gather wood then build a wall then follow"),
                         ["gather_wood", "build_wall", "follow"])

    def test_first_keyword_wins(self):
        self.assertEqual(names("give me wood"), ["give"])

    def test_no_guessing(self):
        with self.assertRaises(ValueError):
            names("mine that")  # not aiming at anything
        with self.assertRaises(ValueError):
            registry.validate_plan(TOOLS, [("mine", {"x": 1})])

    def test_terminal_tool_is_last(self):
        with self.assertRaises(ValueError):
            names("follow then gather wood")


if __name__ == "__main__":
    unittest.main()
