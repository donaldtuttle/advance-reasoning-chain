"""Structural checks for ARC output. The quality of the answer requires review."""
import re
import unittest

GOAL = re.compile(r"Active goal: \S.*\.")
TERMINAL = re.compile(r"(?:NEXT_PROMPT|CHAIN_COMPLETE): \S.*")
MARKER = re.compile(r"^(?:(?:>+|[-+*]|\d+[.)])\s*)*(?:NEXT_PROMPT|CHAIN_COMPLETE):")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def has_active_goal(text: str) -> bool:
    """Require the goal on the opening line, with no duplicate declaration."""
    lines = text.splitlines()
    return bool(lines and GOAL.fullmatch(lines[0].rstrip())) and sum(
        line.lstrip().startswith("Active goal:") for line in lines
    ) == 1


def has_single_terminal(text: str) -> bool:
    """Require one top-level terminal line outside backtick and tilde fences."""
    lines = text.rstrip().splitlines()
    if not lines or not TERMINAL.fullmatch(lines[-1]):
        return False
    fence = None
    for line in lines[:-1]:
        match = FENCE.match(line)
        if match:
            delimiter = match.group(1)
            if fence is None:
                fence = delimiter
            elif delimiter.startswith(fence) and not line[match.end():].strip():
                fence = None
        if MARKER.match(line.lstrip()):
            return False
    return fence is None


def matches_contract(text: str) -> bool:
    return (has_active_goal(text) and has_single_terminal(text)
            and any(line.strip() for line in text.rstrip().splitlines()[1:-1]))


class TerminalContractTests(unittest.TestCase):
    goal = "Active goal: Decide whether to publish."
    body = "The supplied proof meets the stated requirements."
    end = "CHAIN_COMPLETE: Every acceptance condition is met."
    prompt = "NEXT_PROMPT: Which missing approval could block publication?"

    def test_both_valid_endings(self):
        for ending in (self.end, self.prompt):
            with self.subTest(ending=ending):
                self.assertTrue(matches_contract(f"{self.goal}\n{self.body}\n{ending}\n"))

    def test_complete_code_examples_in_answer(self):
        self.assertTrue(matches_contract(f"{self.goal}\n```py\nprint(1)\n```\n{self.end}"))

    def test_missing_or_misplaced_goal(self):
        self.assertFalse(has_active_goal("Answer comes first.\nActive goal: Decide.\nCHAIN_COMPLETE: Done."))
        self.assertFalse(matches_contract(f"{self.body}\n{self.end}"))
        self.assertFalse(matches_contract(f"{self.goal}\n{self.goal}\n{self.end}"))

    def test_missing_body(self):
        self.assertFalse(matches_contract(f"{self.goal}\n\n{self.end}"))

    def test_invalid_endings(self):
        for ending in ("", "NEXT_PROMPT:  ", "CHAIN_COMPLETE:", self.prompt + "\nMore text.",
                       self.end + "\n" + self.prompt, self.end + "\n" + self.end,
                       "> " + self.end, "- " + self.end, "    " + self.end,
                       "```\n" + self.prompt + "\n```", "```text\n" + self.end,
                       "~~~\n" + self.prompt):
            with self.subTest(ending=ending):
                self.assertFalse(matches_contract(f"{self.goal}\n{self.body}\n{ending}"))


if __name__ == "__main__":
    unittest.main()
