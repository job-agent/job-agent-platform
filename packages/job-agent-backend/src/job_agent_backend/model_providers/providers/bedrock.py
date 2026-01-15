"""AWS Bedrock provider implementation for LLM/chat models."""

import os
from typing import Any, Optional

from .base import BaseModelProvider
from ..contracts.provider_interface import ModelInstance


class BedrockProvider(BaseModelProvider):
    """AWS Bedrock model provider using LangChain's ChatBedrock.

    Uses boto3 credentials chain (environment variables, IAM role, etc.)
    for authentication. In ECS, the task role provides credentials automatically.
    """

    def __init__(
        self,
        model_name: str = "anthropic.claude-3-sonnet-20240229-v1:0",
        temperature: float = 0.0,
        region: Optional[str] = None,
        **kwargs: Any,
    ):
        """Initialize Bedrock provider.

        Args:
            model_name: Bedrock model ID (e.g., 'anthropic.claude-3-sonnet-20240229-v1:0')
            temperature: Temperature for generation
            region: AWS region (defaults to AWS_REGION env var or us-east-1)
            **kwargs: Additional ChatBedrock parameters
        """
        super().__init__(model_name, temperature, **kwargs)
        self.region = region or os.getenv("AWS_REGION", "us-east-1")

    def get_model(self) -> ModelInstance:
        """Get ChatBedrock model instance."""
        try:
            from langchain_aws import ChatBedrock
        except ImportError:
            raise ImportError(
                "langchain-aws not installed. Install it with: pip install langchain-aws"
            )

        return ChatBedrock(
            model_id=self.model_name,
            model_kwargs={"temperature": self.temperature},
            region_name=self.region,
            **self.kwargs,
        )
