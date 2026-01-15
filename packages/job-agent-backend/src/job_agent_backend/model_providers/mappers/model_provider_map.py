"""Model name to provider mapping.

This mapping allows specifying just model_name without provider.
The provider will be auto-detected based on the model name.
"""

MODEL_PROVIDER_MAP = {
    # OpenAI models
    "gpt-4o-mini": "openai",
    # Ollama models
    "phi3:mini": "ollama",
    # Transformers models
    "sentence-transformers/distiluse-base-multilingual-cased-v2": "transformers",
    # AWS Bedrock models
    "anthropic.claude-3-sonnet-20240229-v1:0": "bedrock",
    "anthropic.claude-3-haiku-20240307-v1:0": "bedrock",
    "amazon.titan-embed-text-v2:0": "bedrock-embeddings",
}
