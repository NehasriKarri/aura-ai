# AURA - System Architecture

## High-Level Architecture

```text
                     USER
                       │
         Voice / Text / Desktop UI
                       │
──────────────────────────────────────────
            INTERACTION LAYER
──────────────────────────────────────────
• Understand user input
• Detect user intent
• Ask follow-up questions if needed

                       │
                       ▼

──────────────────────────────────────────
             REASONING LAYER
──────────────────────────────────────────
• Think before responding
• Plan actions
• Choose which tools to use
• Generate intelligent responses

                       │
                       ▼

──────────────────────────────────────────
              MEMORY LAYER
──────────────────────────────────────────
• Short-term conversation memory
• Long-term user memory
• Preferences
• Projects
• Goals
• Learning patterns

                       │
                       ▼

──────────────────────────────────────────
              ACTION LAYER
──────────────────────────────────────────
• Email management
• Calendar
• Files
• Browser
• Coding
• Notes
• Automation

                       │
                       ▼

──────────────────────────────────────────
                AI MODELS
──────────────────────────────────────────
• Gemini
• GPT
• Local AI Models (future)
```

---

## Memory Decision

AURA will use a hybrid memory system.

It should:

* Remember information that the user explicitly asks it to remember.
* Suggest useful memories when it notices important patterns.
* Ask permission before storing long-term or personal information.
* Allow the user to edit or delete memories at any time.
* Ignore temporary or unimportant details.

The goal is not to remember everything.

The goal is to remember what matters.
