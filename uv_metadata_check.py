
# /// script
# requires-python = ">=3.11"
# dependencies = ["openai", "playwright"]
# ///

import openai
from importlib.metadata import version

print("PEP 723 metadata detected successfully!")
print("OpenAI:", openai.__version__)
print("Playwright:", version("playwright"))
