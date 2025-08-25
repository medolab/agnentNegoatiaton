# Three-Agent Harry Potter Card Negotiation

This project demonstrates a **three-agent negotiation system** using OpenAI models.
Three agents negotiate the price of a **Harry Potter trading card** until they either reach an agreement or stop after a maximum number of rounds.

* **Agent 1** lowers the price slightly toward agreement.
* **Agent 2** raises the price slightly toward agreement.
* **Agent 3** acts as a mediator by moving toward the midpoint of the others' offers.

## Features

* Uses [OpenAI Responses API](https://platform.openai.com/docs) for natural language decision-making.
* Three negotiation strategies: lowering, raising, mediating.
* Negotiation ends early if any agent accepts an offer within a ±5 threshold.
* Structured JSON communication between agents.

## Project Structure

```
.
├── Agent.py          # Agent class (wrapper around OpenAI API)
├── Prompt.py         # Prompt templates for negotiation agents
├── agent3agent.py    # Main script running the 3-way negotiation
├── requirements.txt  # Python dependencies
├── .env              # Contains your OpenAI API key (not committed to Git)
└── .gitignore        # Ensures .env and venv are not pushed
```

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd agentNegotiation
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate   # On Ubuntu/macOS
venv\Scripts\activate      # On Windows (PowerShell)
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your `.env`

Create a `.env` file in the root of the project:

```
OPENAI_API_KEY=your_api_key_here
```


## Run the negotiation

```bash
python3 agent3agent.py
```

You’ll see agents taking turns making offers until:

* One agent accepts, or
* Maximum rounds are reached.

## Requirements

Add these to your `requirements.txt`:

```
openai
python-dotenv
requests
```

(Optional: generate via `pip freeze > requirements.txt` after installing packages.)

## Security

* `.env` contains your private API key. Do **not** share or push it.
* `.gitignore` excludes `.env` and `venv/`.

## License

MIT License. Free to use and modify.
