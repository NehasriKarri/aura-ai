"""
Intent Extractor

Converts simple natural language requests into structured data.
"""


class IntentExtractor:

    def extract_memory_fact(self, user_input: str):
        text = user_input.strip()

        prefixes = [
            "remember that my ",
            "remember that i ",
            "remember that ",
        ]

        lowered = text.lower()

        for prefix in prefixes:
            if lowered.startswith(prefix):
                content = text[len(prefix):].strip().rstrip(".")

                if " is " in content:
                    key, value = content.split(" is ", 1)
                    key = key.strip().replace(" ", "_")
                    value = value.strip()

                    return {
                        "key": key,
                        "value": value
                    }

        return None