import os
import importlib

# adds all endpoint .py files to wildcard import (*)
__all__ = []

# Dynamically import each module and add 'bp' to __all__ if it exists
for f in os.listdir(os.path.dirname(__file__)):
    if f.endswith('.py') and f != '__init__.py':
        module_name = f[:-3]
        module = importlib.import_module(f'endpoints.{module_name}')
        if hasattr(module, 'bp'):
            __all__.append(module_name)