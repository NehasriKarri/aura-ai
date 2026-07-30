"""
AI Manager

Central gateway for all AI providers.
Handles retries and graceful fallbacks.
"""

import time

from providers.gemini_provider import GeminiProvider


class AIManager:

    def __init__(self, max_retries=3, retry_delay=2):

        self.provider = GeminiProvider()
        self.max_retries = max_retries
        self.retry_delay = retry_delay

    def _execute(self, operation, fallback):

        for attempt in range(1, self.max_retries + 1):

            try:

                print(
                    f"\n========== AI MANAGER ==========\n"
                    f"Attempt {attempt} of {self.max_retries}"
                )

                return operation()

            except Exception as error:

                print(
                    f"\nAI request failed: {error}"
                )

                if attempt < self.max_retries:

                    print(
                        f"Retrying in "
                        f"{self.retry_delay} seconds..."
                    )

                    time.sleep(
                        self.retry_delay
                    )

                else:

                    print(
                        "\nAll AI attempts failed. "
                        "Using fallback."
                    )

        return fallback

    def chat(self, messages, system_prompt=""):

        return self._execute(
            operation=lambda: self.provider.chat(
                messages=messages,
                system_prompt=system_prompt
            ),
            fallback=(
                "I'm temporarily unable to reach "
                "my AI service. Your conversation "
                "has not been lost. Please try again "
                "in a moment."
            )
        )

    def analyze(self, messages, task):

        return self._execute(
            operation=lambda: self.provider.analyze(
                messages=messages,
                task=task
            ),
            fallback={}
        )