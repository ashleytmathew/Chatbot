from connection import azure_indexer_client, azure_blob_connection_string
from azure.search.documents.indexes.models import FieldMapping, IndexingParameters, IndexingParametersConfiguration, SearchIndexer, SearchIndexerDataSourceConnection

#Delete old indexer if exists
try:
    azure_indexer_client.delete_indexer("chatbot-indexer")
    print("Old indexer deleted!")
except Exception as e:
    print(f"Error deleting indexer: {e}")

#Delete old data source connection if exists
try:
    azure_indexer_client.delete_data_source_connection("chatbot-blob-datasource")
    print("Old data source deleted!")
except Exception as e:
    print(f"Error deleting data source: {e}")


#Create data source connection for Azure Blob Storage
data_source = SearchIndexerDataSourceConnection(
    name="chatbot-blob-datasource",
    type="azureblob",
    connection_string=azure_blob_connection_string,
    container={"name": "chatbot-docs"}
)

try:
    azure_indexer_client.create_data_source_connection(data_source)
    print("New data source created!")
except Exception as e:
    print(f"Error creating data source: {e}")

#Create new indexer
Indexer = SearchIndexer(
    name = "chatbot-indexer",
    data_source_name = "chatbot-blob-datasource",
    target_index_name = "my-search-index",
    skillset_name = "chatbot-skillset",
    parameters=IndexingParameters(configuration=IndexingParametersConfiguration(allow_skillset_to_read_file_data=True))
)

try:
    azure_indexer_client.create_indexer(Indexer)
    print("New indexer created!")
except Exception as e:
    print(f"Error creating indexer: {e}")
