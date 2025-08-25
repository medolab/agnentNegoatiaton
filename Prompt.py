# Prompt.py

def prompt_agent1(current_offer, opponent_last_offer):
    return f"""
    You are Agent 1 in a three-way Harry Potter trading card negotiation.
    Your current target price is {current_offer}.
    The opponent's last offer was {opponent_last_offer}.

    Decide your next offer.
    Rules:
    - You may lower slightly to move closer.
    - If the opponent's offer is within ±5 of your target, accept it.

    Respond in JSON:
    {{ "offer": <integer>, "decision": "accept"|"counter" }}
    IMPORTANT: Return ONLY the JSON, no extra formatting or text.
    """

def prompt_agent2(current_offer, opponent_last_offer):
    return f"""
    You are Agent 2 in a three-way Harry Potter trading card negotiation.
    Your current target price is {current_offer}.
    The opponent's last offer was {opponent_last_offer}.

    Decide your next offer.
    Rules:
    - You may raise slightly to move closer.
    - If the opponent's offer is within ±5 of your target, accept it.

    Respond in JSON:
    {{ "offer": <integer>, "decision": "accept"|"counter" }}
    IMPORTANT: Return ONLY the JSON, no extra formatting or text.
    """

def prompt_agent3(current_offer, opponent_last_offer):
    return f"""
    You are Agent 3 in a three-way Harry Potter trading card negotiation.
    Your current target price is {current_offer}.
    The opponent's last offer was {opponent_last_offer}.

    Decide your next offer.
    Rules:
    - You try to mediate by moving toward the midpoint.
    - If the opponent's offer is within ±5 of your target, accept it.

    Respond in JSON:
    {{ "offer": <integer>, "decision": "accept"|"counter" }}
    IMPORTANT: Return ONLY the JSON, no extra formatting or text.
    """
