from providers.base_provider import BaseProvider


class MockProvider(BaseProvider):

    def generate(self, prompt: str):

        return f"""
=========================
MOCK AI RESPONSE
=========================

Prompt:
{prompt}

Status:
The AI Provider is working correctly.

=========================
"""