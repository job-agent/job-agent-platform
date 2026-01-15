"""Local dependency injection container for model providers."""

import os
from typing import Any, Callable, Dict, List, Tuple

from dependency_injector import containers, providers

from .factory import ModelFactory
from ..contracts.model_factory_interface import IModelFactory
from .mappers import MODEL_PROVIDER_MAP, PROVIDER_MAP
from .providers import (
    OllamaProvider,
    TransformersProvider,
    BedrockProvider,
    BedrockEmbeddingsProvider,
)
from .providers.base import BaseModelProvider
from .registry import ModelRegistry
from .contracts.registry_interface import IModelRegistry


def _use_bedrock() -> bool:
    """Determine if Bedrock should be used based on environment.

    Returns True if:
    - USE_BEDROCK=true is set explicitly, OR
    - Running in AWS (AWS_EXECUTION_ENV is set by ECS)
    """
    use_bedrock_env = os.getenv("USE_BEDROCK", "").lower()
    if use_bedrock_env in ("true", "1", "yes"):
        return True
    if os.getenv("AWS_EXECUTION_ENV"):
        return True
    return False


def _get_llm_provider() -> BaseModelProvider:
    """Get the default LLM provider based on environment."""
    if _use_bedrock():
        return BedrockProvider(
            model_name="anthropic.claude-3-sonnet-20240229-v1:0",
            temperature=0.0,
        )
    return OllamaProvider(model_name="phi3:mini", temperature=0.0)


def _get_embedding_provider() -> BaseModelProvider:
    """Get the default embedding provider based on environment."""
    if _use_bedrock():
        return BedrockEmbeddingsProvider(
            model_name="amazon.titan-embed-text-v2:0",
        )
    return TransformersProvider(
        model_name="sentence-transformers/distiluse-base-multilingual-cased-v2",
        task="embedding",
    )


def _get_model_providers() -> List[Tuple[str, BaseModelProvider]]:
    """Build the list of pre-configured model providers."""
    llm_provider = _get_llm_provider()
    embedding_provider = _get_embedding_provider()

    return [
        ("skill-extraction", llm_provider),
        ("pii-removal", llm_provider),
        ("keyword-extraction", llm_provider),
        ("embedding", embedding_provider),
    ]


class ModelProvidersContainer(containers.DeclarativeContainer):
    """Container for model providers dependencies.

    This container manages all model provider components including
    the registry with pre-configured models and the model factory.

    Environment variables:
    - USE_BEDROCK: Set to 'true' to use AWS Bedrock instead of Ollama
    - AWS_EXECUTION_ENV: Automatically set by ECS, enables Bedrock
    """

    # Map providers (Object providers - return the dictionaries as-is)
    provider_map = providers.Object(PROVIDER_MAP)
    model_provider_map = providers.Object(MODEL_PROVIDER_MAP)

    # Model registry with pre-configured providers (environment-aware)
    model_registry = providers.Singleton(
        ModelRegistry,
        providers=_get_model_providers(),
    )

    # Model factory singleton - maintains model cache
    model_factory = providers.Singleton(
        ModelFactory,
        registry=model_registry,
        provider_map=provider_map,
        model_provider_map=model_provider_map,
    )


container = ModelProvidersContainer()


def get_model_factory() -> IModelFactory:
    """Get the model factory from the container."""
    return container.model_factory()


def get_model_registry() -> IModelRegistry:
    """Get the model registry from the container."""
    return container.model_registry()


# Type-safe dependency resolution mapping
_DEPENDENCY_MAP: Dict[type, Callable[[], Any]] = {
    IModelFactory: get_model_factory,
    IModelRegistry: get_model_registry,
}


def get(dependency_type: type) -> Any:
    """Get a dependency from the model providers container by its type.

    Note: For type-safe access, prefer using the specific getter functions:
    - get_model_factory() -> IModelFactory
    - get_model_registry() -> IModelRegistry

    Args:
        dependency_type: The type (interface or class) of the dependency to retrieve

    Returns:
        The resolved dependency instance

    Raises:
        KeyError: If the dependency type is not registered in the container

    Examples:
        from job_agent_backend.model_providers.container import get_model_factory

        factory = get_model_factory()
        model = factory.get_model(model_id="skill-extraction")
    """
    resolver = _DEPENDENCY_MAP.get(dependency_type)
    if resolver is None:
        dep_name = getattr(dependency_type, "__name__", str(dependency_type))
        available = ", ".join(t.__name__ for t in _DEPENDENCY_MAP.keys())
        raise KeyError(
            f"Dependency '{dep_name}' not found in container. Available types: {available}"
        )
    return resolver()
