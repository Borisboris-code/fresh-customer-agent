from pathlib import Path
from langchain_text_splitters import MarkdownHeaderTextSplitter
import re
import ollama
import chromadb

# 取得專案根目錄
BASE_DIR = Path(__file__).resolve().parent.parent

# 建立 ChromaDB 持久化連線
CHROMA_DIR = BASE_DIR / "chroma_db"
client = chromadb.PersistentClient(path=str(CHROMA_DIR))

# 建立或取得 Collection
collection = client.get_or_create_collection(
    name="nice_store_knowledge"
)

# 檢查 Collection 目前的資料
print("目前 Collection 資料筆數：", collection.count())
print("目前 Collection 資料：", collection.get()["ids"])

# 指定商品知識文件路徑
KNOWLEDGE_FILE = BASE_DIR / "knowledge" / "product_info.md"

# 讀取 Markdown 文件
with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
    content = file.read()

print("知識文件讀取成功！")
print("文件路徑：", KNOWLEDGE_FILE)
print("文件字數：", len(content))

# 設定 Markdown 標題切割規則
headers_to_split_on = [
    ("#", "h1"),
    ("##", "h2"),
    ("###", "h3"),
    ("####", "h4"),
]

# 建立 Markdown 切割器
markdown_splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=headers_to_split_on
)

# 執行標題切割
splits = markdown_splitter.split_text(content)


# 排除沒有標題 Metadata 的文件中繼資料
splits = [
    split for split in splits
    if split.metadata
]

# 建立每個 Chunk 的唯一 ID
ids = [
    f"{KNOWLEDGE_FILE.stem}_{i:03d}"
    for i in range(1, len(splits) + 1)
]

# 將標題 Metadata 組合至 Chunk 內容
for split in splits:
    headers = list(split.metadata.values())
    header_text = "\n".join(headers)

    split.page_content = header_text + "\n\n" + split.page_content

    # 建立基本 Metadata
    split.metadata["source"] = KNOWLEDGE_FILE.name

    category = split.metadata.get("h3", "")
    split.metadata["category"] = re.sub(
        r"^\d+(?:\.\d+)*\s*", "", category
    )

    product_name = split.metadata.get("h4")

    if product_name:
        split.metadata["product_name"] = product_name

# 將每個 Chunk 轉換成 Embedding 向量
embeddings = []

for split in splits:
    response = ollama.embed(
        model="nomic-embed-text",
        input=split.page_content
    )

    embedding = response["embeddings"][0]
    embeddings.append(embedding)

print("Embedding 向量化完成！")
print("向量數量：", len(embeddings))
print("向量維度：", len(embeddings[0]))

# 顯示切割結果
print("Chunk 數量：", len(splits))

# 將 Chunk、Embedding 與 Metadata 寫入 ChromaDB
collection.upsert(
    ids=ids,
    documents=[split.page_content for split in splits],
    embeddings=embeddings,
    metadatas=[split.metadata for split in splits]
)

print("知識庫匯入完成！")
print("目前 Collection 資料筆數：", collection.count())

for index, split in enumerate(splits, start=1):
    print(f"\n--- Chunk {index} ---")
    print("ID：", ids[index - 1])
    print("Metadata：", split.metadata)
    print("內容：", split.page_content)