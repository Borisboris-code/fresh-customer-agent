import chromadb
import ollama
from pathlib import Path

# 取得專案根目錄
BASE_DIR = Path(__file__).resolve().parent.parent

# 建立 ChromaDB 持久化連線
client = chromadb.PersistentClient(
    path=str(BASE_DIR / "chroma_db")
)

# 建立或取得 Collection
collection = client.get_or_create_collection(
    name="nice_store_knowledge"
)

print("ChromaDB 連線成功！")
print("Collection 名稱：", collection.name)


# 測試用知識資料
document = "鮮物本舖提供新鮮水產品，包含貢寮九孔及其他海鮮商品。"

# 將文字轉換成 Embedding 向量
response = ollama.embed(
    model="nomic-embed-text",
    input=document
)

embedding = response["embeddings"][0]


# 將資料存入 ChromaDB
collection.add(
    ids=["test_001"],
    documents=[document],
    embeddings=[embedding]
)

print("資料新增成功！")

# 查看 Collection 目前有幾筆資料
print("目前資料筆數：", collection.count())

# 取得已儲存的資料
results = collection.get(
    ids=["test_001"]
)

print("儲存的文件：", results["documents"])


# 測試語意搜尋
question = "鮮物本舖有哪些海鮮商品？"

# 將使用者問題轉換成 Embedding
query_response = ollama.embed(
    model="nomic-embed-text",
    input=question
)

query_embedding = query_response["embeddings"][0]

# 從 ChromaDB 搜尋最相關的資料
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=1
)

print("使用者問題：", question)
print("搜尋結果：", results["documents"])