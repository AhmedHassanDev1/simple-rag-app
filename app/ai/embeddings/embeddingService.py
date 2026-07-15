from app.integrations.huggingface.sentenceModel import model


def create_embedding(chunks: list[str]):
    return model.encode(["Hello world"], batch_size=3, normalize_embeddings=True,show_progress_bar=True).tolist()
