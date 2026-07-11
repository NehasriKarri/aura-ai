"""
Understanding Rules

The first reasoning rules for AURA.
"""


class UnderstandingRules:

    def classify(self, message):

        text = message.lower().strip()

        result = {
            "intent": "conversation",
            "emotion": "neutral",
            "importance": "low",
            "should_remember": False
        }

        # -------------------------
        # Continue Current Context
        # -------------------------

        if text in ["continue", "continue.", "let's continue", "lets continue"]:

            result["intent"] = "continue_context"
            result["importance"] = "medium"

        # -------------------------
        # Memory Recall
        # -------------------------

        elif (
            "what do you remember" in text
            or "what do you know about me" in text
            or "remember about me" in text
        ):

            result["intent"] = "recall_memory"
            result["importance"] = "high"

        # -------------------------
        # Store Memory
        # -------------------------

        elif text.startswith("remember "):

            result["intent"] = "store_memory"
            result["importance"] = "high"
            result["should_remember"] = True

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
        # Actions
        # -------------------------

        elif (
            "email" in text
            or "send" in text
            or "open" in text
        ):

            result["intent"] = "action"

        return result