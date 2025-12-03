"""Product design agent - agent ID: agent-12093926-0f0f-4776-b6b0-6c11721a1b07"""
from agents.base_agent import BaseAgent
from config.settings import settings


class ProductDesignAgent(BaseAgent):
    """Agent specialized for product design tasks."""

    # Use the existing agent ID from environment
    AGENT_ID = settings.AGENT_PRODUCT_DESIGN or "agent-12093926-0f0f-4776-b6b0-6c11721a1b07"

    def __init__(self):
        """Initialize with the product design agent ID."""
        super().__init__(self.AGENT_ID)

    def get_design_feedback(self, design_description: str) -> str:
        """
        Get design feedback from the agent.

        Args:
            design_description: Description of the design to review

        Returns:
            str: Feedback and suggestions
        """
        prompt = f"Please provide detailed feedback on this design: {design_description}"
        return self.send_message(prompt)

    def suggest_improvements(self, current_design: str) -> str:
        """
        Get suggestions for design improvements.

        Args:
            current_design: Description of the current design

        Returns:
            str: Suggested improvements
        """
        prompt = f"Based on this current design: {current_design}, what improvements would you suggest?"
        return self.send_message(prompt)
