from pathlib import Path
import chromadb
import ollama

# 取得專案根目錄
BASE_DIR = Path(__file__).resolve().parent.parent

# 連接 ChromaDB
CHROMA_DIR = BASE_DIR / "chroma_db"
client = chromadb.PersistentClient(path=str(CHROMA_DIR))

# 取得知識庫
collection = client.get_collection(
    name="nice_store_knowledge"
)

# 設定 Embedding Model
EMBEDDING_MODEL = "nomic-embed-text"

# 顧客提出的問題
query = "鮮物本舖有販售哪些鯖魚商品？"

# 將問題轉換成 Embedding 向量
response = ollama.embed(
    model=EMBEDDING_MODEL,
    input=query
)

query_embedding = response["embeddings"][0]

print("問題：", query)
print("問題向量維度：", len(query_embedding))


# 從 ChromaDB 檢索相關資料
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=10,
    include=["documents", "distances", "metadatas"]
)

# 顯示檢索結果
for index, document in enumerate(results["documents"][0], start=1):
    distance = results["distances"][0][index - 1]
    metadata = results["metadatas"][0][index - 1]

    print(f"\n--- 檢索結果 {index} ---")
    print("Distance：", distance)
    print("Category：", metadata.get("category"))
    print("Product：", metadata.get("product_name"))
    print("內容：", document)