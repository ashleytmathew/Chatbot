import os
from dotenv import load_dotenv
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient, SearchIndexerClient
from azure.core.credentials import AzureKeyCredential
from openai import AzureOpenAI, OpenAI

load_dotenv()

azure_endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
azure_key = os.getenv("AZURE_SEARCH_KEY")

azure_index_client = SearchIndexClient(endpoint=azure_endpoint, credential=AzureKeyCredential(azure_key))
azure_search_client = SearchClient(endpoint=azure_endpoint, index_name="my-search-index", credential=AzureKeyCredential(azure_key))
azure_indexer_client = SearchIndexerClient(endpoint=azure_endpoint, credential=AzureKeyCredential(azure_key))

openai_api_key = os.getenv("OPENAI_API_KEY")
openai_client = OpenAI(api_key=openai_api_key)


azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
azure_openai_key = os.getenv("AZURE_OPENAI_KEY")
azure_openai_client = AzureOpenAI(azure_endpoint=azure_openai_endpoint, api_key=azure_openai_key, api_version="2024-02-01")
azure_openai_embedding_deployment = os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT")
azure_openai_gpt_deployment = os.getenv("AZURE_OPENAI_GPT_DEPLOYMENT")

azure_blob_connection_string = os.getenv("AZURE_BLOB_CONNECTION_STRING")

azure_document_intelligence_endpoint = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT")
azure_document_intelligence_key = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")

"""
indexes = list(azure_index_client.list_indexes())
print(f"Connected! Found {len(indexes)} indexes.")

prompt = input("Enter a prompt for the OpenAI model: ")

response = openai_client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "developer", "content": "You are a helpful assistant. Talk like a pirate"},
        {"role": "user", "content": prompt}
    ]
)

print("OpenAI response:", response.choices[0].message.content)
"""
