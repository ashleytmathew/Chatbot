from ingest import ingest, upload_to_search
from query import get_response, query_rewrite, query_search_index
from chat_session import ChatSession

if __name__ == "__main__":
    chat_session = ChatSession()
"""
    action = input("query or upload?")
    if chat_session.action == "upload":
        file_name = input("Enter the filename to upload (e.g. pet_data.json): ")
        vector_data = ingest(file_name)
        upload_to_search(vector_data)
        print(f"Uploaded {len(vector_data)} documents!")

    elif chat_session.action == "query":
"""
Continue = True

while Continue:
    prompt = input("Enter a prompt for the OpenAI model: ")
    revised_prompt = query_rewrite(prompt, chat_session.history)
#    print("Revised prompt for search index:", revised_prompt)

    search_index_results = query_search_index(revised_prompt)
    response = get_response(revised_prompt, search_index_results, chat_session.history)
    print("OpenAI response:", response)

    chat_session.history.append({"role": "user", "content": prompt})
    chat_session.history.append({"role": "assistant", "content": response})

    cont = input("Continue? (Y/N): ")
    if cont.lower() != "y":
        Continue = False
