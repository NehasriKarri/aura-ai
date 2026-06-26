"""
Cortex Module

The Cortex is AURA's decision-making center.
It does not directly perform every task.
Instead, it understands the user's request and decides which part of AURA should handle it.
"""


class Cortex:
    def __init__(self):
        self.name = "Cortex"

    def analyze_request(self, user_input: str) -> dict:
        """
        Analyze the user's request and decide which AURA module should respond.
        """

        user_input_lower = user_input.lower()

        if "remember" in user_input_lower:
            module = "Memory Engine"
            intent = "store_memory"

        elif "plan" in user_input_lower or "today" in user_input_lower:
            module = "Navigator"
            intent = "planning"

        elif "idea" in user_input_lower or "design" in user_input_lower or "create" in user_input_lower:
            module = "Muse"
            intent = "creative_support"

        elif "email" in user_input_lower or "file" in user_input_lower or "open" in user_input_lower:
            module = "Forge"
            intent = "action_request"

        else:
            module = "Cortex"
            intent = "general_reasoning"

        return {
            "module": module,
            "intent": intent,
            "original_request": user_input,
        }