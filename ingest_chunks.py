from pathlib import Path
import tiktoken
from connection import azure_search_client, azure_openai_client

file_name = "pet_care_guide.txt"

def read_file(file_name: str) -> str:
    file_path = Path(__file__).parent / "data" / file_name
    with open(file_path, "r") as file:
        content = file.read()
    return content

def vector_search_chunker(file_name:str, chunk_size: int = 50, overlap: int = 10) -> list[str]:
    content = read_file(file_name)
    encoding = tiktoken.get_encoding("cl100k_base")
    tokens = encoding.encode(content)
    print(f"Total characters: {len(content)}")
    print(f"Total tokens: {len(tokens)}")
    chunks = []
    start_index = 0
    while start_index < len(tokens):
        end_index = min(start_index + chunk_size, len(tokens))
        token_chunk = tokens[max(start_index-overlap, 0):end_index]
        text_chunk = encoding.decode(token_chunk)
        chunks.append(text_chunk)
        start_index += chunk_size
    return chunks

def create_embeddings(chunks):
    vector_data = []
    for i, chunk in enumerate(chunks):
        embedding = azure_openai_client.embeddings.create(
            model = "text-embedding-3-small",
            input = chunk,
            encoding_format = "float",
        )
        vector_data.append(
            {
                "id": f"chunk_{i}",
                "content": chunk,
                "source": str(file_name),
                "content_vector": embedding.data[0].embedding
            }
        )
    return vector_data

def ingest(file_name: str) -> list[dict]:
    chunks = vector_search_chunker(file_name)
    print(f"Total chunks: {len(chunks)}")
    vector_data = create_embeddings(chunks)
    return vector_data


def upload_to_search(file_name: str):
    document = ingest(file_name)
    try:
        azure_search_client.upload_documents(documents=document)
        print(f"Uploaded {len(document)} documents!")
    except Exception as e:
        print(f"Error uploading documents: {e}")

upload_to_search(file_name)