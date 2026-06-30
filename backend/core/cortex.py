"""
AURA Cortex

The Cortex does NOT analyze raw text.

It receives structured understanding
and decides which module should execute.
"""


class Cortex:

    def decide(self, understanding):

        intent = understanding["intent"]

        if intent == "store_memory":

            return {
                "module": "Memory Engine",
                "intent": "store_memory"
            }

        elif intent == "recall_memory":

            return {
                "module": "Memory Engine",
                "intent": "recall_memory"
            }

        elif intent == "planning":

            return {
                "module": "Navigator",
                "intent": "planning"
            }

        elif intent == "creative":

            return {
                "module": "Muse",
                "intent": "creative_support"
            }

        elif intent == "action":

            return {
                "module": "Forge",
                "intent": "action_request"
            }

        return {
            "module": "General AI",
            "intent": "conversation"
        }