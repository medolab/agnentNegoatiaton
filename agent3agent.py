from Agent import Agent
from Prompt import prompt_agent1, prompt_agent2, prompt_agent3
import json

# Initial offers
agent1_price = 100
agent2_price = 50
agent3_price = 75
max_rounds = 10

Agent1 = Agent("gpt-4o", "Agent 1")
Agent2 = Agent("gpt-4o", "Agent 2")
Agent3 = Agent("gpt-4o", "Agent 3")

last_offer_a = agent1_price
last_offer_b = agent2_price
last_offer_c = agent3_price

for round_num in range(1, max_rounds + 1):
    print(f"\n--- Round {round_num} ---")

    # Agent 1's turn
    resp_a = Agent1.my_response(prompt_agent1(last_offer_a, (last_offer_b + last_offer_c) // 2))
    print("Agent 1:", resp_a)
    if resp_a["decision"] == "accept":
        print(f" Deal reached at {(last_offer_b + last_offer_c)//2} (Agent 1 accepted)")
        break
    last_offer_a = resp_a["offer"]

    # Agent 2's turn
    resp_b = Agent2.my_response(prompt_agent2(last_offer_b, (last_offer_a + last_offer_c) // 2))
    print("Agent 2:", resp_b)
    if resp_b["decision"] == "accept":
        print(f" Deal reached at {(last_offer_a + last_offer_c)//2} (Agent 2 accepted)")
        break
    last_offer_b = resp_b["offer"]

    # Agent 3's turn
    resp_c = Agent3.my_response(prompt_agent3(last_offer_c, (last_offer_a + last_offer_b) // 2))
    print("Agent 3:", resp_c)
    if resp_c["decision"] == "accept":
        print(f" Deal reached at {(last_offer_a + last_offer_b)//2} (Agent 3 accepted)")
        break
    last_offer_c = resp_c["offer"]

else:
    print(" No deal reached after max rounds.")
