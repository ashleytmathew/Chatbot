from connection import openai_client, azure_search_client

class ChatSession:

    def __init__(self, action=None):
        self.azure_search_client = azure_search_client
        self.openai_client = openai_client
        self.action = action if action is not None else "query"
        self.history = [{"role": "system", "content": "You are a helpful assistant. "
                            "Only use data from the search index and chat history to respond. If search index results and chat history are insufficient to answer, say I do not know. Do not try to answer based on your own information"}]