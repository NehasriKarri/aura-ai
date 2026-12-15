"""
Memory Engine

Responsible for storing, updating,
merging, removing, searching, and retrieving
persistent user memory.
"""

import json
from pathlib import Path


class MemoryEngine:

    def __init__(self):

        self.memory_file = (
            Path(__file__).parent
            / "data"
            / "user_memory.json"
        )

    def load(self):
        """
        Load memory from disk.
        """

        if not self.memory_file.exists():

            return {
                "facts": {}
            }

        with open(
            self.memory_file,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def save(self, memory):
        """
        Save memory to disk.
        """

        self.memory_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            self.memory_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                memory,
                file,
                indent=4,
                ensure_ascii=False
            )

    def _same_value(self, first, second):
        """
        Compare values safely.

        Strings are compared case-insensitively.
        """

        if (
            isinstance(first, str)
            and isinstance(second, str)
        ):

            return (
                first.strip().lower()
                ==
                second.strip().lower()
            )

        return first == second

    def remember_fact(
        self,
        key,
        value,
        mode="replace"
    ):
        """
        Store, update, merge, or remove a fact.

        Modes:
        replace
        append
        remove
        """

        memory = self.load()

        facts = memory.setdefault(
            "facts",
            {}
        )

        mode = (
            str(mode)
            .lower()
            .strip()
        )

        # ----------------------------
        # Remove Memory
        # ----------------------------

        if mode == "remove":

            return self.remove_fact(
                key,
                value
            )

        existing = facts.get(key)

        # ----------------------------
        # Create New Memory
        # ----------------------------

        if existing is None:

            facts[key] = value

            self.save(memory)

            return {
                "status": "created",
                "key": key,
                "value": value
            }

        # ----------------------------
        # Duplicate Scalar
        # ----------------------------

        if self._same_value(
            existing,
            value
        ):

            return {
                "status": "duplicate",
                "key": key,
                "value": existing
            }

        # ----------------------------
        # Append / Merge
        # ----------------------------

        if mode == "append":

            if isinstance(
                existing,
                list
            ):

                values_to_add = (
                    value
                    if isinstance(value, list)
                    else [value]
                )

                changed = False

                for new_value in values_to_add:

                    duplicate = any(
                        self._same_value(
                            old_value,
                            new_value
                        )
                        for old_value in existing
                    )

                    if not duplicate:

                        existing.append(
                            new_value
                        )

                        changed = True

                if not changed:

                    return {
                        "status": "duplicate",
                        "key": key,
                        "value": existing
                    }

                facts[key] = existing

            else:

                values = [
                    existing
                ]

                values_to_add = (
                    value
                    if isinstance(value, list)
                    else [value]
                )

                for new_value in values_to_add:

                    duplicate = any(
                        self._same_value(
                            old_value,
                            new_value
                        )
                        for old_value in values
                    )

                    if not duplicate:

                        values.append(
                            new_value
                        )

                facts[key] = values

            self.save(memory)

            return {
                "status": "merged",
                "key": key,
                "value": facts[key]
            }

        # ----------------------------
        # Replace Existing Memory
        # ----------------------------

        old_value = existing

        facts[key] = value

        self.save(memory)

        return {
            "status": "updated",
            "key": key,
            "old_value": old_value,
            "value": value
        }

    def remove_fact(
        self,
        key,
        value=None
    ):
        """
        Remove a complete memory or
        one item from a multi-value memory.
        """

        memory = self.load()

        facts = memory.setdefault(
            "facts",
            {}
        )

        if key not in facts:

            return {
                "status": "not_found",
                "key": key
            }

        existing = facts[key]

        # ----------------------------
        # Remove Entire Memory
        # ----------------------------

        if value is None:

            removed_value = facts.pop(
                key
            )

            self.save(memory)

            return {
                "status": "removed",
                "key": key,
                "value": removed_value
            }

        # ----------------------------
        # Remove Item From List
        # ----------------------------

        if isinstance(
            existing,
            list
        ):

            remaining = []

            removed = None

            for item in existing:

                if (
                    removed is None
                    and self._same_value(
                        item,
                        value
                    )
                ):

                    removed = item

                else:

                    remaining.append(
                        item
                    )

            if removed is None:

                return {
                    "status": "not_found",
                    "key": key,
                    "value": value
                }

            if remaining:

                facts[key] = remaining

            else:

                facts.pop(
                    key,
                    None
                )

            self.save(memory)

            return {
                "status": "removed",
                "key": key,
                "value": removed
            }

        # ----------------------------
        # Remove Scalar If It Matches
        # ----------------------------

        if self._same_value(
            existing,
            value
        ):

            removed_value = facts.pop(
                key
            )

            self.save(memory)

            return {
                "status": "removed",
                "key": key,
                "value": removed_value
            }

        return {
            "status": "not_found",
            "key": key,
            "value": value
        }

    def recall_fact(self, key):
        """
        Retrieve one stored fact.
        """

        memory = self.load()

        return memory.get(
            "facts",
            {}
        ).get(key)

    def get_all_facts(self):
        """
        Return all stored facts.
        """

        memory = self.load()

        return memory.get(
            "facts",
            {}
        )

    def search_facts(self, query):
        """
        Simple keyword memory search.

        Higher-level relevance selection
        is handled by AURA's Understanding Engine.
        """

        facts = self.get_all_facts()

        ignored_words = {
            "a",
            "an",
            "the",
            "me",
            "my",
            "i",
            "to",
            "for",
            "of",
            "in",
            "on",
            "is",
            "it",
            "and"
        }

        query_words = [
            word.lower().strip(
                ".,!?"
            )
            for word in query.split()
            if word.lower().strip(
                ".,!?"
            )
            not in ignored_words
        ]

        relevant = {}

        for key, value in facts.items():

            text = (
                key.replace(
                    "_",
                    " "
                )
                + " "
                + str(value)
            ).lower()

            text_words = text.split()

            for word in query_words:

                if word in text_words:

                    relevant[key] = value

                    break

        return relevant
        
       
    
       
   
