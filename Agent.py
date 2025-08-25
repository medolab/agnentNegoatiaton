# Agent.py
import os
import json
import re
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()
client = OpenAI()

class Agent:
    def __init__(self, model, name):
        """
        Initialize an agent.

        Args:
            model (str): OpenAI model name (e.g., 'gpt-4o')
            name (str): Agent's display name
        """
        self.model = model
        self.name = name

    def my_response(self, prompt):
        """
        Send a prompt to OpenAI and parse the JSON response.

        Args:
            prompt (str): The prompt string

        Returns:
            dict: Parsed JSON response with keys like 'offer' and 'decision'

        Raises:
            ValueError: If response is empty or invalid JSON
        """
        # Call OpenAI Responses API
        response = client.responses.create(
            model=self.model,
            input=prompt,
        )

        text = response.output_text.strip()

    
        # Remove triple backticks or ```json ... ```
        text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text, flags=re.MULTILINE).strip()

        if not text:
            raise ValueError(f"{self.name} returned an empty response")

        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            raise ValueError(f"{self.name} returned invalid JSON: {text}")

        return data
