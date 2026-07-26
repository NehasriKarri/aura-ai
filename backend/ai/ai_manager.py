"""
AI Manager

Central gateway for all AI providers.
"""

from providers.gemini_provider import GeminiProvider


class AIManager:

    def __init__(self):

        self.provider = GeminiProvider()

    def chat(self, messages, system_prompt=""):

        return self.provider.chat(
            messages=messages,
            system_prompt=system_prompt
        )

    def analyze(self, messages, task):

        return self.provider.analyze(
            messages=messages,
            task=task
        )