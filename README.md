# 鮮物智客－AI 驅動的生鮮顧客經營 Agent

以 Python、LINE Messaging API 與 Ollama 建置的 AI 客服系統，透過 LINE 官方帳號提供生鮮商品、品牌資訊、常見問題及產地體驗等相關諮詢服務。

## 專案簡介

本專案以鮮物本舖為應用情境，開發 LINE AI 客服系統，將本地端大型語言模型整合至 LINE 官方帳號，讓顧客能透過日常使用的通訊平台取得相關資訊。

系統使用 Python 建立 Webhook 服務，接收 LINE 使用者訊息，再呼叫本地端 Ollama 模型進行理解與回覆，並搭配品牌及商品知識文件，提供客服回答所需的參考資訊。

## 系統功能

- **LINE 官方帳號整合**：透過 LINE Messaging API 接收及回覆使用者訊息。
- **AI 智慧客服**：使用 Hermes 3 語言模型理解使用者問題並產生回覆。
- **品牌知識整合**：載入品牌介紹、FAQ、商品資訊及產地體驗文件。
- **問題理解與回答**：依據使用者問題及知識文件提供相關資訊。
- **本地端模型運行**：透過 Ollama 在本地端執行語言模型。
- **Webhook 簽章驗證**：使用 HMAC-SHA256 驗證 LINE 傳入的請求。

## 系統架構

```text
LINE 使用者
     │
     ▼
LINE 官方帳號
     │
     ▼
LINE Messaging API
     │
     ▼
ngrok 反向通道
     │
     ▼
Python Flask Webhook
     │
     ├── 驗證 LINE Webhook 簽章
     │
     ├── 載入 Markdown 知識文件
     │       ├── 品牌資訊
     │       ├── 商品資訊
     │       ├── FAQ
     │       └── 產地體驗
     │
     ▼
Ollama API
     │
     ▼
Hermes 3 語言模型
     │
     ▼
產生 AI 回覆
     │
     ▼
LINE Messaging API
     │
     ▼
LINE 使用者收到回覆
```

## 使用技術

| 技術 | 用途 |
|---|---|
| Python | 系統主要開發語言 |
| Flask | 建立 Webhook 服務 |
| LINE Messaging API | 接收及回覆 LINE 訊息 |
| Ollama | 本地端模型執行環境 |
| Hermes 3 | AI 語言模型 |
| ngrok | 建立外部連線至本地端服務 |
| python-dotenv | 管理環境變數 |
| HMAC-SHA256 | Webhook 簽章驗證 |
| Docker | 容器化部署 Ollama 執行環境 |

## 知識文件

系統透過 Markdown 文件提供 AI 客服回答所需的參考資訊：

| 文件 | 內容 |
|---|---|
| `brand_info.md` | 品牌介紹及相關資訊 |
| `faq.md` | 常見問題與標準回答 |
| `product_info.md` | 商品種類及商品資訊 |
| `experience_travel.md` | 產地體驗與旅遊資訊 |

## 個人參與內容

- 使用 Python Flask 建立 LINE Webhook 後端服務。
- 串接 LINE Messaging API，實作訊息接收與自動回覆。
- 使用 Ollama 部署 Hermes 3 本地端語言模型。
- 整理品牌、商品、FAQ 及產地體驗等知識文件。
- 設計系統提示詞，調整 AI 客服的回答方式。
- 使用 Docker 建立模型執行環境。

## 專案目錄

```text
carbon-bot/
│
├── app.py
├── .env.example
├── .gitignore
│
├── knowledge/
│   ├── brand_info.md
│   ├── faq.md
│   ├── product_info.md
│   └── experience_travel.md
│
├── images/
│   └── chat-demo.png
│
└── README.md
```

## 執行環境

- Windows 10 / 11
- Python 3.12
- Ollama
- LINE Messaging API Channel
- ngrok
- Docker

## 安裝與執行

### 1. 下載專案

```bash
git clone <repository-url>
cd carbon-bot
```

### 2. 建立虛擬環境

```bash
python -m venv .venv
```

啟動虛擬環境：

```bash
.venv\Scripts\activate
```

### 3. 安裝套件

```bash
pip install flask requests python-dotenv
```

### 4. 設定環境變數

在專案根目錄建立 `.env`，填入 LINE Developers 提供的 Channel Secret 與 Channel Access Token。

```env
LINE_CHANNEL_SECRET=你的LINE_CHANNEL_SECRET
LINE_CHANNEL_ACCESS_TOKEN=你的LINE_CHANNEL_ACCESS_TOKEN
```

請勿將 `.env` 或任何 API 金鑰提交至 GitHub。

### 5. 啟動 Ollama

安裝 Ollama 後，下載 Hermes 3 模型：

```bash
ollama pull hermes3:latest
```

確認 Ollama 服務正常運作。

### 6. 啟動 Flask 服務

```bash
python app.py
```

預設服務位置：

```text
http://127.0.0.1:5000
```

### 7. 啟動 ngrok

```bash
ngrok http 5000
```

取得 ngrok 提供的 HTTPS 網址，並於 LINE Developers 的 Messaging API Webhook URL 設定：

```text
https://你的ngrok網址/callback
```

最後啟用 Use webhook，即可透過 LINE 官方帳號測試客服功能。

## 注意事項

- 本專案使用本地端 Ollama 模型，執行時需確保 Ollama 服務正常運作。
- ngrok 免費網址可能隨重新啟動而改變，網址變更後須同步更新 LINE Webhook URL。
- AI 回覆依據語言模型生成，仍可能出現理解錯誤或資訊不完整的情況。
- 知識文件應定期更新，以維持回答資訊的正確性。
- 本專案目前以展示及測試為主要目的，尚未部署為正式商業客服服務。

## 開發者

致理科技大學 商務科技管理系

專題名稱：鮮物智客－AI 驅動的生鮮顧客經營 Agent