from src.embeddings import EmbeddingModel

embedding_model = EmbeddingModel().get_embedding_model()

vector = embedding_model.embed_query("Hello Bosch")

print(type(vector))
print(len(vector))
print(vector[:10])