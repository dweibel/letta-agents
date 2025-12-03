"""Unit tests for memory module."""
import pytest
from memory.memory_templates import MemoryTemplates


class TestMemoryTemplates:
    """Tests for MemoryTemplates class."""

    def test_create_human_block_minimal(self):
        """Test creating a human block with minimal parameters."""
        block = MemoryTemplates.create_human_block("Alice")

        assert block["label"] == "human"
        assert "Alice" in block["value"]
        assert block["value"].startswith("The user's name is Alice.")

    def test_create_human_block_with_interests(self):
        """Test creating a human block with interests."""
        block = MemoryTemplates.create_human_block(
            "Bob",
            interests="coding and AI",
        )

        assert block["label"] == "human"
        assert "Bob" in block["value"]
        assert "coding and AI" in block["value"]

    def test_create_human_block_with_context(self):
        """Test creating a human block with additional context."""
        block = MemoryTemplates.create_human_block(
            "Charlie",
            interests="design",
            context="Working on a web project.",
        )

        assert "Charlie" in block["value"]
        assert "design" in block["value"]
        assert "web project" in block["value"]

    def test_create_persona_block_minimal(self):
        """Test creating a persona block with minimal parameters."""
        block = MemoryTemplates.create_persona_block("Assistant", "AI Helper")

        assert block["label"] == "persona"
        assert "Assistant" in block["value"]
        assert "AI Helper" in block["value"]

    def test_create_persona_block_with_personality(self):
        """Test creating a persona block with personality traits."""
        block = MemoryTemplates.create_persona_block(
            "Expert",
            "Consultant",
            personality="knowledgeable and friendly",
        )

        assert "Expert" in block["value"]
        assert "Consultant" in block["value"]
        assert "knowledgeable and friendly" in block["value"]

    def test_create_persona_block_full(self):
        """Test creating a persona block with all parameters."""
        block = MemoryTemplates.create_persona_block(
            "Mentor",
            "Learning Coach",
            personality="patient and encouraging",
            guidelines="Always provide constructive feedback.",
        )

        assert "Mentor" in block["value"]
        assert "Learning Coach" in block["value"]
        assert "patient and encouraging" in block["value"]
        assert "constructive feedback" in block["value"]

    def test_create_custom_block_minimal(self):
        """Test creating a custom block with minimal parameters."""
        block = MemoryTemplates.create_custom_block("project", "Building an API")

        assert block["label"] == "project"
        assert block["value"] == "Building an API"
        assert "description" not in block

    def test_create_custom_block_with_description(self):
        """Test creating a custom block with description."""
        block = MemoryTemplates.create_custom_block(
            "context",
            "Sprint 1 - MVP development",
            description="Current sprint information",
        )

        assert block["label"] == "context"
        assert block["value"] == "Sprint 1 - MVP development"
        assert block["description"] == "Current sprint information"

    def test_create_product_design_agent_memory(self):
        """Test pre-configured product design agent memory."""
        memory = MemoryTemplates.create_product_design_agent_memory()

        assert len(memory) == 3
        assert memory[0]["label"] == "persona"
        assert memory[1]["label"] == "human"
        assert memory[2]["label"] == "design_focus"
        assert memory[2]["description"] is not None

    def test_create_customer_support_agent_memory(self):
        """Test pre-configured customer support agent memory."""
        memory = MemoryTemplates.create_customer_support_agent_memory()

        assert len(memory) == 2
        assert memory[0]["label"] == "persona"
        assert memory[0]["value"].find("Support") != -1
        assert memory[1]["label"] == "human"

    def test_create_research_agent_memory(self):
        """Test pre-configured research agent memory."""
        memory = MemoryTemplates.create_research_agent_memory()

        assert len(memory) == 2
        assert memory[0]["label"] == "persona"
        assert memory[0]["value"].find("Research") != -1
        assert memory[1]["label"] == "human"

    def test_memory_blocks_structure(self):
        """Test that all memory blocks have required structure."""
        blocks = [
            MemoryTemplates.create_human_block("User"),
            MemoryTemplates.create_persona_block("Agent", "Helper"),
            MemoryTemplates.create_custom_block("key", "value", "desc"),
        ]

        for block in blocks:
            assert "label" in block
            assert "value" in block
            assert isinstance(block["label"], str)
            assert isinstance(block["value"], str)
