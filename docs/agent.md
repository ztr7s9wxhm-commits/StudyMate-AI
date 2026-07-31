# AI Agent

LLMが単に文章を生成するだけでなく、外部ツール（検索、計算、API呼び出し等）を
自律的に選択・実行しながらタスクを遂行する仕組み。

## ReAct (Reasoning + Acting)
「思考(Reasoning)」と「行動(Acting)」を交互に繰り返すことで、LLMが
複雑なタスクを段階的に解決していくプロンプティング手法・アーキテクチャ。

## Tool Use
LLMに利用可能なツール（関数）のリストと説明を与え、必要に応じてどのツールを
どんな引数で呼び出すかをLLM自身に判断させる仕組み。Anthropic Claudeや
OpenAI GPTはネイティブにTool Use（Function Calling）をサポートしている。

## MCP (Model Context Protocol)
LLMアプリケーションと外部データソース・ツールを接続するための標準プロトコル。
Anthropicが提唱し、異なるツール・サービス間でのAgent連携を容易にする。

## 本アプリでの実装
StudyMate AIでは、LangChainのtool-calling agentを用いて、
「study_notes_search（自分のノートRAG検索）」と「web_search（Web検索）」の
2つのToolをClaudeが状況に応じて自律的に選択する、RAG+Agentのハイブリッド構成を採用している。
