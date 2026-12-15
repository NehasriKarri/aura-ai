"""
Learning Engine

Learns durable information from
AURA's Understanding Engine.

Responsible for:
- confidence filtering
- memory key normalization
- memory operation selection
- duplicate prevention
- merging
- replacing
- removing
- PCM synchronization
"""


class LearningEngine:

    MIN_CONFIDENCE = 0.90

    KEY_ALIASES = {

        "favorite_genre": "favorite_genres",
        "liked_genre": "favorite_genres",
        "liked_genres": "favorite_genres",
        "preferred_genre": "favorite_genres",
        "preferred_genres": "favorite_genres",

        "book_to_read": "books_to_read",
        "reading_list": "books_to_read",
        "saved_book": "books_to_read",
        "saved_books": "books_to_read"
    }

    MULTI_VALUE_KEYS = {
        "favorite_genres",
        "books_to_read",
        "interests",
        "skills"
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

    def __init__(
        self,
        memory_engine,
        pcm
    ):

        self.memory = memory_engine
        self.pcm = pcm

    def normalize_key(
        self,
        key
    ):
        """
        Convert related keys into
        canonical memory names.
        """

        key = (
            str(key)
            .strip()
            .lower()
            .replace(
                " ",
                "_"
            )
        )

        return self.KEY_ALIASES.get(
            key,
            key
        )

    def choose_mode(
        self,
        key,
        operation
    ):
        """
        Decide how MemoryEngine should
        handle the candidate.
        """

        operation = (
            str(operation or "auto")
            .strip()
            .lower()
        )

        operation = (
            self.OPERATION_ALIASES.get(
                operation,
                operation
            )
        )

        if operation == "remove":

            return "remove"

        if operation == "append":

            return "append"

        if operation == "replace":

            return "replace"

        if operation == "create":

            if key in self.MULTI_VALUE_KEYS:

                return "append"

            return "replace"

        # AUTO MODE

        if key in self.MULTI_VALUE_KEYS:

            return "append"

        return "replace"

    def learn(
        self,
        understanding,
        *,
        approved=False
    ):

        if approved is not True:
            return []

        learned = []

        candidates = understanding.get(
            "memory_candidates",
            []
        )

        for item in candidates:

            confidence = item.get(
                "confidence",
                0.0
            )

            try:

                confidence = float(
                    confidence
                )

            except (
                TypeError,
                ValueError
            ):

                confidence = 0.0

            if (
                confidence
                < self.MIN_CONFIDENCE
            ):

                continue

            raw_key = item.get(
                "key"
            )

            if not raw_key:

                continue

            value = item.get(
                "value"
            )

            operation = item.get(
                "operation",
                "auto"
            )

            key = self.normalize_key(
                raw_key
            )

            mode = self.choose_mode(
                key,
                operation
            )

            # Remove can intentionally use
            # value=None to remove a whole key.
            if (
                value is None
                and mode != "remove"
            ):

                continue

            result = self.memory.remember_fact(
                key,
                value,
                mode=mode
            )

            if result["status"] in {
                "duplicate",
                "not_found"
            }:

                continue

            learned.append(
                {
                    "key": key,
                    "value": result.get(
                        "value"
                    ),
                    "status": result[
                        "status"
                    ],
                    "operation": mode
                }
            )

        if learned:

            facts = (
                self.memory.get_all_facts()
            )

            self.pcm.learn_from_memory(
                facts
            )

        return learned
           
             
             
           
               
  
