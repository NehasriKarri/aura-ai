"""
Understanding Engine

Validates AI understanding and falls back
to rule-based understanding if needed.
"""


class UnderstandingEngine:

    REQUIRED_FIELDS = [
        "intent",
        "emotion",
        "importance",
        "entities",
        "projects",
        "goals",
        "memory_candidates",
        "confidence"
    ]

    def __init__(self):
        pass

    def validate(self, analysis):

        if not isinstance(analysis, dict):
            return self._fallback()

        for field in self.REQUIRED_FIELDS:

            if field not in analysis:
                return self._fallback()

        return analysis

    def _fallback(self):

        return {
            "intent": "conversation",
            "emotion": "neutral",
            "importance": "low",
            "entities": [],
            "projects": [],
            "goals": [],
            "memory_candidates": [],
            "confidence": 0.0
        }