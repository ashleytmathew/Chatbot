from pydoc import doc

from connection import openai_client, azure_search_client, azure_openai_client
from azure.search.documents.models import VectorizedQuery

def convert_to_embedding(prompt):
    embedding_response = azure_openai_client.embeddings.create(
        model = "text-embedding-3-small",
        input = prompt,
        encoding_format = "float",
    )
    return embedding_response.data[0].embedding

def query_search_index(prompt):
        my_prompt_vector = convert_to_embedding(prompt)
#        print(f"\n------------------\nPrompt vector:\n{my_prompt_vector}\n---------------------\n")
        vector_query = VectorizedQuery(
            vector=my_prompt_vector,          # The embedding array
            k_nearest_neighbors=2,            # Number of close matches to return (kNN)
            fields="content_vector"           # The target vector field name in your index
        )
        vector_matches = azure_search_client.search(search_text="", vector_queries=[vector_query])
        
        search_index_results = []
        for doc in vector_matches:
            if doc['@search.score'] > 0.5:
                search_index_results.append({"content": doc['content'], "score": doc['@search.score']})  # Filter results based on score threshol
        return search_index_results

def get_response(prompt, search_index_results, history):
#    print(f"\n----------- \n History:\n {history} \n ---------- \n Search Index Results: {search_index_results} \n ---------- \n Prompt: {prompt} \n ---------- \n")
    response = azure_openai_client.chat.completions.create(
        model="gpt-4o",
        messages=history+[
            {"role": "user", "content": f"Document context: {search_index_results} Question: {prompt}"}
        ]
    )
    return response.choices[0].message.content

def query_rewrite(prompt, history):
    new_prompt = azure_openai_client.chat.completions.create(
        model="gpt-4o",
        messages=[
                {"role": "system", "content": "You are a search query optimizer for a chatbot."
                    "Rewrite the user's question as a clear, standalone search query using conversation context. "
                    "Return only the rewritten query, no explanation."}
                ] + history + [
                {"role": "user", "content": f"Original prompt: {prompt}"}
                ]
    )
    return new_prompt.choices[0].message.content