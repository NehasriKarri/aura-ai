"""
Base Module

Every AURA module inherits from this class.
"""


class Module:

    def __init__(self, name):

        self.name = name

    def execute(self, request):

        raise NotImplementedError