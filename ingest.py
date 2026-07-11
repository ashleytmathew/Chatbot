import json
from pathlib import Path
from connection import openai_client, azure_search_client


def ingest(file):
    file_path = Path(__file__).parent / file
    with open(file_path) as f:
        data = json.load(f)
    vector_data = create_embeddings(data)
    return vector_data

def create_embeddings(data):
    vector_data = []
    for item in data:
        embedding = openai_client.embeddings.create(
            model = "text-embedding-3-small",
            input = item["content"],
            encoding_format = "float",
        )
        vector_data.append(
            {
                "id": item["id"],
                "content": item["content"],
                "category": item["category"],
                "content_vector": embedding.data[0].embedding
            }
        )
    return vector_data

def upload_to_search(vector_data):
        azure_search_client.upload_documents(documents=vector_data)
