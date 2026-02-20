"""Provider string to provider class mapping.

This mapping allows looking up provider classes by their string identifiers.
"""

from ..providers import OllamaProvider, TransformersProvider

PROVIDER_MAP = {
    "ollama": OllamaProvider,
    "transformers": TransformersProvider,
}
