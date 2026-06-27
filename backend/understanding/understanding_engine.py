"""
Understanding Engine

Interprets every user message before
it reaches the Cortex.
"""

from understanding.rules import UnderstandingRules


class UnderstandingEngine:

    def __init__(self):

        self.rules = UnderstandingRules()

    def analyze(self, message):

        result = self.rules.classify(message)

        return {
            "original_message": message,
            "intent": result["intent"],
            "emotion": result["emotion"],
            "importance": result["importance"],
            "should_remember": result["should_remember"]
        }