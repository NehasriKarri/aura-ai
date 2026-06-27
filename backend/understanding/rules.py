"""
Understanding Rules

These are the first reasoning rules used by AURA.

The goal is NOT to be perfect.

The goal is to give AURA a simple,
predictable way to understand
different kinds of messages.
"""


class UnderstandingRules:

    def classify(self, message):

        text = message.lower()

        result = {
            "intent": "conversation",
            "emotion": "neutral",
            "importance": "low",
            "should_remember": False
        }

        # -------------------------
        # Memory
        # -------------------------

        if "remember" in text:

            result["intent"] = "store_memory"
            result["importance"] = "high"
            result["should_remember"] = True

        # -------------------------
        # Memory Recall
        # -------------------------

        elif (
            "what do you remember" in text
            or "what do you know about me" in text
        ):

            result["intent"] = "recall_memory"
            result["importance"] = "high"

        # -------------------------
        # Planning
        # -------------------------

        elif "plan" in text:

            result["intent"] = "planning"

        # -------------------------
        # Creativity
        # -------------------------

        elif (
            "design" in text
            or "fashion" in text
            or "idea" in text
        ):

            result["intent"] = "creative"

        # -------------------------
        # Action
        # -------------------------

        elif (
            "email" in text
            or "send" in text
            or "open" in text
        ):

            result["intent"] = "action"

        return result
    