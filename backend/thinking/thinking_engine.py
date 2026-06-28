"""
Reasoning Engine

Transforms understanding into
high-level reasoning that AURA
can use to make better decisions.
"""


class ReasoningEngine:

    def __init__(self):
        pass

    def reason(self, understanding):

        reasoning = {
            "summary": "",
            "action": None,
            "confidence": 0.0,
            "should_ask_followup": False
        }

        intent = understanding["intent"]

        # -------------------------
        # Store Memory
        # -------------------------

        if intent == "store_memory":

            reasoning["summary"] = (
                "The user wants AURA to remember information."
            )

            reasoning["action"] = "store_memory"

            reasoning["confidence"] = 1.00

        # -------------------------
        # Recall Memory
        # -------------------------

        elif intent == "recall_memory":

            reasoning["summary"] = (
                "The user wants to retrieve stored memories."
            )

            reasoning["action"] = "recall_memory"

            reasoning["confidence"] = 1.00

        # -------------------------
        # Planning
        # -------------------------

        elif intent == "planning":

            reasoning["summary"] = (
                "The user is requesting planning assistance."
            )

            reasoning["action"] = "planning"

            reasoning["confidence"] = 0.95

        # -------------------------
        # Creativity
        # -------------------------

        elif intent == "creative":

            reasoning["summary"] = (
                "The user is asking for creative support."
            )

            reasoning["action"] = "creative"

            reasoning["confidence"] = 0.95

        # -------------------------
        # Conversation
        # -------------------------

        else:

            reasoning["summary"] = (
                "General conversation."
            )

            reasoning["action"] = "conversation"

            reasoning["confidence"] = 0.80

        return reasoning
    