from connection import azure_search_client

results = list(azure_search_client.search(search_text="*"))
print(f"Total documents: {len(results)}")
for doc in results:
    print(f"chunk_id: {doc['chunk_id']} | source: {doc['source']} | preview: {doc['content'][:300]}")


"""
from connection import azure_search_client, azure_openai_client
import os

embedding = azure_openai_client.embeddings.create(
    model=os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT"),
    input="what do cats eat"
).data[0].embedding

from azure.search.documents.models import VectorizedQuery

vector_query = VectorizedQuery(
    vector=embedding,
    k_nearest_neighbors=3,
    fields="content_vector"
)

results = list(azure_search_client.search(
    search_text="cats",
    vector_queries=[vector_query]
))

print(f"Total results: {len(results)}")
for doc in results:
    print(f"Score: {doc['@search.score']} | preview: {doc['content'][:50]}")
"""