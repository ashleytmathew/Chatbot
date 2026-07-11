from connection import azure_indexer_client

status = azure_indexer_client.get_indexer_status("chatbot-indexer")
print(f"Status: {status.last_result.status}")
print(f"Items processed: {status.last_result.item_count}")
print(f"Items failed: {status.last_result.failed_item_count}")

for warning in status.last_result.errors:
    print(f"Error: {warning.error_message}")

for warning in status.last_result.warnings:
    print(f"Warning: {warning.message}")
    