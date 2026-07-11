from connection import azure_openai_endpoint, azure_openai_key, azure_openai_embedding_deployment
from openai import AzureOpenAI

client = AzureOpenAI(
    azure_endpoint=azure_openai_endpoint,
    api_key=azure_openai_key,
    api_version="2024-02-01"
)

response = client.embeddings.create(
    model=azure_openai_embedding_deployment,
    input="test text"
)
print("Embedding generated successfully!")
print(f"Dimensions: {len(response.data[0].embedding)}")


