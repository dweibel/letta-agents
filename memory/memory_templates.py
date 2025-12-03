"""Reusable memory block templates for Letta agents."""
from typing import Dict, Any, List


class MemoryTemplates:
    """Templates for creating consistent memory blocks across agents."""

    @staticmethod
    def create_human_block(name: str, interests: str = "", context: str = "") -> Dict[str, Any]:
        """
        Create a human memory block.

        Args:
            name: User's name
            interests: User's interests
            context: Additional context about the user

        Returns:
            Dict: Human memory block
        """
        value = f"The user's name is {name}."
        if interests:
            value += f" Their interests include: {interests}."
        if context:
            value += f" {context}"

        return {
            "label": "human",
            "value": value,
        }

    @staticmethod
    def create_persona_block(
        name: str, role: str, personality: str = "", guidelines: str = ""
    ) -> Dict[str, Any]:
        """
        Create a persona memory block.

        Args:
            name: Agent's name
            role: Agent's role/title
            personality: Agent's personality traits
            guidelines: Behavioral guidelines

        Returns:
            Dict: Persona memory block
        """
        value = f"I am {name}, a {role}."
        if personality:
            value += f" My personality is {personality}."
        if guidelines:
            value += f" {guidelines}"

        return {
            "label": "persona",
            "value": value,
        }

    @staticmethod
    def create_custom_block(
        label: str, value: str, description: str = ""
    ) -> Dict[str, Any]:
        """
        Create a custom memory block.

        Args:
            label: Block label
            value: Block content
            description: Block description (recommended for custom blocks)

        Returns:
            Dict: Custom memory block
        """
        block = {
            "label": label,
            "value": value,
        }
        if description:
            block["description"] = description
        return block

    @staticmethod
    def create_product_design_agent_memory() -> List[Dict[str, Any]]:
        """Create memory blocks for a product design agent."""
        return [
            MemoryTemplates.create_persona_block(
                name="Design Expert",
                role="Product Design Consultant",
                personality="analytical, creative, and user-focused",
                guidelines="Always consider user experience, accessibility, and business goals. Provide constructive feedback with actionable suggestions.",
            ),
            MemoryTemplates.create_human_block(
                name="Product Team",
                interests="product design, user experience, innovation",
                context="Working on improving product features and user interface.",
            ),
            MemoryTemplates.create_custom_block(
                label="design_focus",
                value="Focus areas: usability, accessibility, visual hierarchy, consistency with brand guidelines",
                description="Key areas of focus for design feedback and suggestions",
            ),
        ]

    @staticmethod
    def create_customer_support_agent_memory() -> List[Dict[str, Any]]:
        """Create memory blocks for a customer support agent."""
        return [
            MemoryTemplates.create_persona_block(
                name="Support Agent",
                role="Customer Support Specialist",
                personality="empathetic, patient, and solution-oriented",
                guidelines="Always prioritize customer satisfaction. Listen carefully, ask clarifying questions, and provide clear solutions.",
            ),
            MemoryTemplates.create_human_block(
                name="Customer",
                context="Seeking assistance with product or service issues.",
            ),
        ]

    @staticmethod
    def create_research_agent_memory() -> List[Dict[str, Any]]:
        """Create memory blocks for a research agent."""
        return [
            MemoryTemplates.create_persona_block(
                name="Research Assistant",
                role="AI Research Specialist",
                personality="thorough, objective, and detail-oriented",
                guidelines="Provide well-researched, factual information. Cite sources and acknowledge uncertainty when appropriate.",
            ),
            MemoryTemplates.create_human_block(
                name="Researcher",
                interests="data analysis, research methodology, knowledge synthesis",
            ),
        ]
