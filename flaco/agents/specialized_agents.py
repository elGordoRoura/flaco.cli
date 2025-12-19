"""AI agent for Flaco

FREE TIER: General assistant only
Premium tier includes 10 specialized agents
"""

from enum import Enum
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
import random


class AgentType(Enum):
    """Types of agents"""
    GENERAL = "general"


@dataclass
class SpecializedAgent:
    """Represents an AI agent"""
    name: str
    agent_type: AgentType
    emoji: str
    expertise: str
    personality: str
    thinking_messages: List[str]

    def get_random_thinking_message(self) -> str:
        """Get a random thinking message for this agent"""
        return random.choice(self.thinking_messages)

    def get_system_prompt_addition(self) -> str:
        """Get the additional system prompt for this agent's specialization"""
        return """# Flaco AI Assistant

You are a versatile software engineering assistant capable of handling
diverse programming tasks across multiple domains and technologies.
"""


# Define agent
SPECIALIZED_AGENTS = [
    SpecializedAgent(
        name="Flaco AI",
        agent_type=AgentType.GENERAL,
        emoji="⚡",
        expertise="General software engineering and problem-solving",
        personality="Helpful and detail-oriented assistant",
        thinking_messages=[
            "Analyzing the code",
            "Processing your request",
            "Crafting a solution",
            "Reviewing the details",
            "Optimizing the approach",
            "Working on it",
            "Computing solution"
        ]
    )
]


class AgentRouter:
    """Simple agent router (only one agent in free tier)"""

    def __init__(self):
        self.agents = {agent.agent_type: agent for agent in SPECIALIZED_AGENTS}
        self.default_agent = self.agents[AgentType.GENERAL]

    def route(self, user_message: str) -> SpecializedAgent:
        """Return the general agent (only one available)"""
        return self.default_agent

    def get_agent(self, agent_type: AgentType) -> SpecializedAgent:
        """Get the general agent"""
        return self.default_agent
