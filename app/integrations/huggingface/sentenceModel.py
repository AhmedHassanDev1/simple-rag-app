from sentence_transformers import SentenceTransformer

# model_name="BAAI/bge-small-en-v1.5"
model_name="BAAI/bge-m3"
model = SentenceTransformer(model_name, device="cpu")
print(model.device)