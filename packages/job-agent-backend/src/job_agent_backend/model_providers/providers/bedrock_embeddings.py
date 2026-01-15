"""AWS Bedrock embeddings provider implementation."""

import os
from typing import Any, Optional

from .base import BaseModelProvider
from ..contracts.provider_interface import ModelInstance


class BedrockEmbeddingsProvider(BaseModelProvider):
    """AWS Bedrock Titan Embeddings provider.

    Uses boto3 credentials chain (environment variables, IAM role, etc.)
    for authentication. In ECS, the task role provides credentials automatically.
    """

    def __init__(
        self,
        model_name: str = "amazon.titan-embed-text-v2:0",
        temperature: float = 0.0,
        region: Optional[str] = None,
        **kwargs: Any,
    ):
        """Initialize Bedrock Embeddings provider.

        Args:
            model_name: Bedrock embeddings model ID (e.g., 'amazon.titan-embed-text-v2:0')
            temperature: Not used for embeddings, kept for interface compatibility
            region: AWS region (defaults to AWS_REGION env var or us-east-1)
            **kwargs: Additional BedrockEmbeddings parameters
        """
        super().__init__(model_name, temperature, **kwargs)
        self.region = region or os.getenv("AWS_REGION", "us-east-1")

    def get_model(self) -> ModelInstance:
        """Get BedrockEmbeddings model instance."""
        try:
            from langchain_aws import BedrockEmbeddings
        except ImportError:
            raise ImportError(
                "langchain-aws not installed. Install it with: pip install langchain-aws"
            )

        return BedrockEmbeddings(
            model_id=self.model_name,
            region_name=self.region,
            **self.kwargs,
        )
