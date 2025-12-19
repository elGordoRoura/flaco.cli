"""Tier configuration for Flaco

FREE TIER: Basic features
PREMIUM TIER: All features (upgrade required)
"""

# Tier configuration - change to "premium" for full features
TIER = "free"  # "free" or "premium"

# Feature flags based on tier
FEATURES = {
    "specialized_agents": TIER == "premium",  # 10 expert agents
    "agent_swarms": TIER == "premium",  # Multi-agent collaboration
    "custom_agents": TIER == "premium",  # Create custom agents
    "interactive_code_review": TIER == "premium",  # File selection & batch review
    "git_operations": TIER == "premium",  # Advanced git commands
    "project_management": TIER == "premium",  # Project commands
    "code_snippets": TIER == "premium",  # Snippet library
    "todo_management": TIER == "premium",  # Todo commands
    "quick_actions": TIER == "premium",  # Quick action shortcuts
    "advanced_scanning": TIER == "premium",  # Intelligence & scanning
    "unlimited_review": TIER == "premium",  # Unlimited file review
}

# Upgrade message
UPGRADE_MESSAGE = """
┌─────────────────────────────────────────────────┐
│ ⭐ This is a Premium Feature                   │
│                                                 │
│ Upgrade to Flaco Premium for:                  │
│ • 10 specialized AI agents                      │
│ • Agent swarms (multi-agent collaboration)     │
│ • Interactive code review with file selection  │
│ • Advanced git operations & project management │
│ • Code snippets library & todo management      │
│ • Unlimited batch code review                  │
│                                                 │
│ Learn more: https://flaco.ai/premium            │
└─────────────────────────────────────────────────┘
"""


def is_premium() -> bool:
    """Check if running premium tier"""
    return TIER == "premium"


def is_free() -> bool:
    """Check if running free tier"""
    return TIER == "free"


def require_premium(feature_name: str) -> bool:
    """Check if a feature is available"""
    return FEATURES.get(feature_name, False)


def show_upgrade_message():
    """Show upgrade message for premium features"""
    from rich.console import Console
    console = Console()
    console.print(UPGRADE_MESSAGE, style="yellow")
