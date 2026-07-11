"""
AI Provider

Abstract base class for every AI model
supported by AURA.
"""

from abc import ABC, abstractmethod


class AIProvider(ABC):

    @abstractmethod
    def chat(self, messages, system_prompt=""):
        """
        Generate a conversational response.
        """
        pass

    @abstractmethod
    def analyze(self, messages, task):
        """
        Analyze messages and return structured data.
        """
        pass