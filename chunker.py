from pathlib import Path
import re
import tiktoken

folder_path = Path(__file__).parent / "data"

def read_file(file_name: str) -> str:
    file_path = folder_path / file_name
    with open(file_path, "r") as file:
        content = file.read()
    return content

def fixed_chunker(file_name: str, chunk_size: int = 100) -> list[str]:
    content = read_file(file_name)
    chunks = []
    for i in range(0, len(content), chunk_size):
        chunk = content[i:i + chunk_size]
        chunks.append(chunk)
    return chunks
    
def overlap_chunker(file_name: str, chunk_size: int = 100, overlap: int = 10) -> list[str]:
    content = read_file(file_name)
    chunks = []
    for i in range(0, len(content), chunk_size - overlap):
        chunk = content[i:i + chunk_size]
        chunks.append(chunk)
    return chunks
    

def sentence_chunker(file_name:str) -> list[str]:
    content = read_file(file_name)
    chunks = re.split(r"(?<=[.!?])\s+", content)
    return chunks


def token_chunker(file_name:str, chunk_size: int = 100) -> list[str]:
    content = read_file(file_name)
    encoding = tiktoken.get_encoding("cl100k_base")
    tokens = encoding.encode(content)
    chunks = []
    start_index = 0
    while start_index < len(tokens):
        end_index = min(start_index + chunk_size, len(tokens))
        chunk_tokens = tokens[start_index:end_index]
        chunk_text = encoding.decode(chunk_tokens)
        chunks.append(chunk_text)
        start_index += chunk_size
    return chunks


def vector_search_chunker(file_name:str, chunk_size: int = 100, overlap: int = 10) -> list[str]:
    content = read_file(file_name)
    encoding = tiktoken.get_encoding("cl100k_base")
    tokens = encoding.encode(content)
    chunks = []
    start_index = 0
    while start_index < len(tokens):
        end_index = min(start_index + chunk_size, len(tokens))
        token_chunk = tokens[max(start_index-overlap, 0):end_index]
        text_chunk = encoding.decode(token_chunk)
        chunks.append(text_chunk)
        start_index += chunk_size
    return chunks

file_name = "pet_care_guide.txt"
"""
print("\n=== FIXED CHUNKER ===")
chunks = fixed_chunker(file_name, chunk_size=200)
for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i+1} ---")
    print(chunk)
print(f"Total: {len(chunks)} chunks")

print("\n=== SENTENCE CHUNKER ===")
chunks = sentence_chunker(file_name)
for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i+1} ---")
    print(chunk)
print(f"Total: {len(chunks)} chunks")

print("\n=== TOKEN CHUNKER ===")
chunks = token_chunker(file_name, chunk_size=50)
for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i+1} ---")
    print(chunk)
print(f"Total: {len(chunks)} chunks")
"""

print("\n=== VECTOR SEARCH CHUNKER ===")
chunks = vector_search_chunker(file_name, chunk_size = 50)
for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i+1} ---")
    print(chunk)
print(f"\nTotal chunks: {len(chunks)}")
