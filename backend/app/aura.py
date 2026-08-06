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

from ai.ai_manager import AIManager
from conversation.context_manager import ContextManager
from core.cortex import Cortex
from core.intent_extractor import IntentExtractor
from core.registry import ModuleRegistry
from learning.learning_engine import LearningEngine
from memory.memory_engine import MemoryEngine
from pcm.personal_cognitive_model import PersonalCognitiveModel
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

    def process(self, request):

        # ----------------------------
        # Save User Message
        # ----------------------------

        self.context.add_message(
            "user",
            request
        )

        messages = self.context.get_history()

        # ----------------------------
        # AI Understanding
        # ----------------------------

        analysis = self.ai.analyze(
            messages=messages,
            task=(
                "Understand the user's latest message. "
                "Identify intent, emotion, importance, "
                "entities, projects, goals, memory candidates, "
                "and overall confidence."
            )
        )

        understanding = self.understanding.validate(
            analysis
        )

        print("\n========== UNDERSTANDING ==========")
        print(understanding)

        # ----------------------------
        # Automatic Learning
        # ----------------------------

        learned = self.learning.learn(
            understanding
        )

        if learned:

            print("\n========== LEARNING ==========")

            for item in learned:

                print(
                    f"Learned: "
                    f"{item['key']} = {item['value']}"
                )

            print("\n========== PCM ==========")
            print(self.pcm.snapshot())

        # ----------------------------
        # Continue Conversation
        # ----------------------------

        if understanding["intent"] == "continue_context":

            history = self.context.get_history()

            print("\n========== CONTEXT ==========")

            if len(history) <= 1:

                response = (
                    "There isn't enough conversation "
                    "to continue yet."
                )

            else:

                previous = history[-2]

                response = (
                    "Continuing from your previous message:\n\n"
                    f"{previous['content']}"
                )

            self.context.add_message(
                "assistant",
                response
            )

            print(response)

            return

        # ----------------------------
        # Reasoning
        # ----------------------------

        reasoning = self.reasoning.reason(
            understanding
        )

        print("\n========== REASONING ==========")
        print(reasoning)

        # ----------------------------
        # Cortex
        # ----------------------------

        decision = self.cortex.decide(
            understanding
        )

        print("\n========== CORTEX ==========")
        print(decision)

        # ----------------------------
        # Skill Manager
        # ----------------------------

        self.skill_manager.execute(
            decision
        )

        # ----------------------------
        # Explicit Memory Storage
        # ----------------------------

        if decision["intent"] == "store_memory":

            fact = self.intent_extractor.extract_memory_fact(
                request
            )

            if fact:

                self.memory.remember_fact(
                    fact["key"],
                    fact["value"]
                )

                facts = self.memory.get_all_facts()

                self.pcm.learn_from_memory(
                    facts
                )

                response = (
                    f"I'll remember that your "
                    f"{fact['key'].replace('_', ' ')} "
                    f"is {fact['value']}."
                )

                self.context.add_message(
                    "assistant",
                    response
                )

                print("\n========== PCM ==========")
                print(self.pcm.snapshot())

                print("\n========== AURA ==========")
                print(response)

                return

        # ----------------------------
        # Recall Memory
        # ----------------------------

        if decision["intent"] == "recall_memory":

            facts = self.memory.get_all_facts()

            self.pcm.learn_from_memory(
                facts
            )

            print("\n========== PCM ==========")
            print(self.pcm.snapshot())

            response = (
                "Here's what I currently remember:"
            )

            self.context.add_message(
                "assistant",
                response
            )

            print("\n========== AURA ==========\n")
            print(response)
            print()

            if not facts:

                print(
                    "I don't remember anything yet."
                )

            else:

                for key, value in facts.items():

                    print(
                        f"• "
                        f"{key.replace('_', ' ').title()}: "
                        f"{value}"
                    )

            return

        # ----------------------------
        # AI Chat
        # ----------------------------

        messages = self.context.get_history()

        response = self.ai.chat(
            messages=messages,
            system_prompt="""
You are AURA.

You are an intelligent, warm, supportive personal AI assistant.

Use the recent conversation naturally.

Do not mention Gemini.

Be helpful without overwhelming the user.

Do not claim to remember information unless it exists in AURA's
provided context or memory.
"""
        )

        self.context.add_message(
            "assistant",
            response
        )

        print("\n========== AI ==========")
        print(response)