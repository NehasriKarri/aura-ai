"""
AURA Cortex

The Cortex decides which module should handle
the user's request.
"""


class Cortex:

    def analyze_request(self, request):

        text = request.lower()

        # Memory Recall (check FIRST)
        if (
            "what do you remember" in text
            or "what do you know about me" in text
        ):

            return {
                "module": "Memory Engine",
                "intent": "recall_memory",
                "original_request": request
            }

        # Store Memory
        elif "remember" in text:

            return {
                "module": "Memory Engine",
                "intent": "store_memory",
                "original_request": request
            }

        # Planning
        elif "plan" in text:

            return {
                "module": "Navigator",
                "intent": "planning",
                "original_request": request
            }

        # Creativity
        elif (
            "design" in text
            or "fashion" in text
            or "idea" in text
        ):

            return {
                "module": "Muse",
                "intent": "creative_support",
                "original_request": request
            }

        # Actions
        elif (
            "open" in text
            or "send" in text
            or "email" in text
        ):

            return {
                "module": "Forge",
                "intent": "action_request",
                "original_request": request
            }

        # Default conversation
        return {
            "module": "General AI",
            "intent": "conversation",
            "original_request": request
        }