# StudyMate AI

RAG（学習ノート検索）と Agent（Web検索ツール利用）を組み合わせたハイブリッド型の
学習支援AIアシスタントです。生成AIには **Ollama によるローカルLLM**（APIキー不要・無料）を用い、
LangChain経由でTool Useを行うAgentアーキテクチャを実装しています。

詳細な実装解説・サービス説明は [`docs_report/サービス説明書.md`](docs_report/サービス説明書.md) を参照してください。

## セットアップ

### 1. Ollamaのインストール・モデル取得
1. https://ollama.com からOllamaをインストール（インストールするとバックグラウンドで自動起動します）
2. ターミナルでモデルを取得
   ```bash
   ollama pull llama3.1
   ```
   （Tool Use対応モデルが必要。`llama3.1` の他 `qwen2.5` 等でも可）

### 2. Pythonライブラリのインストール
```bash
cd StudyMate-AI
pip install -r requirements.txt
cp .env.example .env
```
`.env` はデフォルト値のままで動作します（`OLLAMA_MODEL=llama3.1` 等）。

## 実行方法

### CLI版
```bash
python -m app.cli
```

### Web UI版 (Streamlit)
```bash
streamlit run streamlit_app.py
```

初回起動時、`docs/` 配下の学習ノート（Transformer, RAG, Agentの解説md）を
自動でベクトル化し、`vectorstore/` にFAISSインデックスとして保存します。

## ディレクトリ構成

```
StudyMate-AI/
├── app/
│   ├── config.py     # 環境変数・設定
│   ├── rag.py         # RAG: ドキュメント読込・Embedding・FAISS検索
│   ├── tools.py        # Agentが使うTool定義 (ノート検索 / Web検索)
│   ├── agent.py         # LangChain tool-calling agent + Ollama(ローカルLLM)
│   └── cli.py             # CLIチャットループ
├── docs/                    # RAG対象の学習ノート(サンプル)
├── streamlit_app.py           # Web UI
├── docs_report/                 # サービス説明書・実装解説(md)
├── requirements.txt
└── .env.example
```

## 使用技術
- 生成AI: Ollama によるローカルLLM実行（APIキー不要・課金なし）
- フレームワーク: LangChain (tool-calling agent)
- Embedding: HuggingFace `sentence-transformers`
- ベクトルDB: FAISS
- Web検索Tool: DuckDuckGo Search
- UI: Streamlit

## 補足
Anthropic Claude APIを使いたい場合は、`app/agent.py` の `ChatOllama` を
`langchain_anthropic.ChatAnthropic` に差し替えることで切り替え可能です
（RAG・Tool定義など他の部分は変更不要）。
