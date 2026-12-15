"""
Understanding Engine

Validates and normalizes AI understanding.

Responsible for making sure AURA receives
a predictable understanding structure before
reasoning, learning, memory, or actions occur.
"""


class UnderstandingEngine:

    REQUIRED_FIELDS = [
        "intent",
        "emotion",
        "importance",
        "entities",
        "projects",
        "goals",
        "memory_candidates",
        "confidence"
    ]

    VALID_MEMORY_OPERATIONS = {
        "auto",
        "create",
        "append",
        "replace",
        "remove"
    }

    OPERATION_ALIASES = {
        "merge": "append",
        "add": "append",

        "update": "replace",
        "correct": "replace",
        "correction": "replace",

        "delete": "remove",
        "forget": "remove"
    }

    def __init__(self):
        pass

    def validate(self, analysis):
        """
        Validate and normalize AI understanding.
        """

        if not isinstance(analysis, dict):
            return self._fallback()

        for field in self.REQUIRED_FIELDS:

            if field not in analysis:
                return self._fallback()

        # ----------------------------
        # Normalize Basic Fields
        # ----------------------------

        if not isinstance(
            analysis.get("entities"),
            list
        ):
            analysis["entities"] = []

        if not isinstance(
            analysis.get("projects"),
            list
        ):
            analysis["projects"] = []

        if not isinstance(
            analysis.get("goals"),
            list
        ):
            analysis["goals"] = []

        # ----------------------------
        # Relevant Memory Keys
        # ----------------------------

        relevant_keys = analysis.get(
            "relevant_memory_keys",
            []
        )

        if not isinstance(
            relevant_keys,
            list
        ):
            relevant_keys = []

        analysis[
            "relevant_memory_keys"
        ] = relevant_keys

        # ----------------------------
        # Normalize Memory Candidates
        # ----------------------------

        candidates = analysis.get(
            "memory_candidates",
            []
        )

        if not isinstance(
            candidates,
            list
        ):
            candidates = []

        normalized_candidates = []

        for item in candidates:

            if not isinstance(
                item,
                dict
            ):
                continue

            key = item.get("key")
            value = item.get("value")

            confidence = item.get(
                "confidence",
                0.0
            )

            operation = item.get(
                "operation",
                "auto"
            )

            if not key:
                continue

            try:

                confidence = float(
                    confidence
                )

            except (
                TypeError,
                ValueError
            ):

                confidence = 0.0

            operation = (
                str(operation)
                .lower()
                .strip()
            )

            operation = (
                self.OPERATION_ALIASES.get(
                    operation,
                    operation
                )
            )

            if (
                operation
                not in
                self.VALID_MEMORY_OPERATIONS
            ):

                operation = "auto"

            normalized_candidates.append(
                {
                    "key": key,
                    "value": value,
                    "confidence": confidence,
                    "operation": operation
                }
            )

        analysis[
            "memory_candidates"
        ] = normalized_candidates

        # ----------------------------
        # Confidence
        # ----------------------------

        try:

            analysis["confidence"] = float(
                analysis.get(
                    "confidence",
                    0.0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            analysis["confidence"] = 0.0

        return analysis

    def _fallback(self):
        """
        Safe fallback structure when
        AI understanding is invalid.
        """

        return {
            "intent": "conversation",
            "emotion": "neutral",
            "importance": "low",
            "entities": [],
            "projects": [],
            "goals": [],
            "memory_candidates": [],
            "relevant_memory_keys": [],
            "confidence": 0.0
        }