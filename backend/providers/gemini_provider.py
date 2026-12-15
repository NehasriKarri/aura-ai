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
    "relevant_memory_keys": [],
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

Intent classification rules:

- Use "recall_memory" ONLY when the user explicitly wants AURA to retrieve,
  state, list, or confirm something already remembered about them.

- A question can use personal memory WITHOUT being a recall_memory request.

- If the user asks for advice, recommendations, predictions, suggestions,
  opinions, or personalized help, use "conversation" unless another
  non-memory intent clearly fits.

Examples:

"What do you remember about me?"
-> intent: "recall_memory"

"What is my favorite genre?"
-> intent: "recall_memory"

"What kind of books would I probably enjoy?"
-> intent: "conversation"
-> relevant_memory_keys: ["favorite_genre"]

"What should I read next?"
-> intent: "conversation"
-> relevant_memory_keys: ["favorite_genre"]

"What color outfit would suit my style?"
-> intent: "conversation"
-> relevant_memory_keys: ["favorite_color"]

Important:
Relevant memory helps answer a request.
It does NOT automatically make the intent "recall_memory".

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

For relevant_memory_keys:

- Return only memory keys that already appear in working memory.
- Include stored facts that could help answer the latest message.
- Use exact stored key names.
- Do not invent memory keys.
- Return an empty list when no memory is relevant.

Example:

If memory contains:

{{
    "favorite_genre": "fantasy books",
    "favorite_color": "black"
}}

and the user asks:

"What should I read next?"

return:

"relevant_memory_keys": ["favorite_genre"]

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