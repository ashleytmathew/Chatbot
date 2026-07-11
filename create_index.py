from connection import azure_index_client
from azure.search.documents.indexes.models import SearchIndex, SimpleField, SearchableField, SearchField, SearchFieldDataType, VectorSearch, HnswAlgorithmConfiguration, VectorSearchProfile

Fields = [
    SearchField(name="chunk_id", type = SearchFieldDataType.String, key = True, analyzer_name = "keyword", searchable = True),
    SimpleField(name="parent_id", type = SearchFieldDataType.String, filterable = True),
    SearchableField(name="content", type = SearchFieldDataType.String),
    SimpleField(name="source", type = SearchFieldDataType.String, filterable = True),
    SimpleField(name="visibility", type=SearchFieldDataType.String, filterable=True),
    SimpleField(name="team_id", type=SearchFieldDataType.String, filterable=True),
    SimpleField(name="user_id", type=SearchFieldDataType.String, filterable=True),
    SearchField(
        name="content_vector",
        type = SearchFieldDataType.Collection(SearchFieldDataType.Single),
        searchable = True,
        retrievable = False,
        stored = True,
        vector_search_dimensions=1536,
        vector_search_profile_name = "my-vector-profile")
]

vector_search = VectorSearch(
    algorithms=[HnswAlgorithmConfiguration(name="my-hnsw")],
    profiles=[VectorSearchProfile(name="my-vector-profile", algorithm_configuration_name="my-hnsw")]
)

search_index = SearchIndex(name="my-search-index", fields=Fields, vector_search=vector_search)

# Delete old index if exists
try:
    azure_index_client.delete_index("my-search-index")
    print("Old index deleted!")
except Exception as e:
    print(f"Error deleting index: {e}")

# Create new index
try:
    azure_index_client.create_index(search_index)
    print("Index created successfully!")
except Exception as e:
    print(f"Error creating index: {e}")