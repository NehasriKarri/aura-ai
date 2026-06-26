"""
Module Registry

The Registry keeps track of every module available inside AURA.
The Cortex uses the Registry to discover capabilities instead of
hardcoding every module.
"""


class ModuleRegistry:

    def __init__(self):
        self.modules = {}

    def register(self, name, module):

        self.modules[name] = module

    def get(self, name):

        return self.modules.get(name)

    def list_modules(self):

        return list(self.modules.keys())