"""
Base AI Provider

Every AI model connected to AURA
must inherit from this class.
"""


class BaseProvider:

    def generate(self, prompt: str):

        raise NotImplementedError(
            "Every provider must implement generate()."
        )