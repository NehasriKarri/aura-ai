"""
AURA Core Application

This file connects the Cortex,
Registry,
and AI Provider together.
"""

from core.cortex import Cortex
from core.registry import ModuleRegistry
from providers.mock_provider import MockProvider


class Aura:

    def __init__(self):

        self.cortex = Cortex()

        self.registry = ModuleRegistry()

        self.provider = MockProvider()

    def process(self, request):

        decision = self.cortex.analyze_request(request)

        print("\n========== CORTEX ==========")
        print(decision)

        print("\n========== AI ==========")

        response = self.provider.generate(request)

        print(response)