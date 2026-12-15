"""
AURA Core Application

Connects the Conversation Layer,
Understanding Engine,
Reasoning Engine,
Learning Engine,
Personal Cognitive Model,
Context Manager,
Cortex,
Skill Manager,
Memory,
Registry,
and AI Manager.
"""

import json

from ai.ai_manager import AIManager
from conversation.context_manager import ContextManager
from core.cortex import Cortex
from core.intent_extractor import IntentExtractor
from core.registry import ModuleRegistry
from learning.learning_engine import LearningEngine
from memory.memory_engine import MemoryEngine
from pcm.personal_context_model import PersonalCognitiveModel
from skills.skill_manager import SkillManager
from thinking.thinking_engine import ReasoningEngine
from understanding.understanding_engine import UnderstandingEngine


class Aura:

    def __init__(self):

        self.cortex = Cortex()
        self.registry = ModuleRegistry()

        self.ai = AIManager()

        self.memory = MemoryEngine()
        self.pcm = PersonalCognitiveModel()

        self.learning = LearningEngine(
            self.memory,
            self.pcm
        )

        self.context = ContextManager()

        self.intent_extractor = IntentExtractor()
        self.understanding = UnderstandingEngine()
        self.reasoning = ReasoningEngine()

        self.skill_manager = SkillManager()

    # ============================================================
    # MEMORY DISPLAY
    # ============================================================

    def _format_memories(self, facts):
        """
        Convert stored memory into a readable response.
        """

        if not facts:

            return (
                "I don't remember anything yet."
            )

        lines = [
            "Here's what I currently remember:",
            ""
        ]

        for key, value in facts.items():

            display_key = (
                key.replace(
                    "_",
                    " "
                ).title()
            )

            if isinstance(value, list):

                lines.append(
                    f"• {display_key}:"
                )

                for item in value:

                    lines.append(
                        f"  - {item}"
                    )

            else:

                lines.append(
                    f"• {display_key}: {value}"
                )

        return "\n".join(lines)

    # ============================================================
    # DETERMINISTIC MEMORY RECALL
    # ============================================================

    def _is_memory_recall_request(
        self,
        request
    ):
        """
        Detect important direct memory recall commands
        without depending on the AI model.
        """

        normalized_request = (
            request
            .lower()
            .strip()
            .rstrip("?.!")
        )

        memory_recall_commands = {
            "what do you remember",
            "what do you remember about me",
            "what do you know about me",
            "show me what you remember",
            "show my memories",
            "show memories",
            "recall my memories"
        }

        return (
            normalized_request
            in memory_recall_commands
        )

    # ============================================================
    # MAIN PROCESS
    # ============================================================

    def process(
        self,
        request
    ):

        # --------------------------------------------------------
        # Save User Message
        # --------------------------------------------------------

        self.context.add_message(
            "user",
            request
        )

        # --------------------------------------------------------
        # Deterministic Memory Recall
        # --------------------------------------------------------

        if self._is_memory_recall_request(
            request
        ):

            facts = (
                self.memory.get_all_facts()
            )

            self.pcm.learn_from_memory(
                facts
            )

            response = (
                self._format_memories(
                    facts
                )
            )

            self.context.add_message(
                "assistant",
                response
            )

            print(
                "\n========== AURA ==========\n"
            )

            print(response)

            return

        # --------------------------------------------------------
        # Prepare Long-Term Memory Index
        # --------------------------------------------------------

        all_facts = (
            self.memory.get_all_facts()
        )

        # PCM knows the complete long-term memory.
        self.pcm.learn_from_memory(
            all_facts
        )

        pcm_snapshot = (
            self.pcm.snapshot()
        )

        available_memory_keys = list(
            all_facts.keys()
        )

        # --------------------------------------------------------
        # Initial Analysis Context
        # --------------------------------------------------------

        # Do not inject every long-term memory value
        # into the AI.
        #
        # Only expose the names of memories first.
        # The Understanding Engine then chooses
        # which memories are relevant.

        working_memory = (
            self.context.build_working_memory(
                memories={},
                pcm={},
                recent_limit=6
            )
        )

        working_memory[
            "available_memory_keys"
        ] = available_memory_keys

        print(
            "\n========== ANALYSIS CONTEXT =========="
        )

        print(
            json.dumps(
                working_memory,
                indent=2
            )
        )

        # --------------------------------------------------------
        # AI Understanding
        # --------------------------------------------------------

        analysis_messages = [
            {
                "role": "system",
                "content": (
                    "This is AURA's current "
                    "working memory:\n"
                    + json.dumps(
                        working_memory,
                        indent=2
                    )
                )
            },
            {
                "role": "user",
                "content": request
            }
        ]

        analysis = self.ai.analyze(
            messages=analysis_messages,
            task=(
                "Understand the user's latest message. "

                "Identify intent, emotion, importance, "
                "entities, projects, goals, "
                "memory candidates, relevant memory keys, "
                "and overall confidence. "

                "For every memory candidate include: "
                "key, value, confidence, and operation. "

                "The operation must be one of: "
                "create, append, replace, remove, or auto. "

                "Use create when the information is a "
                "completely new fact worth remembering. "

                "Use append when the user adds another "
                "item to an existing multi-value preference, "
                "interest, skill, list, or collection. "

                "For example, if favorite_genres already "
                "exists and the user says they also like "
                "horror, use append. "

                "Use replace when the user changes, "
                "updates, or corrects an existing "
                "single-value fact. "

                "For example, if favorite_color exists "
                "and the user says their favorite color "
                "is burgundy now, use replace. "

                "Use remove when the user explicitly "
                "says they no longer like something, "
                "wants something forgotten, or wants "
                "an item removed from memory. "

                "For example, if favorite_genres contains "
                "mystery novels and the user says they "
                "do not like mystery novels anymore, "
                "use remove with the value "
                "'mystery novels'. "

                "Use auto only when the correct memory "
                "operation cannot confidently be determined. "

                "Relevant memory keys must contain the "
                "exact names of stored facts that could "
                "help understand or answer the user's "
                "current message. "

                "Do not invent memories. "

                "Do not create memory candidates for "
                "temporary, trivial, or unimportant "
                "conversation details."
            )
        )

        understanding = (
            self.understanding.validate(
                analysis
            )
        )

        print(
            "\n========== UNDERSTANDING =========="
        )

        print(
            understanding
        )

        # --------------------------------------------------------
        # Relevant Memory Retrieval
        # --------------------------------------------------------

        relevant_keys = (
            understanding.get(
                "relevant_memory_keys",
                []
            )
        )

        relevant_facts = {}

        for key in relevant_keys:

            if key in all_facts:

                relevant_facts[key] = (
                    all_facts[key]
                )

        print(
            "\n========== RELEVANT MEMORY =========="
        )

        if relevant_facts:

            print(
                json.dumps(
                    relevant_facts,
                    indent=2
                )
            )

        else:

            print(
                "No relevant long-term memory."
            )

        # --------------------------------------------------------
        # Filtered Working Memory
        # --------------------------------------------------------

        working_memory = (
            self.context.build_working_memory(
                memories=relevant_facts,
                pcm={},
                recent_limit=6
            )
        )

        print(
            "\n========== FILTERED WORKING MEMORY =========="
        )

        print(
            json.dumps(
                working_memory,
                indent=2
            )
        )

        # --------------------------------------------------------
        # Automatic Learning
        # --------------------------------------------------------

        learned = self.learning.learn(
            understanding
        )

        if learned:

            print(
                "\n========== LEARNING =========="
            )

            for item in learned:

                print(
                    f"{item['status'].title()}: "
                    f"{item['key']} = "
                    f"{item.get('value')}"
                )

            print(
                "\n========== PCM =========="
            )

            print(
                self.pcm.snapshot()
            )

        # --------------------------------------------------------
        # Continue Conversation
        # --------------------------------------------------------

        if (
            understanding["intent"]
            == "continue_context"
        ):

            history = (
                self.context.get_history()
            )

            print(
                "\n========== CONTEXT =========="
            )

            if len(history) <= 1:

                response = (
                    "There isn't enough "
                    "conversation to continue yet."
                )

            else:

                previous = history[-2]

                response = (
                    "Continuing from your "
                    "previous message:\n\n"
                    f"{previous['content']}"
                )

            self.context.add_message(
                "assistant",
                response
            )

            print(response)

            return

        # --------------------------------------------------------
        # Reasoning
        # --------------------------------------------------------

        reasoning = (
            self.reasoning.reason(
                understanding
            )
        )

        print(
            "\n========== REASONING =========="
        )

        print(
            reasoning
        )

        # --------------------------------------------------------
        # Cortex
        # --------------------------------------------------------

        decision = (
            self.cortex.decide(
                understanding
            )
        )

        print(
            "\n========== CORTEX =========="
        )

        print(
            decision
        )

        # --------------------------------------------------------
        # Skill Manager
        # --------------------------------------------------------

        self.skill_manager.execute(
            decision
        )

        # --------------------------------------------------------
        # Explicit Memory Storage
        # --------------------------------------------------------

        if (
            decision["intent"]
            == "store_memory"
        ):

            # If Learning Engine already handled
            # the memory candidate, do not save
            # the same information a second time.

            if learned:

                response = (
                    "I'll remember that."
                )

                self.context.add_message(
                    "assistant",
                    response
                )

                print(
                    "\n========== AURA ==========\n"
                )

                print(response)

                return

            # Fallback for older/simple
            # memory extraction.

            fact = (
                self.intent_extractor
                .extract_memory_fact(
                    request
                )
            )

            if fact:

                raw_key = fact.get(
                    "key"
                )

                value = fact.get(
                    "value"
                )

                if (
                    raw_key
                    and value is not None
                ):

                    key = (
                        self.learning
                        .normalize_key(
                            raw_key
                        )
                    )

                    mode = (
                        self.learning
                        .choose_mode(
                            key,
                            "auto"
                        )
                    )

                    result = (
                        self.memory.remember_fact(
                            key,
                            value,
                            mode=mode
                        )
                    )

                    facts = (
                        self.memory.get_all_facts()
                    )

                    self.pcm.learn_from_memory(
                        facts
                    )

                    status = result.get(
                        "status"
                    )

                    if status == "duplicate":

                        response = (
                            "I already remember that."
                        )

                    else:

                        response = (
                            "I'll remember that."
                        )

                    self.context.add_message(
                        "assistant",
                        response
                    )

                    print(
                        "\n========== PCM =========="
                    )

                    print(
                        self.pcm.snapshot()
                    )

                    print(
                        "\n========== AURA ==========\n"
                    )

                    print(response)

                    return

        # --------------------------------------------------------
        # Recall Memory
        # --------------------------------------------------------

        if (
            decision["intent"]
            == "recall_memory"
        ):

            facts = (
                self.memory.get_all_facts()
            )

            self.pcm.learn_from_memory(
                facts
            )

            response = (
                self._format_memories(
                    facts
                )
            )

            self.context.add_message(
                "assistant",
                response
            )

            print(
                "\n========== PCM =========="
            )

            print(
                self.pcm.snapshot()
            )

            print(
                "\n========== AURA ==========\n"
            )

            print(response)

            return

        # --------------------------------------------------------
        # AI Chat With Filtered Working Memory
        # --------------------------------------------------------

        chat_messages = [
            {
                "role": "system",
                "content": (
                    "This is AURA's current "
                    "working memory:\n"
                    + json.dumps(
                        working_memory,
                        indent=2
                    )
                )
            },
            {
                "role": "user",
                "content": request
            }
        ]

        response = self.ai.chat(
            messages=chat_messages,
            system_prompt="""
You are AURA.

You are an intelligent, warm, supportive personal AI assistant.

Use the provided working memory when it is relevant.

Maintain continuity with the recent conversation.

Use long-term memories naturally when they are useful.

Do not mention Gemini.

Do not invent memories.

Do not claim something was stored in memory unless AURA's memory system actually stored it.

Do not assume an old interest or preference is permanent.

If the user updates or changes a preference, respect the newest information.

Answer clearly and naturally.
"""
        )

        self.context.add_message(
            "assistant",
            response
        )

        print(
            "\n========== AI =========="
        )

        print(response)


# ================================================================
# TERMINAL APPLICATION
# ================================================================

if __name__ == "__main__":

    aura = Aura()

    print(
        "\n=============================="
    )

    print(
        "       AURA is online"
    )

    print(
        "=============================="
    )

    print(
        "Type 'exit' to stop.\n"
    )

    while True:

        request = input(
            "You: "
        ).strip()

        if request.lower() in {
            "exit",
            "quit"
        }:

            print(
                "\nAURA shutting down."
            )

            break

        if not request:

            continue

        try:

            aura.process(
                request
            )

        except KeyboardInterrupt:

            print(
                "\nAURA shutting down."
            )

            break

        except Exception as error:

            print(
                "\nAURA encountered an error:"
            )

            print(error)