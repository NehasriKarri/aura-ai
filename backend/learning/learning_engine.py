"""
Learning Engine

Learns from Gemini understanding.
"""

class LearningEngine:

    MIN_CONFIDENCE = 0.90

    def __init__(self, memory_engine, pcm):

        self.memory = memory_engine
        self.pcm = pcm

    def learn(self, understanding):

        learned = []

        candidates = understanding.get(
            "memory_candidates",
            []
        )

        for item in candidates:

            confidence = item.get(
                "confidence",
                0.0
            )

            if confidence < self.MIN_CONFIDENCE:
                continue

            key = item.get("key")
            value = item.get("value")

            if not key or value is None:
                continue

            self.memory.remember_fact(
                key,
                value
            )

            learned.append(
                {
                    "key": key,
                    "value": value
                }
            )

        if learned:

            facts = self.memory.get_all_facts()

            self.pcm.learn_from_memory(
                facts
            )

        return learned