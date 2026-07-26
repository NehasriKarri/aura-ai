"""
Gemini Provider

Google Gemini implementation
of AURA's AIProvider interface.
"""

import json

from google import genai
from google.genai import types

from config import settings
from providers.ai_provider import AIProvider


class GeminiProvider(AIProvider):

    def __init__(self):

        if not settings.GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY was not found in backend/.env."
            )

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = settings.GEMINI_MODEL

    @staticmethod
    def _format_messages(messages):

        formatted_messages = []

        for message in messages:
            role = message.get("role", "user").upper()
            content = message.get("content", "")

            formatted_messages.append(
                f"{role}: {content}"
            )

        return "\n".join(formatted_messages)

    def chat(self, messages, system_prompt=""):

        conversation = self._format_messages(messages)

        response = self.client.models.generate_content(
            model=self.model,
            contents=conversation,
            config=types.GenerateContentConfig(
                system_instruction=(
                    system_prompt
                    or (
                        "You are AURA, a polite, intelligent, "
                        "supportive personal AI assistant. "
                        "Be clear, natural, and useful."
                    )
                )
            )
        )

        if not response.text:
            raise RuntimeError(
                "Gemini returned an empty response."
            )

        return response.text.strip()

    def analyze(self, messages, task):

        conversation = self._format_messages(messages)

        prompt = f"""
Analyze the conversation for AURA.

Task:
{task}

Conversation:
{conversation}

Return one JSON object with exactly these fields:

{{
  "intent": "conversation",
  "emotion": "neutral",
  "importance": "low",
  "entities": [],
  "projects": [],
  "goals": [],
  "memory_candidates": [],
  "confidence": 0.0
}}

Allowed intent values:
- conversation
- planning
- creative
- action
- store_memory
- recall_memory
- continue_context

Allowed importance values:
- low
- medium
- high

Each memory candidate must use this format:

{{
  "type": "fact | preference | interest | goal | project",
  "key": "short_machine_readable_key",
  "value": "the learned value",
  "confidence": 0.0
}}

Return valid JSON only.
Do not include Markdown or explanations.
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are AURA's structured language "
                    "understanding system."
                ),
                response_mime_type="application/json"
            )
        )

        if not response.text:
            raise RuntimeError(
                "Gemini returned an empty analysis."
            )

        try:
            return json.loads(response.text)

        except json.JSONDecodeError as error:
            raise ValueError(
                "Gemini returned invalid JSON."
            ) from error