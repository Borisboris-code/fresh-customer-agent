
import ollama

response = ollama.embed(
    model="nomic-embed-text",
    input="鮮物本舖提供新鮮水產品"
)

embedding = response["embeddings"][0]

print("向量維度：", len(embedding))
print("向量前 10 個數值：", embedding[:10])
