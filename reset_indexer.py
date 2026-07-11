from connection import azure_indexer_client

azure_indexer_client.reset_indexer("chatbot-indexer")
print("Indexer reset!")

azure_indexer_client.run_indexer("chatbot-indexer")
print("Indexer triggered!")