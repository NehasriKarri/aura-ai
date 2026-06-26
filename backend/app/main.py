"""
AURA - Adaptive User Reasoning Assistant

Version: 0.1.0
Author: Radha
"""

APP_NAME = "AURA"
VERSION = "0.1.0"
MISSION = "Reduce cognitive load, not increase it."


def startup():
    print("=" * 50)
    print(f"Welcome to {APP_NAME}")
    print(f"Version : {VERSION}")
    print()
    print(MISSION)
    print("=" * 50)


def main():
    startup()


if __name__ == "__main__":
    main()