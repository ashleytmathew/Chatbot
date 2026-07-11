from connection import azure_indexer_client, azure_openai_endpoint, azure_openai_key, azure_openai_embedding_deployment, azure_openai_gpt_deployment
from azure.search.documents.indexes.models import (
    AzureOpenAIEmbeddingSkill,
    InputFieldMappingEntry,
    OutputFieldMappingEntry,
    SearchIndexerSkillset,
    SplitSkill,
    SearchIndexerIndexProjection,
    SearchIndexerIndexProjectionSelector,
    SearchIndexerIndexProjectionsParameters,
    DocumentExtractionSkill
)

doc_extraction_skill = DocumentExtractionSkill(
    name="doc-extraction-skill",
    description="Extracts text and metadata from documents",
    inputs = [InputFieldMappingEntry(name='file_data', source= "/document/file_data")],
    outputs = [OutputFieldMappingEntry(name="content", target_name="extracted_content")]
)

split_skill = SplitSkill(
    name="split-skill",
    description="Split document into chunks",
    text_split_mode="pages",
    maximum_page_length=300,
    page_overlap_length=50,
    inputs=[InputFieldMappingEntry(name="text", source="/document/extracted_content")],
    outputs=[OutputFieldMappingEntry(name="textItems", target_name="pages")]
)

embedding_skill = AzureOpenAIEmbeddingSkill(
    name="embedding-skill",
    description="Generates embeddings for document content",
    context="/document/pages/*",
    resource_url=azure_openai_endpoint,
    deployment_name=azure_openai_embedding_deployment,
    model_name=azure_openai_embedding_deployment,
    api_key=azure_openai_key,
    inputs=[InputFieldMappingEntry(name="text", source="/document/pages/*")],
    outputs=[OutputFieldMappingEntry(name="embedding", target_name="content_vector")]
)

index_projections = SearchIndexerIndexProjection(
    selectors=[
        SearchIndexerIndexProjectionSelector(
            target_index_name="my-search-index",
            parent_key_field_name="parent_id",
            source_context="/document/pages/*",
            mappings=[
                InputFieldMappingEntry(name="content", source="/document/pages/*"),
                InputFieldMappingEntry(name="content_vector", source="/document/pages/*/content_vector"),
                InputFieldMappingEntry(name="source", source="/document/metadata_storage_name")
            ]
        )
    ],
    parameters=SearchIndexerIndexProjectionsParameters(
        projection_mode="skipIndexingParentDocuments"
    )
)

skillset = SearchIndexerSkillset(
    name="chatbot-skillset",
    description="Skillset for chatbot documents",
    skills=[doc_extraction_skill, split_skill, embedding_skill],
    index_projection=index_projections
)

try:
    azure_indexer_client.delete_skillset("chatbot-skillset")
    print("Old skillset deleted!")
except Exception as e:
    print(f"Error deleting skillset: {e}")

try:
    azure_indexer_client.create_skillset(skillset)
    print("New skillset created!")
except Exception as e:
    print(f"Error creating skillset: {e}")