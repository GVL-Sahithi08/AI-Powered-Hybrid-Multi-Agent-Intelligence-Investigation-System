

from dotenv import load_dotenv

# Load API key from .env
load_dotenv(dotenv_path=".env", override=True)

# Import our IntelliScope Research Agent
from agents.research_agent import research_agent


if __name__ == "__main__":

    print("\n===== INTELLISCOPE RESEARCH AGENT =====\n")

    research_agent.print_response(
        "Explain the impact of Artificial Intelligence "
        "on employment opportunities in India. "
        "Present both positive and negative perspectives."
    )
